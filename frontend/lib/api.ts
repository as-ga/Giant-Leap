import axios from "axios";

export interface AgentStepResponse {
  agent: "planner" | "executor" | "validator" | "refiner";
  input: string;
  output: string;
  timestamp: string;
  status: string;
}

export interface GenerateResponse {
  request_id: string;
  steps: AgentStepResponse[];
  final_output: string;
  total_duration: number;
  success: boolean;
}

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

export async function generateCode(
  prompt: string,
  context?: string
): Promise<GenerateResponse> {
  try {
    const response = await apiClient.post("/api/generate", {
      prompt,
      context: context || null,
    });
    return response.data;
  } catch (error) {
    if (axios.isAxiosError(error)) {
      throw new Error(
        error.response?.data?.detail || "Failed to generate code"
      );
    }
    throw error;
  }
}

export async function healthCheck(): Promise<{
  status: string;
  version: string;
}> {
  try {
    const response = await apiClient.get("/api/health");
    return response.data;
  } catch (error) {
    throw new Error("Failed to reach backend");
  }
}

export default apiClient;
