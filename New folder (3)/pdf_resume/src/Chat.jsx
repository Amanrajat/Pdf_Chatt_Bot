import { useState } from "react";
import { sendChat, uploadResume, tailorResume } from "./api";

export default function Chat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const [resumeText, setResumeText] = useState("");
  const [jobDesc, setJobDesc] = useState("");
  const [file, setFile] = useState(null);
  const [downloadUrl, setDownloadUrl] = useState("");

  const sendMessage = async () => {
    if (!input.trim()) return;

    setMessages((prev) => [...prev, { role: "user", text: input }]);

    const res = await sendChat(input);

    setMessages((prev) => [
      ...prev,
      { role: "bot", text: res.response },
    ]);

    setInput("");
  };

  const handleUpload = async () => {
    const res = await uploadResume(file, resumeText);
    setResumeText(res.resume_text || "");
    alert("Resume loaded successfully");
  };

  const handleTailor = async () => {
    const res = await tailorResume(jobDesc, resumeText, "pdf");
    setDownloadUrl(`http://127.0.0.1:8000${res.download_url}`);
  };

  return (
    <div className="container">
      <h2>AI Resume Chatbot</h2>

      {/* Chat Window */}
      <div className="chat-box">
        {messages.map((m, i) => (
          <div key={i} className={m.role}>
            {m.text}
          </div>
        ))}
      </div>

      <input
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Type a message..."
      />
      <button onClick={sendMessage}>Send</button>

      <hr />

      <h3>Resume Input</h3>
      <textarea
        placeholder="Paste resume text"
        value={resumeText}
        onChange={(e) => setResumeText(e.target.value)}
      />

      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload}>Load Resume</button>

      <h3>Job Description</h3>
      <textarea
        placeholder="Paste job description"
        value={jobDesc}
        onChange={(e) => setJobDesc(e.target.value)}
      />

      <button onClick={handleTailor}>Generate Tailored Resume</button>

      {downloadUrl && (
        <p>
          <a href={downloadUrl} target="_blank">
            Download Resume
          </a>
        </p>
      )}
    </div>
  );
}
