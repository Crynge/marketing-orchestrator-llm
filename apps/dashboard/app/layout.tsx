import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Marketing Orchestrator LLM",
  description:
    "Autonomous omnichannel marketing orchestrator with LLM agents, dynamic budget reallocation, policy controls, and counterfactual analysis."
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
