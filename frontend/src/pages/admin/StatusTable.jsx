import { useEffect, useState } from "react";
import api from "../../api/axios";
import AdminLayout from "../../layouts/AdminLayout";

export default function StatusTablePage() {
  const [records, setRecords] = useState([]);
  const [month, setMonth] = useState("");

  const load = () => {
    api.get("/reports/by-month", { params: { month } })
      .then(res => setRecords(res.data));
  };

  return (
    <AdminLayout>
      <h2>Monthly Status</h2>

      <input placeholder="YYYY-MM" onChange={e => setMonth(e.target.value)} />
      <button onClick={load}>Load</button>

      <table border="1" cellPadding="8">
        <thead>
          <tr>
            <th>Status ID</th>
            <th>Client</th>
            <th>Service</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          {records.map(r => (
            <tr key={r.id}>
              <td>{r.id}</td>
              <td>{r.client_id}</td>
              <td>{r.service_id}</td>
              <td>{r.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </AdminLayout>
  );
}
