export default function DynamicForm({ fields, onSubmit }) {
  return (
    <form onSubmit={onSubmit}>
      {fields.map(f => (
        <div key={f.name}>
          <label>{f.label}</label><br />
          <input type={f.type} required={f.required} name={f.name} />
        </div>
      ))}
      <button>Submit</button>
    </form>
  );
}
