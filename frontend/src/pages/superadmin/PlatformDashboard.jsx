import { useEffect, useState } from "react";
import superadminApi from "../../api/superadminAxios";

export default function PlatformDashboard() {
  const [data, setData] = useState(null);

  useEffect(() => {
    superadminApi
      .get("/superadmin/dashboard/summary")
      .then((res) => setData(res.data))
      .catch(() => alert("Unauthorized – Super Admin login required"));
  }, []);

  if (!data) return <p>Loading...</p>;

  return (
    <div style={{ padding: 40 }}>
      <h1>Super Admin Dashboard</h1>

      <ul>
        <li>Total Tenants: {data.total_tenants}</li>
        <li>Active Tenants: {data.active_tenants}</li>
        <li>Total Admins: {data.total_admins}</li>
        <li>Total Users: {data.total_users}</li>
        <li>Platform Logs: {data.platform_logs}</li>
      </ul>
    </div>
  );
}
