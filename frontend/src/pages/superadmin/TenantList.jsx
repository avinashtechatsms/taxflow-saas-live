import { useEffect, useState } from "react";


export default function TenantList() {
  const [list, setList] = useState([]);

  useEffect(() => {
    api.get("/superadmin/tenants/list", {
      headers: {
        Authorization: "Bearer " + localStorage.getItem("superadmin_token")
      }
    }).then(res => setList(res.data));
  }, []);

  return (
    <div style={{ padding: 30 }}>
      <h2>Tenants</h2>
      <ul>
        {list.map(t => (
          <li key={t.id}>
            {t.name} ({t.domain}) – {t.status}
          </li>
        ))}
      </ul>
    </div>
  );
}
