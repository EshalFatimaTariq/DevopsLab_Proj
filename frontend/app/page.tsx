import Link from "next/link";

export default function HomePage() {
  return (
    <section>
      <h1 style={{ fontSize: "2.2rem", marginBottom: "12px" }}>
        Explainable Academic Productivity Prediction Platform
      </h1>
      <p style={{ color: "#94a3b8", lineHeight: 1.7 }}>
        BS Software Engineering Semester VII DevOps Capstone Project (Roll No: <strong>232033</strong>).
        Predicts student academic productivity impact using digital distraction metrics,
        leakage-aware behavioral feature engineering, Random Forest classification, and SHAP/LIME explainability.
      </p>
      <div style={{ display: "flex", gap: "12px", marginTop: "24px" }}>
        <Link href="/survey" style={{ background: "#0284c7", color: "#fff", padding: "10px 18px", borderRadius: "6px", textDecoration: "none" }}>
          Take Student Survey
        </Link>
        <Link href="/dashboard" style={{ border: "1px solid #38bdf8", color: "#38bdf8", padding: "10px 18px", borderRadius: "6px", textDecoration: "none" }}>
          Open Dashboard
        </Link>
      </div>
    </section>
  );
}
