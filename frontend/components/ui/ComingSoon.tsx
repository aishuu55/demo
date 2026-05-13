import React from "react";
import { Badge } from "@/components/ui/Badge";

interface ComingSoonProps {
  title: string;
}

export default function ComingSoon({ title }: ComingSoonProps) {
  return (
    <div className="flex min-h-[calc(100vh-4rem)] items-center justify-center px-4 py-10 sm:px-6 lg:px-8">
      <div className="w-full max-w-3xl rounded-[2rem] border border-slate-200 bg-white p-10 shadow-sm sm:p-12">
        <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-3xl bg-slate-100 text-3xl">
          🚀
        </div>
        <div className="mt-6 flex items-center justify-center gap-2">
          <Badge variant="info" size="md">Coming Soon</Badge>
        </div>
        <h1 className="mt-6 text-center text-3xl font-semibold tracking-tight text-slate-900 sm:text-4xl">
          {title}
        </h1>
        <p className="mt-4 text-center text-base leading-7 text-slate-600 sm:text-lg">
          This section is currently under development.
        </p>
      </div>
    </div>
  );
}
