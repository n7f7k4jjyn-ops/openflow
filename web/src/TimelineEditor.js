import { jsx as _jsx, jsxs as _jsxs, Fragment as _Fragment } from "react/jsx-runtime";
import { useEffect, useState, useRef, useCallback } from "react";
const TRACK_HEIGHT = 64;
const PX_PER_SEC = 40;
const TRACKS = ["Video", "Audio", "Captions"];
export default function TimelineEditor({ assets }) {
    const [clips, setClips] = useState([]);
    const [playheadPos, setPlayheadPos] = useState(0);
    const [isPlaying, setIsPlaying] = useState(false);
    const [dragOverTrack, setDragOverTrack] = useState(null);
    const [selectedClipId, setSelectedClipId] = useState(null);
    const playTimer = useRef(null);
    const idCounter = useRef(0);
    const [vertical, setVertical] = useState(false);
    const [busy, setBusy] = useState(false);
    const [error, setError] = useState("");
    const [output, setOutput] = useState("");
    const files = useRef(new Set());
    const controller = useRef();
    useEffect(() => () => {
        controller.current?.abort();
        files.current.forEach(u => URL.revokeObjectURL(u));
        if (playTimer.current)
            cancelAnimationFrame(playTimer.current);
    }, []);
    useEffect(() => () => { if (output)
        URL.revokeObjectURL(output); }, [output]);
    const render = async () => {
        const run = new AbortController();
        controller.current = run;
        setBusy(true);
        setOutput("");
        setError("");
        try {
            const { renderTimeline } = await import("./renderTimeline");
            const data = await renderTimeline(clips, vertical, run.signal);
            if (!run.signal.aborted)
                setOutput(URL.createObjectURL(data));
        }
        catch (e) {
            if (!run.signal.aborted)
                setError(e instanceof Error ? e.message : "Erro de exportação");
        }
        finally {
            setBusy(false);
        }
    };
    const [archiving, setArchiving] = useState(false);
    const [notice, setNotice] = useState("");
    const openFile = useRef(null);
    const archive = async (file) => {
        if (archiving || busy)
            return;
        setArchiving(true);
        setError("");
        setNotice("");
        try {
            const { pack, unpack } = await import("./timelineArchive");
            if (!file) {
                const url = URL.createObjectURL(await pack(clips, vertical));
                const link = document.createElement("a");
                link.href = url;
                link.download = "timeline-" + Date.now() + ".cfs31";
                link.click();
                window.setTimeout(() => URL.revokeObjectURL(url), 60000);
                setNotice("Download solicitado. Guarde o arquivo com suas mídias.");
                return;
            }
            const restored = await unpack(file);
            if (clips.length && !window.confirm("Substituir a edição aberta? Alterações não salvas serão perdidas."))
                return;
            const next = restored.validated.map(({ clip, media }) => {
                if (!media)
                    return clip;
                const url = URL.createObjectURL(media);
                return { ...clip, url, thumbnail: media.type.startsWith("image/") ? url : undefined };
            });
            files.current.forEach(u => URL.revokeObjectURL(u));
            files.current = new Set(next.flatMap(c => c.url ? [c.url] : []));
            if (playTimer.current)
                cancelAnimationFrame(playTimer.current);
            idCounter.current = next.length;
            setSelectedClipId(null);
            setPlayheadPos(0);
            setIsPlaying(false);
            setVertical(restored.vertical);
            setOutput("");
            setClips(next);
            setNotice("Timeline recuperada com " + next.length + " clipes.");
        }
        catch (e) {
            setError(e instanceof Error ? e.message : "Não foi possível abrir ou salvar a timeline.");
        }
        finally {
            setArchiving(false);
        }
    };
    const totalDuration = Math.max(30, ...clips.map(c => c.startTime + c.duration));
    const timelineWidth = totalDuration * PX_PER_SEC;
    const togglePlay = useCallback(() => {
        if (isPlaying) {
            if (playTimer.current)
                cancelAnimationFrame(playTimer.current);
            setIsPlaying(false);
        }
        else {
            setIsPlaying(true);
            const start = performance.now();
            const startPos = playheadPos;
            const animate = (now) => {
                const elapsed = (now - start) / 1000;
                const newPos = startPos + elapsed;
                if (newPos >= totalDuration) {
                    setPlayheadPos(0);
                    setIsPlaying(false);
                    return;
                }
                setPlayheadPos(newPos);
                playTimer.current = requestAnimationFrame(animate);
            };
            playTimer.current = requestAnimationFrame(animate);
        }
    }, [isPlaying, playheadPos, totalDuration]);
    const addClipFromAsset = (asset, trackType) => {
        const type = trackType === "Video" ? "video" : trackType === "Audio" ? "audio" : "caption";
        const existingOnTrack = clips.filter(c => c.type === type);
        const startTime = existingOnTrack.length > 0 ? Math.max(...existingOnTrack.map(c => c.startTime + c.duration)) : 0;
        idCounter.current++;
        setClips(prev => [...prev, {
                id: `clip-${idCounter.current}`,
                type,
                url: asset.url,
                label: asset.prompt?.slice(0, 30) || asset.type,
                startTime,
                duration: asset.type === "video" ? 4 : 5,
                thumbnail: asset.type !== "video" ? asset.url : undefined,
            }]);
    };
    const addCaptionClip = () => {
        const existingCaps = clips.filter(c => c.type === "caption");
        const startTime = existingCaps.length > 0 ? Math.max(...existingCaps.map(c => c.startTime + c.duration)) : 0;
        idCounter.current++;
        setClips(prev => [...prev, {
                id: `clip-${idCounter.current}`,
                type: "caption",
                label: "New Caption",
                text: "Enter caption text...",
                startTime,
                duration: 3,
            }]);
    };
    const removeClip = (id) => {
        setClips(prev => prev.filter(c => c.id !== id));
        if (selectedClipId === id)
            setSelectedClipId(null);
    };
    const updateClipText = (id, text) => {
        setClips(prev => prev.map(c => c.id === id ? { ...c, text, label: text.slice(0, 30) } : c));
    };
    const [manualUrl, setManualUrl] = useState("");
    const videoAssets = assets.filter(a => a.type === "video");
    const imageAssets = assets.filter(a => a.type === "image");
    const audioAssets = assets.filter(a => a.type === "audio");
    const addManualClip = (trackType) => {
        if (!manualUrl.trim())
            return;
        addClipFromAsset({ url: manualUrl.trim(), type: trackType === "Audio" ? "audio" : "video", prompt: "Manual clip" }, trackType);
        setManualUrl("");
    };
    const addImageAsClip = (asset) => {
        const existingOnTrack = clips.filter(c => c.type === "video");
        const startTime = existingOnTrack.length > 0 ? Math.max(...existingOnTrack.map(c => c.startTime + c.duration)) : 0;
        idCounter.current++;
        setClips(prev => [...prev, {
                id: `clip-${idCounter.current}`,
                type: "video",
                url: asset.url,
                label: asset.prompt?.slice(0, 30) || "Image",
                startTime,
                duration: 3,
                thumbnail: asset.url,
            }]);
    };
    return (_jsxs("div", { style: { flex: 1, display: "flex", flexDirection: "column", background: "#0e0e10", color: "#e0e0e5", overflow: "hidden" }, children: [_jsxs("div", { style: { display: "flex", alignItems: "center", gap: 10, padding: "12px 20px", borderBottom: "1px solid #1e1e22" }, children: [_jsx("button", { onClick: togglePlay, style: { padding: "8px 20px", borderRadius: 8, border: "none", background: isPlaying ? "#ef4444" : "#22c55e", color: "#fff", fontWeight: 700, fontSize: 13, cursor: "pointer" }, children: isPlaying ? "⏸ Pause" : "▶ Play" }), _jsxs("span", { style: { fontSize: 12, color: "#9ca3af", fontFamily: "monospace" }, children: [playheadPos.toFixed(1), "s / ", totalDuration.toFixed(0), "s"] }), _jsx("div", { style: { flex: 1 } }), _jsx("button", { onClick: addCaptionClip, style: { padding: "8px 14px", borderRadius: 8, border: "1px solid #2a2a30", background: "#141416", color: "#9ca3af", fontSize: 12, fontWeight: 600, cursor: "pointer" }, children: "\uD83D\uDCAC Add Caption" }), _jsxs("select", { "aria-label": "Formato MP4", value: vertical ? "9:16" : "16:9", onChange: e => setVertical(e.target.value === "9:16"), children: [_jsx("option", { children: "16:9" }), _jsx("option", { children: "9:16" })] }), busy && _jsx("button", { onClick: () => controller.current?.abort(), children: "Cancelar" }), _jsx("button", { onClick: render, disabled: busy || archiving || clips.filter(c => c.type === "video").length === 0, style: { padding: "8px 16px", borderRadius: 8, border: "none", background: "#c026d3", color: "#fff", fontWeight: 700, fontSize: 13, cursor: "pointer", opacity: clips.filter(c => c.type === "video").length === 0 ? 0.4 : 1 }, children: busy ? "Renderizando…" : "Exportar MP4" })] }), _jsxs("div", { style: { display: "flex", flex: 1, overflow: "hidden" }, children: [_jsxs("div", { style: { width: 220, borderRight: "1px solid #1e1e22", overflow: "auto", padding: 12 }, children: [_jsx("div", { style: { fontSize: 11, fontWeight: 700, color: "#6b6b75", textTransform: "uppercase", marginBottom: 8 }, children: "Video Clips" }), _jsxs("div", { style: { display: "flex", gap: 6, flexWrap: "wrap" }, children: [_jsx("button", { disabled: busy || archiving || !clips.length, onClick: () => void archive(), children: "Salvar timeline" }), _jsx("button", { disabled: busy || archiving, onClick: () => openFile.current?.click(), children: "Abrir timeline" }), _jsx("input", { ref: openFile, hidden: true, type: "file", accept: ".cfs31", onChange: e => {
                                            const file = e.target.files?.[0];
                                            e.target.value = "";
                                            if (file)
                                                void archive(file);
                                        } })] }), _jsx("p", { style: { fontSize: 11, lineHeight: 1.5, color: "#c7c7ce" }, role: "status", children: archiving ? "Verificando mídias…" : notice || "O arquivo .cfs31 inclui as mídias. Salve antes de sair." }), _jsxs("label", { style: { display: "block", padding: "10px 0", fontSize: 12 }, children: ["Importar m\u00EDdia local", _jsx("input", { type: "file", accept: "video/*,audio/*,image/png,image/jpeg,image/webp", style: { maxWidth: "100%" }, onChange: e => {
                                            const file = e.target.files?.[0];
                                            if (!file)
                                                return;
                                            const url = URL.createObjectURL(file);
                                            files.current.add(url);
                                            const type = file.type.split("/")[0];
                                            addClipFromAsset({ url, type, prompt: file.name }, type === "audio" ? "Audio" : "Video");
                                            e.target.value = "";
                                        } })] }), !!clips.length && _jsxs("label", { style: { fontSize: 12 }, children: ["Selecionar clipe", _jsxs("select", { style: { width: "100%", margin: "6px 0 14px" }, value: selectedClipId ?? "", onChange: e => setSelectedClipId(e.target.value || null), children: [_jsx("option", { value: "", children: "Escolha uma faixa" }), clips.map((clip, i) => _jsxs("option", { value: clip.id, children: [i + 1, " \u00B7 ", clip.label] }, clip.id))] })] }), error && _jsx("p", { role: "alert", children: error }), output && _jsxs("section", { children: [_jsx("video", { controls: true, src: output, style: { width: "100%", maxHeight: 230 } }), _jsx("a", { style: { color: "#e879f9" }, href: output, download: "studio.mp4", children: "Baixar MP4" })] }), _jsxs("div", { style: { marginBottom: 10 }, children: [_jsx("input", { value: manualUrl, onChange: e => setManualUrl(e.target.value), placeholder: "Paste video/image URL...", style: { width: "100%", padding: "6px 8px", borderRadius: 6, border: "1px solid #2a2a30", background: "#141416", color: "#e0e0e5", fontSize: 10, marginBottom: 4 } }), _jsx("button", { onClick: () => addManualClip("Video"), disabled: !manualUrl.trim(), style: { width: "100%", padding: "5px 0", borderRadius: 6, border: "none", background: manualUrl.trim() ? "#c026d3" : "#2a2a30", color: "#fff", fontSize: 10, fontWeight: 600, cursor: manualUrl.trim() ? "pointer" : "default", opacity: manualUrl.trim() ? 1 : 0.4 }, children: "+ Add to Timeline" })] }), videoAssets.length === 0 && imageAssets.length === 0 && _jsx("div", { style: { fontSize: 11, color: "#4a4a50", padding: 8 }, children: "Generate images or videos on Canvas, then add them here" }), videoAssets.map((a, i) => (_jsxs("div", { draggable: true, onDragStart: (e) => e.dataTransfer.setData("asset-index", String(i)), style: { padding: 8, background: "#141416", borderRadius: 8, marginBottom: 6, cursor: "grab", border: "1px solid #2a2a30" }, children: [_jsx("video", { src: a.url, style: { width: "100%", height: 60, objectFit: "cover", borderRadius: 6 }, muted: true }), _jsx("div", { style: { fontSize: 10, color: "#9ca3af", marginTop: 4, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }, children: a.prompt?.slice(0, 40) }), _jsx("button", { onClick: () => addClipFromAsset(a, "Video"), style: { marginTop: 4, width: "100%", padding: "4px 0", borderRadius: 6, border: "1px solid #2a2a30", background: "transparent", color: "#c026d3", fontSize: 10, fontWeight: 600, cursor: "pointer" }, children: "+ Add to Timeline" })] }, i))), imageAssets.length > 0 && (_jsxs(_Fragment, { children: [_jsx("div", { style: { fontSize: 11, fontWeight: 700, color: "#6b6b75", textTransform: "uppercase", marginTop: 16, marginBottom: 8 }, children: "Images (as stills)" }), imageAssets.slice(0, 10).map((a, i) => (_jsxs("div", { style: { padding: 8, background: "#141416", borderRadius: 8, marginBottom: 6, border: "1px solid #2a2a30" }, children: [_jsx("img", { src: a.url, style: { width: "100%", height: 50, objectFit: "cover", borderRadius: 6 }, alt: "" }), _jsx("div", { style: { fontSize: 10, color: "#9ca3af", marginTop: 4, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }, children: a.prompt?.slice(0, 40) }), _jsx("button", { onClick: () => addImageAsClip(a), style: { marginTop: 4, width: "100%", padding: "4px 0", borderRadius: 6, border: "1px solid #2a2a30", background: "transparent", color: "#c026d3", fontSize: 10, fontWeight: 600, cursor: "pointer" }, children: "+ Add as 3s Still" })] }, i)))] })), audioAssets.length > 0 && (_jsxs(_Fragment, { children: [_jsx("div", { style: { fontSize: 11, fontWeight: 700, color: "#6b6b75", textTransform: "uppercase", marginTop: 16, marginBottom: 8 }, children: "Audio" }), audioAssets.map((a, i) => (_jsxs("div", { style: { padding: 8, background: "#141416", borderRadius: 8, marginBottom: 6, border: "1px solid #2a2a30" }, children: [_jsx("div", { style: { fontSize: 10, color: "#9ca3af" }, children: a.prompt?.slice(0, 40) }), _jsx("button", { onClick: () => addClipFromAsset(a, "Audio"), style: { marginTop: 4, width: "100%", padding: "4px 0", borderRadius: 6, border: "1px solid #2a2a30", background: "transparent", color: "#22c55e", fontSize: 10, fontWeight: 600, cursor: "pointer" }, children: "+ Add to Audio Track" })] }, i)))] }))] }), _jsxs("div", { style: { flex: 1, overflow: "auto", position: "relative" }, children: [_jsxs("div", { style: { height: 28, borderBottom: "1px solid #1e1e22", position: "sticky", top: 0, background: "#0e0e10", zIndex: 5, display: "flex", alignItems: "flex-end" }, children: [_jsx("div", { style: { width: 80, flexShrink: 0 } }), _jsx("div", { style: { position: "relative", width: timelineWidth }, children: Array.from({ length: Math.ceil(totalDuration) + 1 }, (_, i) => (_jsxs("span", { style: { position: "absolute", left: i * PX_PER_SEC, fontSize: 9, color: "#4a4a50", bottom: 4, transform: "translateX(-50%)" }, children: [i, "s"] }, i))) })] }), TRACKS.map((track) => {
                                const trackType = track === "Video" ? "video" : track === "Audio" ? "audio" : "caption";
                                const trackClips = clips.filter(c => c.type === trackType);
                                const colors = { Video: "#c026d3", Audio: "#22c55e", Captions: "#f59e0b" };
                                return (_jsxs("div", { style: { display: "flex", height: TRACK_HEIGHT, borderBottom: "1px solid #1e1e22", background: dragOverTrack === track ? "#1a1a20" : "transparent" }, onDragOver: (e) => { e.preventDefault(); setDragOverTrack(track); }, onDragLeave: () => setDragOverTrack(null), onDrop: (e) => {
                                        setDragOverTrack(null);
                                        const idx = e.dataTransfer.getData("asset-index");
                                        if (idx && track === "Video")
                                            addClipFromAsset(videoAssets[Number(idx)], track);
                                    }, children: [_jsx("div", { style: { width: 80, flexShrink: 0, display: "flex", alignItems: "center", justifyContent: "center", fontSize: 11, fontWeight: 600, color: colors[track], borderRight: "1px solid #1e1e22" }, children: track }), _jsx("div", { style: { position: "relative", width: timelineWidth, minHeight: TRACK_HEIGHT }, children: trackClips.map(clip => (_jsxs("div", { title: clip.label, onClick: () => setSelectedClipId(clip.id), style: {
                                                    position: "absolute", left: clip.startTime * PX_PER_SEC, width: clip.duration * PX_PER_SEC, top: 6, bottom: 6,
                                                    background: selectedClipId === clip.id ? colors[track] + "44" : colors[track] + "22",
                                                    border: `1px solid ${colors[track]}${selectedClipId === clip.id ? "" : "66"}`,
                                                    borderRadius: 6, padding: "4px 6px", overflow: "hidden", cursor: "pointer", fontSize: 10, color: "#e0e0e5",
                                                    display: "flex", alignItems: "center", gap: 4,
                                                }, children: [clip.type === "video" && clip.duration > 2 && clip.url && _jsx("video", { src: clip.url, style: { width: 36, height: 36, objectFit: "cover", borderRadius: 4, flexShrink: 0 }, muted: true }), _jsxs("div", { style: { overflow: "hidden", flex: 1 }, children: [_jsx("div", { style: { fontSize: 9, fontWeight: 600, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }, children: clip.label }), _jsxs("div", { style: { fontSize: 8, color: "#6b6b75" }, children: [clip.duration, "s"] })] }), _jsx("button", { onClick: (e) => { e.stopPropagation(); removeClip(clip.id); }, style: { background: "none", border: "none", color: "#6b6b75", cursor: "pointer", fontSize: 10, padding: 0, flexShrink: 0 }, children: "\u2715" })] }, clip.id))) })] }, track));
                            }), _jsx("div", { style: {
                                    position: "absolute", top: 0, bottom: 0, left: 80 + playheadPos * PX_PER_SEC, width: 2, background: "#ef4444", zIndex: 10, pointerEvents: "none",
                                }, children: _jsx("div", { style: { width: 10, height: 10, background: "#ef4444", borderRadius: "50%", position: "absolute", top: 0, left: -4 } }) })] })] }), selectedClipId && (() => {
                const clip = clips.find(c => c.id === selectedClipId);
                if (!clip)
                    return null;
                return (_jsxs("div", { style: { borderTop: "1px solid #1e1e22", padding: "12px 20px", display: "flex", gap: 16, alignItems: "center", background: "#111114" }, children: [_jsx("span", { style: { fontSize: 11, fontWeight: 600, color: "#c026d3" }, children: "Edit Clip" }), _jsxs("label", { style: { fontSize: 11, color: "#9ca3af" }, children: ["Start:", _jsx("input", { type: "number", value: clip.startTime, step: 0.5, min: 0, onChange: e => setClips(prev => prev.map(c => c.id === selectedClipId ? { ...c, startTime: Number(e.target.value) } : c)), style: { width: 60, marginLeft: 4, padding: "4px 6px", borderRadius: 6, border: "1px solid #2a2a30", background: "#141416", color: "#e0e0e5", fontSize: 11 } })] }), _jsxs("label", { style: { fontSize: 11, color: "#9ca3af" }, children: ["Duration:", _jsx("input", { type: "number", value: clip.duration, step: 0.5, min: 0.5, onChange: e => setClips(prev => prev.map(c => c.id === selectedClipId ? { ...c, duration: Number(e.target.value) } : c)), style: { width: 60, marginLeft: 4, padding: "4px 6px", borderRadius: 6, border: "1px solid #2a2a30", background: "#141416", color: "#e0e0e5", fontSize: 11 } })] }), clip.type !== "caption" && _jsxs("label", { children: ["Corte (s) ", _jsx("input", { type: "number", min: 0, step: 0.1, value: clip.offset ?? 0, style: { width: 60 }, onChange: e => setClips(prev => prev.map(c => c.id === clip.id ? { ...c, offset: Number(e.target.value) } : c)) })] }), clip.type === "video" && ["fade", "mono", "muted"].map((key, i) => _jsxs("label", { children: [_jsx("input", { type: "checkbox", checked: !!clip[key], onChange: () => setClips(prev => prev.map(c => c.id === clip.id ? { ...c, [key]: !c[key] } : c)) }), ["Dissolver", "P&B", "Sem som"][i]] }, key)), clip.type === "caption" && (_jsx("input", { value: clip.text || "", onChange: e => updateClipText(selectedClipId, e.target.value), placeholder: "Caption text...", style: { flex: 1, padding: "6px 10px", borderRadius: 6, border: "1px solid #2a2a30", background: "#141416", color: "#e0e0e5", fontSize: 12 } }))] }));
            })()] }));
}
