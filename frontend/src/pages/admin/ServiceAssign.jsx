import { useEffect, useState } from "react";
import api from "../../api/axios";
import AdminLayout from "../../layouts/AdminLayout";

export default function ServiceAssignPage() {
  const [clients, setClients] = useState([]);
  const [services, setServices] = useState([]);
  const [clientId, setClientId] = useState("");
  const [serviceId, setServiceId] = useState("");
  const [month, setMonth] = useState("");

  useEffect(() => {
    api.get("/services/list").then(r => setServices(r.data));
    // simple client list (reuse users)
    api.get("/reports/by-status?status=pending").then(r => {
      const uniq = {};
      r.data.forEach(x => uniq[x.client_id] = x.client_id);
      setClients(Object.keys(uniq));
    });
  }, []);

  const assign = async (e) => {
    e.preventDefault();
    await api.post("/assign/client", null, {
      params: { client_id: clientId, service_id: serviceId, month }
    });
    alert("Service assigned");
  };

  return (
    <AdminLayout>
      <h2>Assign Service to Client</h2>

      <form onSubmit={assign}>
        <input placeholder="Client ID" value={clientId}
          onChange={e => setClientId(e.target.value)} /><br /><br />

        <select onChange={e => setServiceId(e.target.value)}>
          <option>Select Service</option>
          {services.map(s => (
            <option key={s.id} value={s.id}>{s.name}</option>
          ))}
        </select><br /><br />

        <input placeholder="Month (YYYY-MM)"
          value={month}
          onChange={e => setMonth(e.target.value)} /><br /><br />

        <button>Assign</button>
      </form>
    </AdminLayout>
  );
}
