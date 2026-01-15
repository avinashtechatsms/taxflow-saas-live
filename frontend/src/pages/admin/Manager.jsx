import { useState } from "react";
import api from "../../api/axios";
import AdminLayout from "../../layouts/AdminLayout";

export default function ManagerPage() {
  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [result, setResult] = useState("");

  const submit = async (e) => {
    e.preventDefault();
    const res = await api.post("/manager/create", null, {
      params: { full_name: fullName, email }
    });
    setResult(`Manager created. Temp password: ${res.data.temporary_password}`);
  };

  return (
    <AdminLayout>
      <h2>Create Manager</h2>
      <form onSubmit={submit}>
        <input placeholder="Full Name" onChange={e => setFullName(e.target.value)} /><br /><br />
        <input placeholder="Email" onChange={e => setEmail(e.target.value)} /><br /><br />
        <button>Create</button>
      </form>
      {result && <p>{result}</p>}
    </AdminLayout>
  );
}
