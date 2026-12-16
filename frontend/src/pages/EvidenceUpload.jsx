import React, { useState } from "react";
import axios from "axios";

function EvidenceUpload() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = async () => {
    if (!file) return alert("Seleccioná un archivo primero");
    const formData = new FormData();
    formData.append("file", file);
    setLoading(true);
    try {
      const res = await axios.post("http://127.0.0.1:5000/api/forensic/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" }
      });
      setResult(res.data);
    } catch (err) {
      alert("Error al subir: " + err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{maxWidth: 700, margin: "2rem auto", padding: "1rem", background: "#222", color: "#fff", borderRadius: 8}}>
      <h2>🔍 Subir evidencia digital</h2>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} style={{margin: "1rem 0"}} />
      <div>
        <button onClick={handleUpload} disabled={loading} style={{padding: "8px 16px"}}>
          {loading ? "Analizando..." : "Analizar"}
        </button>
      </div>

      {result && (
        <div style={{marginTop: 16, textAlign: "left"}}>
          <h4>📊 Resultado del análisis</h4>
          <pre style={{whiteSpace: "pre-wrap"}}>{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}

export default EvidenceUpload;
