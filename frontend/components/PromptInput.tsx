"use client";

import { useServer } from "@/context/serverContext";
import { useState } from "react";

interface PromptInputProps {
  onSubmit: (prompt: string, context?: string) => void;
  isLoading: boolean;
}

export default function PromptInput({ onSubmit, isLoading }: PromptInputProps) {
  const { isServerConnected } = useServer();
  const [prompt, setPrompt] = useState("");
  const [context, setContext] = useState("");
  const [showContext, setShowContext] = useState(false);

  const handleSubmit = () => {
    if (prompt.trim()) {
      onSubmit(prompt, context || undefined);
    }
  };

  return (
    <div className="rounded-3xl p-4 transition-all duration-500 hover:shadow-2xl animate-fade-in border-2 border-white/50 bg-white/95 backdrop-blur-xl shadow-2xl">
      <div className="mb-6">
        <h2 className="text-4xl font-black  mb-1">
          ✨<span className="gradient-text">Your Task</span>
        </h2>
        <p className="text-sm text-gray-700 font-semibold">
          Describe what you want to build
        </p>
      </div>

      <textarea
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
        placeholder="e.g., Create a Python function to validate email addresses with proper error handling and unit tests"
        disabled={isLoading || !isServerConnected}
        className="w-full p-5 border-2 border-gray-300 rounded-2xl resize-none focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 focus:bg-white disabled:bg-gray-200 disabled:cursor-not-allowed transition-all duration-200 placeholder-gray-500 bg-white font-medium text-gray-900 text-base"
        rows={6}
      />

      {showContext && (
        <div className="mt-5 p-5 bg-gradient-to-br from-blue-100 via-purple-100 to-pink-100 rounded-2xl border-2 border-blue-300 shadow-lg animate-fade-in">
          <label className="block text-sm font-black text-gray-900 mb-3 flex items-center gap-2">
            📝 Additional Context
          </label>
          <textarea
            value={context}
            onChange={(e) => setContext(e.target.value)}
            placeholder="Any additional context, constraints, or specific requirements..."
            disabled={isLoading || !isServerConnected}
            className="w-full p-3 border-2 border-blue-300 rounded-xl resize-none focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-purple-500 disabled:bg-gray-200 disabled:cursor-not-allowed transition-all duration-200 bg-white font-medium text-gray-900"
            rows={3}
          />
        </div>
      )}

      <div className="mt-7 flex gap-3">
        <button
          onClick={() => setShowContext(!showContext)}
          disabled={isLoading}
          className="px-6 py-3 text-sm font-black text-gray-800 border-2 border-gray-400 rounded-xl hover:bg-gray-100 hover:border-gray-600 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 flex items-center gap-2 hover:shadow-lg bg-white"
        >
          {showContext ? "✕ Hide" : "⚙️ Context"}
        </button>

        <button
          onClick={handleSubmit}
          disabled={isLoading || !prompt.trim() || !isServerConnected}
          className="ml-auto px-8 py-3 bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 text-white font-black rounded-xl hover:from-blue-700 hover:via-purple-700 hover:to-pink-700 disabled:from-gray-400 disabled:via-gray-500 disabled:to-gray-500 disabled:cursor-not-allowed transition-all duration-200 shadow-xl hover:shadow-2xl disabled:shadow-none flex items-center gap-2 button-glow text-base uppercase tracking-wider"
        >
          {isLoading ? (
            <>
              <span className="animate-spin inline-block w-5 h-5 border-3 border-white border-t-transparent rounded-full"></span>
              Processing...
            </>
          ) : (
            <>⚡ Generate</>
          )}
        </button>
      </div>
    </div>
  );
}
