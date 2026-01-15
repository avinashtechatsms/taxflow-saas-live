import { useState } from "react";
import api from "../../api/axios";
import AdminLayout from "../../layouts/AdminLayout";

export default function StaffAssignPage() {
  const [statusId, setStatusId] = useState("");
  const [staffId, setStaffId] = useState("");

  const assign = async (e) => {
    e.preventDefault();
    await api.post("/assign/staff", null, {
      params: { status_id: statusId, staff_id: staffId }
    });
    alert("Staff assigned");
  };

  return (
    <AdminLayout>
      <h2>Assign Staff to Service</h2>

      <form onSubmit={assign}>
        <input placeholder="Status ID"
          onChange={e => setStatusId(e.target.value)} /><br /><br />
        <input placeholder="Staff ID"
          onChange={e => setStaffId(e.target.value)} /><br /><br />
        <button>Assign</button>
      </form>
    </AdminLayout>
  );
}
