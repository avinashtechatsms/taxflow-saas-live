import { useState } from "react";
import api from "../../api/axios";

export default function ManagerApprove() {
  const [statusId, setStatusId] = useState("");

  const approve = async () => {
    await api.post("/approval/manager-approve", null, {
      params: { status_id: statusId }
    });
    alert("Approved by Manager");
  };

  return (
    <div>
      <h2>Manager Approval</h2>
      <input placeholder="Status ID" onChange={e => setStatusId(e.target.value)} />
      <button onClick={approve}>Approve</button>
    </div>
  );
}
