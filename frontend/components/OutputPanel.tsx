"use client";

import { useState } from "react";

interface OutputPanelProps {
  output: string;
  isLoading: boolean;
  error?: string;
}

export default function OutputPanel({
  output,
  isLoading,
  error,
}: OutputPanelProps) {
  const [copied, setCopied] = useState(false);

  const handleCopy = () => {
    navigator.clipboard.writeText(output);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="rounded-3xl p-8 transition-all duration-500 hover:shadow-2xl animate-fade-in border-2 border-white/50 bg-white/95 backdrop-blur-xl shadow-2xl">
      <div className="flex items-center justify-between mb-6">
        <div>
          <h3 className="text-4xl font-black mb-1">
            📋
            <span className="gradient-text">Output</span>
          </h3>
          <p className="text-sm text-gray-700 font-semibold">
            Your generated code
          </p>
        </div>
        {output && (
          <button
            onClick={handleCopy}
            className="px-6 py-3 text-sm font-black bg-gradient-to-r from-green-500 via-emerald-500 to-teal-500 text-white rounded-xl hover:from-green-600 hover:via-emerald-600 hover:to-teal-600 transition-all duration-200 shadow-xl hover:shadow-2xl button-glow uppercase tracking-wider"
          >
            {copied ? "✓ Copied!" : "📋 Copy"}
          </button>
        )}
      </div>

      {error ? (
        <div className="p-8 bg-gradient-to-br from-red-100 to-rose-100 border-2 border-red-400 rounded-2xl animate-fade-in shadow-lg">
          <p className="text-red-900 font-black text-lg mb-2">⚠️ Error</p>
          <p className="text-red-800 text-sm leading-relaxed font-semibold">
            {error}
          </p>
        </div>
      ) : isLoading ? (
        <div className="p-16 text-center">
          <div className="inline-flex flex-col items-center gap-5">
            <div className="relative w-16 h-16">
              <div className="absolute inset-0 rounded-full bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500 opacity-75 blur-lg animate-pulse"></div>
              <div className="relative w-16 h-16 rounded-full border-4 border-white border-t-blue-500 border-r-purple-500 border-b-pink-500 animate-spin"></div>
            </div>
            <span className="text-gray-900 font-black text-lg">
              Generating Code...
            </span>
            <p className="text-sm text-gray-700 font-semibold">
              Agents are working their magic ✨
            </p>
          </div>
        </div>
      ) : output ? (
        <div className="overflow-hidden rounded-2xl border-2 border-gray-400 bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 shadow-2xl">
          <div className="max-h-96 overflow-y-auto">
            <pre className="p-6 text-sm text-gray-100 whitespace-pre-wrap break-words font-mono leading-relaxed">
              {output}
            </pre>
          </div>
        </div>
      ) : (
        <div className="p-16 text-center">
          <div className="text-6xl mb-4">📝</div>
          <p className="text-gray-800 font-black text-lg">
            Your generated code will appear here
          </p>
          <p className="text-gray-600 text-sm mt-2 font-semibold">
            Submit a task to get started!
          </p>
        </div>
      )}
    </div>
  );
}
