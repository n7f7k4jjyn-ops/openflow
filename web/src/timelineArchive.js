// The manifest stores only editable fields. No external addresses, credentials or object URLs.
const magic = "CFS31TL1";
const maxMedia = 180 * 1024 ** 2;
const maxManifest = 128 * 1024;
const invalid = "Arquivo de timeline inválido ou incompleto.";
const format = /^(image\/(jpeg|png|webp)|video\/(mp4|webm|quicktime)|audio\/(mpeg|ogg|mp4|aac|webm|wav|x-wav|flac))$/;
const encoder = new TextEncoder();
function clean(c, index) {
    if (!c || !["video", "audio", "caption"].includes(c.type) ||
        typeof c.label !== "string" || c.label.length > 512 ||
        (c.text !== undefined && (typeof c.text !== "string" || c.text.length > 4096)) ||
        ![c.duration, c.startTime, c.offset ?? 0].every(v => Number.isFinite(v) && v >= 0) ||
        c.duration < .1 || c.startTime + c.duration > 300 ||
        [c.fade, c.mono, c.muted].some(v => v !== undefined && typeof v !== "boolean"))
        throw Error(invalid);
    return {
        id: "clip-" + (index + 1), type: c.type, label: c.label, startTime: c.startTime,
        duration: c.duration, offset: c.offset ?? 0, fade: c.fade, mono: c.mono, muted: c.muted,
        text: c.type === "caption" ? c.text : undefined,
    };
}
async function digest(data) {
    if (!crypto.subtle)
        throw Error("A verificação exige HTTPS ou localhost.");
    const hash = await crypto.subtle.digest("SHA-256", await data.arrayBuffer());
    return Array.from(new Uint8Array(hash), n => n.toString(16).padStart(2, "0")).join("");
}
export async function pack(clips, vertical) {
    if (!clips.length || clips.length > 24)
        throw Error("Salve entre 1 e 24 clipes.");
    const entries = [];
    const parts = [];
    let total = 0;
    for (const [i, source] of clips.entries()) {
        const clip = clean(source, i);
        if (clip.type === "caption") {
            entries.push({ clip });
            continue;
        }
        if (!source.url || !/^(blob:|data:|https:\/\/)/.test(source.url))
            throw Error(invalid);
        const response = await fetch(source.url, { credentials: "omit", referrerPolicy: "no-referrer", signal: AbortSignal.timeout(30000) });
        if (!response.ok)
            throw Error("Mídia indisponível. Importe uma cópia local.");
        const media = await response.blob();
        total += media.size;
        if (total > maxMedia)
            throw Error("O projeto ultrapassa 180 MB de mídia.");
        if (!media.size || !format.test(media.type))
            throw Error("Formato incompatível em " + clip.label);
        entries.push({ clip, size: media.size, mime: media.type, hash: await digest(media) });
        parts.push(media);
    }
    const manifest = encoder.encode(JSON.stringify({ vertical, entries }));
    if (manifest.length > maxManifest)
        throw Error("Reduza o tamanho das legendas.");
    const header = encoder.encode(magic + String(manifest.length).padStart(8, "0") + await digest(new Blob([manifest])));
    return new Blob([header, manifest, ...parts], { type: "application/octet-stream" });
}
export async function unpack(file) {
    if (file.size < 80 || file.size > 80 + maxManifest + maxMedia)
        throw Error(invalid);
    const header = await file.slice(0, 80).text();
    const size = Number(header.slice(8, 16));
    if (!header.startsWith(magic) || !Number.isInteger(size) || size < 1 || size > maxManifest)
        throw Error(invalid);
    let pos = 80 + size;
    const manifest = file.slice(80, pos);
    if (await digest(manifest) !== header.slice(16))
        throw Error(invalid);
    const { vertical, entries } = JSON.parse(await manifest.text());
    if (typeof vertical !== "boolean" || !Array.isArray(entries) || !entries.length || entries.length > 24)
        throw Error(invalid);
    const validated = [];
    for (const [i, entry] of entries.entries()) {
        const clip = clean(entry?.clip, i);
        if (clip.type === "caption") {
            validated.push({ clip });
            continue;
        }
        if (!Number.isSafeInteger(entry.size) || entry.size <= 0 || pos + entry.size > file.size ||
            typeof entry.mime !== "string" || !format.test(entry.mime))
            throw Error(invalid);
        const media = file.slice(pos, pos + entry.size, entry.mime);
        if (await digest(media) !== entry.hash)
            throw Error(invalid);
        pos += entry.size;
        validated.push({ clip, media });
    }
    if (pos !== file.size)
        throw Error(invalid);
    return { vertical, validated };
}
