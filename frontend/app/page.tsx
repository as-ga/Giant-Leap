"use client";

import { useEffect, useState } from "react";
import PromptInput from "@/components/PromptInput";
import AgentSteps from "@/components/AgentSteps";
import OutputPanel from "@/components/OutputPanel";
import { generateCode, healthCheck, AgentStepResponse } from "@/lib/api";
import { useServer } from "@/context/serverContext";

export default function Home() {
  const { isServerConnected, setIsServerConnected } = useServer();
  const [steps, setSteps] = useState<AgentStepResponse[]>([]);
  const [output, setOutput] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  // Check backend connection on mount
  useEffect(() => {
    (async () => {
      try {
        await healthCheck();
        setIsServerConnected(true);
      } catch (err) {
        if (isServerConnected) setIsServerConnected(false);
        console.error("Backend connection failed:", err);
      }
    })();
  }, [setIsServerConnected, isServerConnected]);

  const handleGenerate = async (prompt: string, context?: string) => {
    setIsLoading(true);
    setError("");
    setSteps([]);
    setOutput("");

    try {
      const response = await generateCode(prompt, context);

      if (response.success) {
        setSteps(response.steps);
        setOutput(response.final_output);
      } else {
        setError("Generation failed");
      }
    } catch (err) {
      const errorMessage =
        err instanceof Error ? err.message : "Failed to generate code";
      setError(errorMessage);
      console.error("Generation error:", err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex flex-col">
      {/* Header */}
      <Header />

      <main className="w-full my-2 px-4 sm:px-6 lg:px-8">
        {!isServerConnected && (
          <div className="w-full my-2 p-2 pl-4 bg-linear-to-r from-red-50 to-rose-50 border-2 border-red-300 rounded-xl animate-fade-in shadow-lg">
            <p className="text-red-800 font-bold text-lg mb-1">
              ⚠️ Backend Not Connected
            </p>
            <p className="text-red-700 text-sm pl-2">
              Make sure the backend is running on http://localhost:8000
            </p>
          </div>
        )}
        {/* Main Content */}
        <div className="w-full flex flex-col md:flex-row gap-6">
          {/* Left Column - Input */}
          <div className="w-full md:w-1/2 lg:w-3/5">
            <PromptInput onSubmit={handleGenerate} isLoading={isLoading} />
          </div>

          {/* Right Column - Steps and Output */}
          <div className="w-full md:w-1/2 lg:w-2/5 flex flex-col gap-6">
            <AgentSteps steps={steps} isLoading={isLoading} />
            <OutputPanel output={output} isLoading={isLoading} error={error} />
          </div>
        </div>
      </main>

      {/* Footer */}
      <Footer />
    </div>
  );
}

const Header = () => {
  const { isServerConnected } = useServer();

  return (
    <header className="border-b-2 border-white/20 bg-white/5 backdrop-blur-lg sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3">
        <div className="flex items-center justify-between">
          <div className="flex-1">
            <h1 className="text-5xl font-black mb-1 flex items-center gap-3">
              🤖 <span className="gradient-text">AI Autonomous Developer</span>
            </h1>
            <p className="text-gray-700 text-sm font-bold block">
              Multi-agent code generation system powered by Gemini AI
            </p>
          </div>
          <div
            className={`px-7 py-3 bg-linear-to-r rounded-full text-xs font-black whitespace-nowrap shadow-2xl transition-all duration-300 uppercase tracking-wider text-white p-3 ${
              isServerConnected
                ? "from-green-500 via-emerald-500 to-teal-600 animate-pulse-soft"
                : "from-red-500 via-rose-500 to-pink-600 "
            }`}
          >
            {isServerConnected ? "✓ Backend Ready" : "✗ Backend Offline"}
          </div>
        </div>
      </div>
    </header>
  );
};

const Footer = () => (
  <footer className="border-t-2 border-white/20 bg-white/5 backdrop-blur-lg mt-auto flex items-center justify-center">
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 text-center">
      <p className="text-gray-800 text-sm font-black">
        AI Autonomous Developer Assistant v1.0.0 • Built with ❤️ using FastAPI &
        Next.js
      </p>
      <p className="text-gray-700 text-xs mt-2 font-semibold">
        © 2026 AI Assistant. All rights reserved.
      </p>
    </div>
  </footer>
);
