/// <reference types="vite/client" />
import { FFmpeg } from "@ffmpeg/ffmpeg";
import coreURL from "@ffmpeg/core?url";
import wasmURL from "@ffmpeg/core/wasm?url";
async function caption(text, w, h) {
    const canvas = document.createElement("canvas");
    canvas.width = w;
    canvas.height = h;
    const ctx = canvas.getContext("2d");
    ctx.font = "bold 36px sans-serif";
    ctx.textAlign = "center";
    ctx.lineWidth = 6;
    ctx.strokeStyle = "black";
    ctx.fillStyle = "white";
    ctx.strokeText(text, w / 2, h * .87, w * .92);
    ctx.fillText(text, w / 2, h * .87, w * .92);
    return new Promise((resolve, reject) => canvas.toBlob(b => b ? resolve(b) : reject(Error("Legenda inválida"))));
}
export async function renderTimeline(clips, vertical, signal) {
    const [w, h] = vertical ? [720, 1280] : [1280, 720];
    const end = Math.max(...clips.map(c => c.startTime + c.duration));
    if (!clips.some(c => c.type === "video") || clips.length > 24 || end > 300 ||
        clips.some(c => ![c.startTime, c.duration, c.offset ?? 0].every(n => Number.isFinite(n) && n >= 0) || c.duration < .1))
        throw Error("Confira os tempos. Limite local de 24 clipes e 5 minutos.");
    const ff = new FFmpeg();
    const abort = () => ff.terminate();
    signal.addEventListener("abort", abort);
    try {
        signal.throwIfAborted();
        await ff.load({ coreURL: new URL(coreURL, location.href).href, wasmURL: new URL(wasmURL, location.href).href });
        const args = [];
        const graph = [`color=c=black:s=${w}x${h}:r=24:d=${end}[base]`];
        const audio = [];
        let base = "base", bytes = 0;
        const ordered = [...clips].sort((a, b) => Number(a.type === "caption") - Number(b.type === "caption") || a.startTime - b.startTime);
        for (const [i, c] of ordered.entries()) {
            signal.throwIfAborted();
            let blob;
            if (c.type === "caption")
                blob = await caption(c.text ?? "", w, h);
            else {
                const url = new URL(c.url);
                if (!["https:", "blob:", "data:"].includes(url.protocol))
                    throw Error("Use arquivos locais ou HTTPS.");
                const response = await fetch(url, { credentials: "omit", signal, referrerPolicy: "no-referrer" });
                if (!response.ok)
                    throw Error("Mídia indisponível. Importe uma cópia local.");
                blob = await response.blob();
            }
            bytes += blob.size;
            if (bytes > 180 * 1024 ** 2)
                throw Error("O conjunto ultrapassa 180 MB.");
            const file = "input" + i;
            await ff.writeFile(file, new Uint8Array(await blob.arrayBuffer()));
            const safe = ["-protocol_whitelist", "file", "-format_whitelist", "mov,mp4,m4a,3gp,3g2,mj2,matroska,webm,mp3,wav,aac,flac,ogg,png_pipe,jpeg_pipe,webp_pipe,image2"];
            const info = "streams" + i;
            // The WASM build may return -1 even when the output file is complete.
            await ff.ffprobe([...safe, "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", file, "-o", info]);
            const streams = await ff.readFile(info, "utf8");
            if (!/^(video|audio)/m.test(streams))
                throw Error("Formato incompatível em " + c.label);
            args.push(...safe, "-i", file);
            const t = c.startTime, d = c.duration, offset = c.offset ?? 0;
            if (c.type !== "audio") {
                if (!streams.includes("video"))
                    throw Error("Faixa visual inválida");
                const effect = c.mono ? ",hue=s=0" : "";
                const fade = c.fade ? ",fade=t=in:st=0:d=" + Math.min(.5, d / 2) + ":alpha=1" : "";
                graph.push(`[${i}:v]trim=start=${offset}:duration=${d},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=${d},fps=24,trim=duration=${d},scale=${w}:${h}:force_original_aspect_ratio=decrease,setsar=1${effect},format=yuva420p${fade},setpts=PTS+${t}/TB[layer${i}]`);
                graph.push(`[${base}][layer${i}]overlay=(W-w)/2:(H-h)/2:eof_action=pass:enable='gte(t,${t})*lt(t,${t + d})'[out${i}]`);
                base = "out" + i;
            }
            if (c.type === "audio" && !streams.includes("audio"))
                throw Error("Faixa de áudio inválida");
            if (streams.includes("audio") && !c.muted) {
                graph.push(`[${i}:a]atrim=start=${offset}:duration=${d},asetpts=PTS-STARTPTS,adelay=${Math.round(t * 1000)}:all=1[a${i}]`);
                audio.push("[a" + i + "]");
            }
        }
        if (audio.length)
            graph.push(audio.join("") + "amix=inputs=" + audio.length + ":duration=longest,apad[mix]");
        args.push("-filter_complex", graph.join(";"), "-map", "[" + base + "]");
        if (audio.length)
            args.push("-map", "[mix]", "-c:a", "aac");
        args.push("-t", String(end), "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "studio.mp4");
        if (await ff.exec(args, 300000) !== 0)
            throw Error("Falha ao renderizar. Confira os cortes e formatos.");
        const data = await ff.readFile("studio.mp4");
        return new Blob([new Uint8Array(data)], { type: "video/mp4" });
    }
    finally {
        signal.removeEventListener("abort", abort);
        ff.terminate();
    }
}
