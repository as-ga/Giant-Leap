import type { Metadata } from "next";
import "./globals.css";
import { ServerProvider as ContextProvider } from "@/context/serverContext";

export const metadata: Metadata = {
  title: "AI Autonomous Developer Assistant",
  description: "Multi-agent system for autonomous code generation",
};

function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>
        <ContextProvider>{children}</ContextProvider>
      </body>
    </html>
  );
}
export default RootLayout;
