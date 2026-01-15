import { useState } from "react";
import api from "../../api/axios";

export default function SubmitApproval() {
  const [statusId, setStatusId] = useState("");

  const submit = async () => {
    await api.post("/approval/submit", null, {
      params: { status_id: statusId }
    });
    alert("Submitted for manager approval");
  };

  return (
    <div>
      <h2>Submit for Approval</h2>
      <input placeholder="Status ID" onChange={e => setStatusId(e.target.value)} />
      <button onClick={submit}>Submit</button>
    </div>
  );
}
