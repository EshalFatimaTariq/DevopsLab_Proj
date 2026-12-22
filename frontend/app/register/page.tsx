export default function Page() {
  return (
    <section>
      <h1 style={{ fontSize: "1.8rem", marginBottom: "10px" }}>Create Account</h1>
      <p style={{ color: "#94a3b8", lineHeight: 1.7 }}>Register a new student account via POST /api/auth/register with bcrypt password hashing.</p>
    </section>
  );
}
