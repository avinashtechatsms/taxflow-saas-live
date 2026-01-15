import { useState } from "react";
import api from "../../api/axios";
import AdminLayout from "../../layouts/AdminLayout";

export default function FinalComplete() {
  const [statusId, setStatusId] = useState("");

  const complete = async () => {
    await api.post("/approval/admin-complete", null, {
      params: { status_id: statusId }
    });
    alert("Service marked completed");
  };

  return (
    <AdminLayout>
      <h2>Admin Final Completion</h2>
      <input placeholder="Status ID" onChange={e => setStatusId(e.target.value)} />
      <button onClick={complete}>Complete</button>
    </AdminLayout>
  );
}
