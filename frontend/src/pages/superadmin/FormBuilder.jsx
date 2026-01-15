import { useState } from "react";
import superadminApi from "../../api/superadminAxios";

export default function FormBuilder() {
  const [formName, setFormName] = useState("client");
  const [fields, setFields] = useState([]);

  const addField = () => {
    setFields([...fields, { name: "", label: "", type: "text", required: false }]);
  };

  const updateField = (i, key, val) => {
    const copy = [...fields];
    copy[i][key] = val;
    setFields(copy);
  };

  const save = async () => {
    await api.post("/superadmin/forms/save", {
      params: {
        form_name: formName,
        fields
      },
      headers: {
        Authorization: "Bearer " + localStorage.getItem("superadmin_token")
      }
    });
    alert("Form saved");
  };

  return (
    <div style={{ padding: 30 }}>
      <h2>Form Builder</h2>

      <select onChange={e => setFormName(e.target.value)}>
        <option value="client">Client</option>
        <option value="staff">Staff</option>
        <option value="service">Service</option>
      </select>

      <button onClick={addField}>Add Field</button>

      {fields.map((f, i) => (
        <div key={i}>
          <input placeholder="name" onChange={e => updateField(i, "name", e.target.value)} />
          <input placeholder="label" onChange={e => updateField(i, "label", e.target.value)} />
          <select onChange={e => updateField(i, "type", e.target.value)}>
            <option>text</option>
            <option>email</option>
            <option>number</option>
            <option>date</option>
          </select>
          <label>
            Required
            <input type="checkbox" onChange={e => updateField(i, "required", e.target.checked)} />
          </label>
        </div>
      ))}

      <button onClick={save}>Save Form</button>
    </div>
  );
}
