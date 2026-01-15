import { useState } from "react";
import api from "../../api/axios";

export default function UploadPage() {
  const [statusId, setStatusId] = useState("");
  const [file, setFile] = useState(null);

  const upload = async (e) => {
    e.preventDefault();
    const form = new FormData();
    form.append("file", file);

    await api.post("/documents/upload", form, {
      params: { status_id: statusId },
      headers: { "Content-Type": "multipart/form-data" }
    });

    alert("Document uploaded");
  };

  return (
    <div>
      <h2>Upload Service Document</h2>
      <form onSubmit={upload}>
        <input placeholder="Status ID" onChange={e => setStatusId(e.target.value)} /><br /><br />
        <input type="file" onChange={e => setFile(e.target.files[0])} /><br /><br />
        <button>Upload</button>
      </form>
    </div>
  );
}
