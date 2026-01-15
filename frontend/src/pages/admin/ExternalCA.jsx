import { useState } from "react";
import api from "../../api/axios";
import AdminLayout from "../../layouts/AdminLayout";

export default function ExternalCA() {
  const [statusId, setStatusId] = useState("");
  const [file, setFile] = useState(null);

  const send = async () => {
    await api.post("/external-ca/send", null, {
      params: { status_id: statusId }
    });
    alert("Sent to External CA");
  };

  const upload = async () => {
    const form = new FormData();
    form.append("file", file);
    await api.post("/external-ca/upload-filed", form, {
      params: { status_id: statusId }
    });
    alert("CA filed document uploaded");
  };

  return (
    <AdminLayout>
      <h2>External CA Flow</h2>
      <input placeholder="Status ID" onChange={e => setStatusId(e.target.value)} /><br /><br />
      <button onClick={send}>Send to CA</button><br /><br />
      <input type="file" onChange={e => setFile(e.target.files[0])} />
      <button onClick={upload}>Upload CA Filed</button>
    </AdminLayout>
  );
}
