import { useEffect, useState } from "react";
import superadminApi from "../../api/superadminAxios";

export default function PlatformLogs() {
  const [logs, setLogs] = useState([]);

  useEffect(() => {
    superadminApi
      .get("/superadmin/dashboard/logs")
      .then((res) => setLogs(res.data))
      .catch(() => alert("Unauthorized – Super Admin login required"));
  }, []);

  return (
    <div style={{ padding: 40 }}>
      <h2>Platform Logs</h2>
      <ul>
        {logs.map((l) => (
          <li key={l.id}>
            [{l.actor_role}] {l.action} – {l.message}
          </li>
        ))}
      </ul>
    </div>
  );
}
