import React from "react";
import Link from "next/link";

export const metadata = {
  title: "232033 | Academic Productivity XAI Platform",
  description: "An Explainable Machine Learning Framework for Academic Productivity Prediction",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: "system-ui, sans-serif", margin: 0, background: "#0f172a", color: "#e2e8f0" }}>
        <nav style={{ display: "flex", gap: "16px", padding: "16px 24px", background: "#1e293b", flexWrap: "wrap" }}>
          <Link href="/" style={{ color: "#38bdf8", fontWeight: 700, textDecoration: "none" }}>232033 XAI</Link>
          <Link href="/dashboard" style={{ color: "#cbd5e1", textDecoration: "none" }}>Dashboard</Link>
          <Link href="/survey" style={{ color: "#cbd5e1", textDecoration: "none" }}>Survey</Link>
          <Link href="/results" style={{ color: "#cbd5e1", textDecoration: "none" }}>Results</Link>
          <Link href="/shap" style={{ color: "#cbd5e1", textDecoration: "none" }}>SHAP</Link>
          <Link href="/lime" style={{ color: "#cbd5e1", textDecoration: "none" }}>LIME</Link>
          <Link href="/feature-importance" style={{ color: "#cbd5e1", textDecoration: "none" }}>Feature Importance</Link>
          <Link href="/history" style={{ color: "#cbd5e1", textDecoration: "none" }}>History</Link>
          <Link href="/dataset" style={{ color: "#cbd5e1", textDecoration: "none" }}>Dataset</Link>
          <Link href="/about" style={{ color: "#cbd5e1", textDecoration: "none" }}>About</Link>
          <Link href="/login" style={{ color: "#38bdf8", textDecoration: "none", marginLeft: "auto" }}>Login</Link>
          <Link href="/register" style={{ color: "#38bdf8", textDecoration: "none" }}>Register</Link>
        </nav>
        <main style={{ maxWidth: "1100px", margin: "0 auto", padding: "32px 24px" }}>{children}</main>
      </body>
    </html>
  );
}
