import { useEffect, useState } from "react";
import api from "../../api/axios";
import AdminLayout from "../../layouts/AdminLayout";

export default function ServicesPage() {
  const [name, setName] = useState("");
  const [services, setServices] = useState([]);

  const load = () => {
    api.get("/services/list").then(res => setServices(res.data));
  };

  useEffect(load, []);

  const create = async (e) => {
    e.preventDefault();
    await api.post("/services/create", null, { params: { name } });
    setName("");
    load();
  };

  return (
    <AdminLayout>
      <h2>Services</h2>

      <form onSubmit={create}>
        <input
          placeholder="Service Name (GSTR-1)"
          value={name}
          onChange={e => setName(e.target.value)}
        />
        <button>Add</button>
      </form>

      <ul>
        {services.map(s => (
          <li key={s.id}>{s.name}</li>
        ))}
      </ul>
    </AdminLayout>
  );
}
