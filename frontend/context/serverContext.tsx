"use client";

import { createContext, useContext, useState, ReactNode } from "react";

type ServerContextType = {
  isServerConnected: boolean;
  setIsServerConnected: (value: boolean) => void;
};

const ServerContext = createContext<ServerContextType | undefined>(undefined);

export function ServerProvider({ children }: { children: ReactNode }) {
  const [isServerConnected, setIsServerConnected] = useState(false);

  return (
    <ServerContext.Provider value={{ isServerConnected, setIsServerConnected }}>
      {children}
    </ServerContext.Provider>
  );
}

export function useServer() {
  const context = useContext(ServerContext);

  if (!context) {
    throw new Error("useServer must be used within ServerProvider");
  }

  return context;
}
