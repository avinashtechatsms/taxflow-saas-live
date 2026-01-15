import { useEffect, useState } from "react";
import api from "../../api/axios";
import AdminLayout from "../../layouts/AdminLayout";

export default function AdminDashboard() {
  const [data, setData] = useState(null);

  useEffect(() => {
    api.get("/dashboard/summary").then((res) => {
      setData(res.data);
    });
  }, []);

  if (!data) return <p>Loading...</p>;

  return (
    <AdminLayout>
      <h2>Admin Dashboard</h2>

      <div style={{ display: "flex", gap: 20 }}>
        <Card title="Total Services" value={data.total_services} />
        <Card title="Pending" value={data.pending_services} />
        <Card title="Completed" value={data.completed_services} />
        <Card title="Sent to CA" value={data.sent_to_external_ca} />
      </div>
    </AdminLayout>
  );
}

function Card({ title, value }) {
  return (
    <div style={{
      background: "#fff",
      padding: 20,
      borderRadius: 8,
      minWidth: 150,
      boxShadow: "0 2px 6px rgba(0,0,0,0.1)"
    }}>
      <h4>{title}</h4>
      <h2>{value}</h2>
    </div>
  );
}
