import { useEffect, useRef, useState } from "react";

const origin = "https://www.photopea.com";

interface Props {
  imageUrl: string;
  onClose: () => void;
  onApprove: (copy: string) => void;
}

export function Photopea({imageUrl, onClose, onApprove}: Props) {
  const frame = useRef<HTMLIFrameElement>(null);
  const [step,setStep] = useState<"preview"|"loading"|"opening"|"edit"|"saving"|"review">("preview");
  const [copy,setCopy] = useState("");
  const [error,setError] = useState("");
  const [loaded,setLoaded] = useState(false);
  const manual = async (file: File) => {
    if (file.size > 32*1024**2 || file.type !== "image/png") {
      setError("Selecione um PNG de até 32 MB.");
      return;
    }
    const data = await file.arrayBuffer();
    if (new Uint8Array(data,0,Math.min(data.byteLength,8)).join() !== "137,80,78,71,13,10,26,10") {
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
      if (["loading","opening","saving"].includes(step)) {
        setError("Photopea sem resposta. Confira a conexão ou volte à prévia.");
      }
    }, 30000);
    async function receive(e: MessageEvent) {
      if (e.origin !== origin || !frame.current || e.source !== frame.current.contentWindow) return;
      if (step === "loading" && e.data === "done") {
        try {
          const url = new URL(imageUrl);
          if (!["data:","blob:","https:"].includes(url.protocol)) throw Error();
          const response = await fetch(url, { credentials:"omit", signal:controller.signal, referrerPolicy:"no-referrer" });
          if (!response.ok) throw Error();
          const blob = await response.blob();
          if (!/^image\/(png|jpeg|webp)$/.test(blob.type) || blob.size > 32*1024**2) throw Error();
          const buffer = await blob.arrayBuffer();
          if (controller.signal.aborted) return;
          setStep("opening");
          frame.current?.contentWindow?.postMessage(buffer,origin,[buffer]);
        } catch {
          if (!controller.signal.aborted) setError("Importe uma cópia PNG, JPEG ou WebP de até 32 MB.");
        }
      } else if (step === "opening" && e.data === "done") {
        setError("");
        setStep("edit");
      } else if (step === "saving" && e.data instanceof ArrayBuffer) {
        const sig = new Uint8Array(e.data,0,Math.min(e.data.byteLength,8));
        if (sig.join() !== "137,80,78,71,13,10,26,10" || e.data.byteLength > 32*1024**2) {
          setError("O retorno não é um PNG compatível.");
          setStep("edit");
          return;
        }
        const reader = new FileReader();
        reader.onload = () => {
          if (controller.signal.aborted) return;
          setCopy(String(reader.result));
          setLoaded(false);
          setError("");
          setStep("review");
        };
        reader.readAsDataURL(new Blob([e.data], {type:"image/png"}));
      }
    }
    window.addEventListener("message",receive);
    return () => {
      controller.abort();
      clearTimeout(timer);
      window.removeEventListener("message",receive);
    };
  }, [step,imageUrl]);
  return <div role="dialog" aria-label="Photopea" style={{position:"fixed",inset:0,zIndex:2000,background:"#15151b",color:"white",display:"flex",flexDirection:"column",padding:16,gap:12}}>
    <div style={{display:"flex",gap:12,alignItems:"center"}}>
      <strong>Photopea · cópia de trabalho</strong>
      {step === "preview" && <button onClick={() => {setExternal(false); setStep("loading");}}>Enviar cópia ao Photopea</button>}
      {step === "edit" && <button onClick={() => {
        setStep("saving");
        frame.current?.contentWindow?.postMessage('app.activeDocument.saveToOE("png");',origin);
      }}>Revisar PNG</button>}
      {step === "review" && <>
        <button disabled={!loaded} onClick={() => onApprove(copy)}>Aprovar cópia na galeria</button>
        <button onClick={() => setStep(external ? "preview" : "edit")}>Voltar à edição</button>
        <a style={{color:"#e879f9"}} download="studio-copia.png" href={copy}>Baixar PNG</a>
      </>}
      {["opening","loading","saving"].includes(step) && <span>Aguardando Photopea…</span>}
      <button style={{marginLeft:"auto"}} onClick={onClose}>Fechar</button>
    </div>
    {error && <div role="alert">{error} <button onClick={() => {setStep("preview"); setError("");}}>Voltar à prévia</button></div>}
    {step === "preview" && <p>O editor externo receberá a imagem selecionada ao clicar em enviar. O original será preservado.</p>}
    {step === "preview" && <div style={{display:"flex",gap:18}}>
      <a href={origin + "/"} style={{color:"#e879f9"}} target="_blank" rel="noopener noreferrer">Abrir Photopea em outra aba</a>
      <label>Revisar PNG exportado <input type="file" accept="image/png" onChange={e => {
        const file = e.target.files?.[0];
        if (file) { setExternal(true); void manual(file); }
      }}/></label>
    </div>}
    {step !== "preview" && !external && <iframe ref={frame} title="Editor Photopea" src={origin + "/"} referrerPolicy="no-referrer"
      sandbox="allow-scripts allow-same-origin allow-downloads" style={{flex:1,border:0,display:step==="review"?"none":"block"}}/>}
    {(step === "preview" || step === "review") && <div style={{display:"flex",justifyContent:"center",gap:16,minHeight:0}}>
      <img alt="Original" src={imageUrl} style={{maxWidth:"48%",objectFit:"contain"}}/>
      {step==="review" && <img alt="Cópia para aprovação" src={copy} style={{maxWidth:"48%",objectFit:"contain"}} onLoad={() => setLoaded(true)}/>}
    </div>}
  </div>;
}
