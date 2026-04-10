"use client";

import { AgentStepResponse } from "@/lib/api";

interface AgentStepsProps {
  steps: AgentStepResponse[];
  isLoading: boolean;
}

const agentIcons: Record<string, string> = {
  planner: "🧠",
  executor: "💻",
  validator: "✅",
  refiner: "🔧",
};

const agentColors: Record<
  string,
  { bg: string; border: string; badge: string }
> = {
  planner: {
    bg: "from-blue-100 to-blue-200",
    border: "border-blue-400",
    badge: "bg-blue-600 text-white",
  },
  executor: {
    bg: "from-green-100 to-green-200",
    border: "border-green-400",
    badge: "bg-green-600 text-white",
  },
  validator: {
    bg: "from-yellow-100 to-yellow-200",
    border: "border-yellow-400",
    badge: "bg-yellow-600 text-white",
  },
  refiner: {
    bg: "from-purple-100 to-purple-200",
    border: "border-purple-400",
    badge: "bg-purple-600 text-white",
  },
};

export default function AgentSteps({ steps, isLoading }: AgentStepsProps) {
  return (
    <div className="rounded-3xl p-8 animate-fade-in border-2 border-white/50 bg-white/95 backdrop-blur-xl shadow-2xl">
      <div className="mb-6">
        <h3 className="text-4xl font-black mb-1">
          🔗
          <span className="gradient-text">Agent Pipeline</span>
        </h3>
        <p className="text-sm text-gray-700 font-semibold">
          Watch agents work through each step
        </p>
      </div>

      {steps.length === 0 && !isLoading && (
        <div className="text-center py-14 text-gray-600">
          <div className="text-6xl mb-4">⏳</div>
          <p className="font-black text-lg">
            Steps will appear as agents process
          </p>
        </div>
      )}

      <div className="space-y-4">
        {steps.map((step, index) => {
          const colors = agentColors[step.agent] || agentColors.planner;
          const icon = agentIcons[step.agent] || "🤖";

          return (
            <div
              key={index}
              className={`bg-gradient-to-r ${colors.bg} border-2 ${colors.border} rounded-2xl p-6 transition-all duration-300 hover:shadow-lg animate-slide-in-right`}
              style={{ animationDelay: `${index * 100}ms` }}
            >
              {/* Step Header */}
              <div className="flex items-center gap-4 mb-4">
                <div className="flex items-center justify-center w-10 h-10 rounded-full bg-white border-3 border-gray-400 font-black text-lg shadow-md">
                  {index + 1}
                </div>

                <span
                  className={`${colors.badge} px-4 py-2 rounded-full text-sm font-black flex items-center gap-2 shadow-lg`}
                >
                  {icon}
                  {step.agent.charAt(0).toUpperCase() + step.agent.slice(1)}
                </span>

                {step.timestamp && (
                  <span className="ml-auto text-xs text-gray-700 font-black">
                    {new Date(step.timestamp).toLocaleTimeString()}
                  </span>
                )}
              </div>

              {/* Step Details */}
              <div className="grid grid-cols-2 gap-4">
                {/* Input */}
                <div>
                  <label className="text-xs font-black text-gray-800 uppercase tracking-widest block mb-2">
                    📥 Input
                  </label>
                  <div className="p-4 bg-white/90 rounded-xl border-2 border-gray-300 max-h-32 overflow-y-auto text-xs text-gray-900 leading-relaxed font-medium">
                    {step.input.length > 200
                      ? `${step.input.substring(0, 200)}...`
                      : step.input}
                  </div>
                </div>

                {/* Output */}
                <div>
                  <label className="text-xs font-black text-gray-800 uppercase tracking-widest block mb-2">
                    📤 Output
                  </label>
                  <div className="p-4 bg-white/90 rounded-xl border-2 border-gray-300 max-h-32 overflow-y-auto text-xs text-gray-900 leading-relaxed font-mono">
                    {step.output.length > 200
                      ? `${step.output.substring(0, 200)}...`
                      : step.output}
                  </div>
                </div>
              </div>
            </div>
          );
        })}

        {isLoading && (
          <div className="border-2 border-blue-400 rounded-2xl p-6 bg-gradient-to-r from-blue-100 to-purple-100 animate-pulse shadow-lg">
            <div className="flex items-center gap-4">
              <div className="relative w-12 h-12">
                <div className="absolute inset-0 rounded-full bg-gradient-to-r from-blue-500 to-purple-500 opacity-75 blur animate-pulse"></div>
                <div className="relative w-12 h-12 rounded-full border-4 border-white border-t-blue-500 border-r-purple-500 animate-spin"></div>
              </div>
              <div>
                <p className="font-black text-gray-900">Processing...</p>
                <p className="text-sm text-gray-700 font-semibold">
                  Agents are working on your request
                </p>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
