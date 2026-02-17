import { useState } from "react";
import "./App.css";


function App() {
  const [pergunta, setPergunta] = useState("");
  const [resposta, setResposta] = useState("");
  const [file, setFile] = useState<File | null>(null);

  const enviarPergunta = async () => {
    const response = await fetch("http://127.0.0.1:8000/api/perguntar", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ pergunta }),
    });

    const data = await response.json();
    setResposta(data.resposta);
  };

  const enviarArquivo = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    await fetch("http://127.0.0.1:8000/api/upload", {
      method: "POST",
      body: formData,
    });

    alert("PDF enviado com sucesso!");
  };

  return (
  <div className="container">
    <div className="card">
      <h1>Agente de IA - RAG </h1>

      <div className="section">
        <h2>Upload de PDF</h2>
        <input
          type="file"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
        />
        <button onClick={enviarArquivo}>Enviar PDF</button>
      </div>

      <div className="section">
        <h2>Fazer pergunta</h2>
        <input
          type="text"
          value={pergunta}
          onChange={(e) => setPergunta(e.target.value)}
          placeholder="Digite sua pergunta..."
        />
        <button onClick={enviarPergunta}>Perguntar</button>
      </div>

      <div className="resposta">
        <h3>Resposta:</h3>
        <p>{resposta}</p>
      </div>
    </div>
  </div>
);

}

export default App;
