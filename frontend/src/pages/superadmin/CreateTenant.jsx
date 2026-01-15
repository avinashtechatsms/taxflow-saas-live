import { useState } from "react";
import superadminApi from "../../api/superadminAxios";

export default function CreateTenant() {
  const [form, setForm] = useState({
    office_name: "",
    domain: "",
    admin_name: "",
    admin_email: "",
    admin_password: ""
  });

  const submit = async (e) => {
    e.preventDefault();
    await api.post("/superadmin/tenants/create", null, {
      params: form,
      headers: {
        Authorization: "Bearer " + localStorage.getItem("superadmin_token")
      }
    });
    alert("Tenant created");
  };

  return (
    <div style={{ padding: 30 }}>
      <h2>Create CA Office (Tenant)</h2>
      {Object.keys(form).map(key => (
        <div key={key}>
          <input
            placeholder={key.replace("_", " ")}
            onChange={e => setForm({ ...form, [key]: e.target.value })}
          /><br /><br />
        </div>
      ))}
      <button onClick={submit}>Create</button>
    </div>
  );
}
