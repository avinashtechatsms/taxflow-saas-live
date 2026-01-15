import { useEffect, useState } from "react";
import api from "../../api/axios";

export default function ClientDashboard() {
  const [records, setRecords] = useState([]);

  useEffect(() => {
    api.get("/reports/by-status", { params: { status: "completed" } })
      .then(res => setRecords(res.data));
  }, []);

  return (
    <div>
      <h2>My Services</h2>
      <ul>
        {records.map(r => (
          <li key={r.id}>
            Service #{r.service_id} – {r.status}
          </li>
        ))}
      </ul>
    </div>
  );
}
