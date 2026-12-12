import { jsx as _jsx, Fragment as _Fragment, jsxs as _jsxs } from "react/jsx-runtime";
import { useEffect, useRef, useState } from "react";
const origin = "https://www.photopea.com";
export function Photopea({ imageUrl, onClose, onApprove }) {
    const frame = useRef(null);
    const [step, setStep] = useState("preview");
    const [copy, setCopy] = useState("");
    const [error, setError] = useState("");
    const [loaded, setLoaded] = useState(false);
    const manual = async (file) => {
        if (file.size > 32 * 1024 ** 2 || file.type !== "image/png") {
            setError("Selecione um PNG de até 32 MB.");
            return;
        }
        const data = await file.arrayBuffer();
        if (new Uint8Array(data, 0, Math.min(data.byteLength, 8)).join() !== "137,80,78,71,13,10,26,10") {
            setError("Arquivo PNG inválido.");
            return;
        }
        const reader = new FileReader();
        reader.onload = () => {
            setLoaded(false);
            setError("");
            setCopy(String(reader.result));
            setStep("review");
        };
        reader.readAsDataURL(file);
    };
    const [external, setExternal] = useState(false);
    useEffect(() => {
        const controller = new AbortController();
        const timer = window.setTimeout(() => {
            if (["loading", "opening", "saving"].includes(step)) {
                setError("Photopea sem resposta. Confira a conexão ou volte à prévia.");
            }
        }, 30000);
        async function receive(e) {
            if (e.origin !== origin || !frame.current || e.source !== frame.current.contentWindow)
                return;
            if (step === "loading" && e.data === "done") {
                try {
                    const url = new URL(imageUrl);
                    if (!["data:", "blob:", "https:"].includes(url.protocol))
                        throw Error();
                    const response = await fetch(url, { credentials: "omit", signal: controller.signal, referrerPolicy: "no-referrer" });
                    if (!response.ok)
                        throw Error();
                    const blob = await response.blob();
                    if (!/^image\/(png|jpeg|webp)$/.test(blob.type) || blob.size > 32 * 1024 ** 2)
                        throw Error();
                    const buffer = await blob.arrayBuffer();
                    if (controller.signal.aborted)
                        return;
                    setStep("opening");
                    frame.current?.contentWindow?.postMessage(buffer, origin, [buffer]);
                }
                catch {
                    if (!controller.signal.aborted)
                        setError("Importe uma cópia PNG, JPEG ou WebP de até 32 MB.");
                }
            }
            else if (step === "opening" && e.data === "done") {
                setError("");
                setStep("edit");
            }
            else if (step === "saving" && e.data instanceof ArrayBuffer) {
                const sig = new Uint8Array(e.data, 0, Math.min(e.data.byteLength, 8));
                if (sig.join() !== "137,80,78,71,13,10,26,10" || e.data.byteLength > 32 * 1024 ** 2) {
                    setError("O retorno não é um PNG compatível.");
                    setStep("edit");
                    return;
                }
                const reader = new FileReader();
                reader.onload = () => {
                    if (controller.signal.aborted)
                        return;
                    setCopy(String(reader.result));
                    setLoaded(false);
                    setError("");
                    setStep("review");
                };
                reader.readAsDataURL(new Blob([e.data], { type: "image/png" }));
            }
        }
        window.addEventListener("message", receive);
        return () => {
            controller.abort();
            clearTimeout(timer);
            window.removeEventListener("message", receive);
        };
    }, [step, imageUrl]);
    return _jsxs("div", { role: "dialog", "aria-label": "Photopea", style: { position: "fixed", inset: 0, zIndex: 2000, background: "#15151b", color: "white", display: "flex", flexDirection: "column", padding: 16, gap: 12 }, children: [_jsxs("div", { style: { display: "flex", gap: 12, alignItems: "center" }, children: [_jsx("strong", { children: "Photopea \u00B7 c\u00F3pia de trabalho" }), step === "preview" && _jsx("button", { onClick: () => { setExternal(false); setStep("loading"); }, children: "Enviar c\u00F3pia ao Photopea" }), step === "edit" && _jsx("button", { onClick: () => {
                            setStep("saving");
                            frame.current?.contentWindow?.postMessage('app.activeDocument.saveToOE("png");', origin);
                        }, children: "Revisar PNG" }), step === "review" && _jsxs(_Fragment, { children: [_jsx("button", { disabled: !loaded, onClick: () => onApprove(copy), children: "Aprovar c\u00F3pia na galeria" }), _jsx("button", { onClick: () => setStep(external ? "preview" : "edit"), children: "Voltar \u00E0 edi\u00E7\u00E3o" }), _jsx("a", { style: { color: "#e879f9" }, download: "studio-copia.png", href: copy, children: "Baixar PNG" })] }), ["opening", "loading", "saving"].includes(step) && _jsx("span", { children: "Aguardando Photopea\u2026" }), _jsx("button", { style: { marginLeft: "auto" }, onClick: onClose, children: "Fechar" })] }), error && _jsxs("div", { role: "alert", children: [error, " ", _jsx("button", { onClick: () => { setStep("preview"); setError(""); }, children: "Voltar \u00E0 pr\u00E9via" })] }), step === "preview" && _jsx("p", { children: "O editor externo receber\u00E1 a imagem selecionada ao clicar em enviar. O original ser\u00E1 preservado." }), step === "preview" && _jsxs("div", { style: { display: "flex", gap: 18 }, children: [_jsx("a", { href: origin + "/", style: { color: "#e879f9" }, target: "_blank", rel: "noopener noreferrer", children: "Abrir Photopea em outra aba" }), _jsxs("label", { children: ["Revisar PNG exportado ", _jsx("input", { type: "file", accept: "image/png", onChange: e => {
                                    const file = e.target.files?.[0];
                                    if (file) {
                                        setExternal(true);
                                        void manual(file);
                                    }
                                } })] })] }), step !== "preview" && !external && _jsx("iframe", { ref: frame, title: "Editor Photopea", src: origin + "/", referrerPolicy: "no-referrer", sandbox: "allow-scripts allow-same-origin allow-downloads", style: { flex: 1, border: 0, display: step === "review" ? "none" : "block" } }), (step === "preview" || step === "review") && _jsxs("div", { style: { display: "flex", justifyContent: "center", gap: 16, minHeight: 0 }, children: [_jsx("img", { alt: "Original", src: imageUrl, style: { maxWidth: "48%", objectFit: "contain" } }), step === "review" && _jsx("img", { alt: "C\u00F3pia para aprova\u00E7\u00E3o", src: copy, style: { maxWidth: "48%", objectFit: "contain" }, onLoad: () => setLoaded(true) })] })] });
}
