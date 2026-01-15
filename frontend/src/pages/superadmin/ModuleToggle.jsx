import { useState } from "react";
import superadminApi from "../../api/superadminAxios";

const MODULES = ["gst", "itr", "audit", "external_ca"];

export default function ModuleToggle() {
  const [tenantId, setTenantId] = useState("");
  const [modules, setModules] = useState({});

  const toggle = async (m, value) => {
    await api.post("/superadmin/modules/set", null, {
      params: {
        tenant_id: tenantId,
        module_name: m,
        is_enabled: value
      },
      headers: {
        Authorization: "Bearer " + localStorage.getItem("superadmin_token")
      }
    });
    alert("Updated");
  };

  return (
    <div style={{ padding: 30 }}>
      <h2>Tenant Module Control</h2>

      <input
        placeholder="Tenant ID"
        onChange={e => setTenantId(e.target.value)}
      />

      {MODULES.map(m => (
        <div key={m}>
          <label>{m.toUpperCase()}</label>
          <input
            type="checkbox"
            onChange={e => toggle(m, e.target.checked)}
          />
        </div>
      ))}
    </div>
  );
}
