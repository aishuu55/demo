<<<<<<< HEAD
import { AppShell } from "@/components/layout/AppShell";

const titles: Record<string, string> = {
  "orbit-score": "Orbit Score",
  "quote-requests": "Quote Requests",
  contracts: "Contracts",
  milestones: "Milestones",
  disputes: "Disputes",
  "credit-access": "Credit Access",
};

export default function Page() {
  const slug = "milestones";
  const title = titles[slug] || slug;
  return (
    <AppShell title={title}>
      <div className="flex items-center justify-center min-h-[60vh]">
        <div className="text-center">
          <div className="w-14 h-14 bg-blue-50 rounded-2xl flex items-center justify-center mx-auto mb-4">
            <span className="text-2xl">🚀</span>
          </div>
          <h2 className="text-lg font-semibold text-slate-800">{title}</h2>
          <p className="text-sm text-slate-500 mt-1">This section is coming soon.</p>
        </div>
      </div>
    </AppShell>
  );
}
=======
"use client";

import { AppShell } from "@/components/layout/AppShell";
import { Check, Circle } from "lucide-react";

export default function Page() {
  return (
    <AppShell title="Milestones">
      <div className="w-full max-w-[1700px] mx-auto px-2 sm:px-4 md:px-5 lg:px-6">

        <div className="bg-[#f5f3ee] border border-[#ddd7cb] rounded-[28px] p-5 md:p-7">

          {/* HEADER */}
          <div className="flex flex-col md:flex-row md:items-start justify-between gap-5">

            <div>
              <h1 className="text-[34px] md:text-[42px] font-black tracking-[-0.04em] text-[#181818] leading-none">
                Milestones
              </h1>

              <p className="text-[#8f8f8f] text-[14px] md:text-[15px] mt-3">
                Every checkpoint is cryptographically timestamped — each one builds your Orbit Score
              </p>
            </div>

            <button className="bg-[#c79017] hover:bg-[#b88312] transition-all text-white font-bold px-7 py-3 rounded-full text-[14px] shadow-sm">
              + New Contract
            </button>

          </div>

          {/* CARD 1 */}
          <div className="mt-8 bg-white border border-[#e5ddd0] rounded-[28px] p-5 md:p-7 shadow-sm">

            <div className="flex flex-col md:flex-row md:items-center justify-between gap-5">

              <div>
                <h2 className="text-[22px] md:text-[30px] font-black text-[#171717] tracking-[-0.03em]">
                  WO-2026-0041 · Bosch India · CNC Brackets
                </h2>

                <p className="text-[#8c8c8c] text-[14px] mt-2">
                  Score impact: +12 pts on completion
                </p>
              </div>

              <div className="bg-[#eaf7ef] text-[#148055] text-[13px] font-bold px-5 py-2 rounded-full">
                ● Active
              </div>

            </div>

            {/* PROGRESS */}
            <div className="mt-10 overflow-x-auto">

              <div className="min-w-[900px]">

                <div className="relative flex items-center justify-between">

                  <div className="absolute left-0 right-0 top-5 h-[2px] bg-[#dadada]" />

                  <div className="absolute left-0 top-5 h-[2px] bg-[#177b5c] w-[74%]" />

                  {[
                    {
                      title: "Draft PO",
                      active: true,
                    },
                    {
                      title: "Milestones",
                      active: true,
                    },
                    {
                      title: "Buyer signed",
                      active: true,
                    },
                    {
                      title: "Delivering",
                      active: "current",
                    },
                    {
                      title: "Score updated",
                      active: false,
                    },
                  ].map((step, index) => (
                    <div
                      key={index}
                      className="relative z-10 flex flex-col items-center"
                    >

                      {step.active === true ? (
                        <div className="w-9 h-9 rounded-full bg-[#177b5c] flex items-center justify-center border-4 border-white shadow">
                          <Check className="w-5 h-5 text-white" />
                        </div>
                      ) : step.active === "current" ? (
                        <div className="w-9 h-9 rounded-full bg-[#fff8ec] border-2 border-[#c79017] flex items-center justify-center text-[#c79017] font-bold text-sm shadow">
                          4
                        </div>
                      ) : (
                        <div className="w-9 h-9 rounded-full bg-[#f3f3f3] border border-[#d9d9d9] flex items-center justify-center text-[#a0a0a0] text-sm">
                          5
                        </div>
                      )}

                      <p className="text-[12px] font-semibold text-[#2b2b2b] mt-3 whitespace-nowrap">
                        {step.title}
                      </p>

                    </div>
                  ))}

                </div>

              </div>

            </div>

            {/* LIST */}
            <div className="mt-10 divide-y divide-[#ece7dc]">

              {[
                {
                  title:
                    "Milestone 1 — Raw material procurement confirmed",
                  date: "Apr 2",
                  done: true,
                },
                {
                  title:
                    "Milestone 2 — Batch 1 delivery (200 units) accepted by buyer",
                  date: "Apr 6",
                  done: true,
                },
                {
                  title:
                    "Milestone 3 — Batch 2 delivery (300 units) · Due Apr 15",
                  date: "Pending",
                  done: false,
                },
              ].map((item, i) => (
                <div
                  key={i}
                  className="flex items-center justify-between py-5"
                >

                  <div className="flex items-center gap-4">

                    {item.done ? (
                      <div className="w-7 h-7 rounded-full bg-[#177b5c] flex items-center justify-center">
                        <Check className="w-4 h-4 text-white" />
                      </div>
                    ) : (
                      <Circle className="w-7 h-7 text-[#bfbfbf]" />
                    )}

                    <p className="text-[15px] md:text-[16px] text-[#303030]">
                      {item.title}
                    </p>

                  </div>

                  <p
                    className={`text-[13px] font-semibold ${
                      item.done
                        ? "text-[#969696]"
                        : "text-[#c79017]"
                    }`}
                  >
                    {item.date}
                  </p>

                </div>
              ))}

            </div>

            {/* BOTTOM */}
            <div className="mt-7 flex flex-col lg:flex-row gap-4 lg:items-center justify-between">

              <div className="bg-[#edf7f3] border border-[#d4ebe2] rounded-[16px] px-5 py-4 text-[#177b5c] text-[14px] font-medium flex-1">
                ✦ Each milestone is cryptographically timestamped. Admissible as Section 43B(h) legal evidence.
              </div>

              <button className="border border-[#d5d0c5] bg-white hover:bg-[#f8f8f8] transition-all rounded-full px-6 py-3 text-[14px] font-semibold text-[#444]">
                Upload delivery proof
              </button>

            </div>

          </div>

          {/* CARD 2 */}
          <div className="mt-6 bg-white border border-[#e5ddd0] rounded-[28px] p-5 md:p-7 shadow-sm">

            <div className="flex flex-col md:flex-row md:items-center justify-between gap-5">

              <div>
                <h2 className="text-[22px] md:text-[30px] font-black text-[#171717] tracking-[-0.03em]">
                  WO-2026-0039 · Toyota Kirloskar · Stampings
                </h2>

                <p className="text-[#8c8c8c] text-[14px] mt-2">
                  Score impact: +8 pts
                </p>
              </div>

              <div className="bg-[#eef5ff] text-[#3576c9] text-[13px] font-bold px-5 py-2 rounded-full">
                ● Batch 3 of 4
              </div>

            </div>

            <div className="mt-8 divide-y divide-[#ece7dc]">

              {[
                {
                  title:
                    "Batch 1 — 500 stampings delivered & accepted",
                  date: "Mar 10",
                  done: true,
                },
                {
                  title:
                    "Batch 2 — 500 stampings delivered & accepted",
                  date: "Mar 25",
                  done: true,
                },
                {
                  title:
                    "Batch 3 — 500 stampings delivered",
                  date: "Apr 6",
                  done: true,
                },
                {
                  title:
                    "Batch 4 — 500 stampings · Final delivery",
                  date: "Apr 22",
                  done: false,
                },
              ].map((item, i) => (
                <div
                  key={i}
                  className="flex items-center justify-between py-5"
                >

                  <div className="flex items-center gap-4">

                    {item.done ? (
                      <div className="w-7 h-7 rounded-full bg-[#177b5c] flex items-center justify-center">
                        <Check className="w-4 h-4 text-white" />
                      </div>
                    ) : (
                      <Circle className="w-7 h-7 text-[#bfbfbf]" />
                    )}

                    <p className="text-[15px] md:text-[16px] text-[#303030]">
                      {item.title}
                    </p>

                  </div>

                  <p
                    className={`text-[13px] font-semibold ${
                      item.done
                        ? "text-[#969696]"
                        : "text-[#d74848]"
                    }`}
                  >
                    {item.date}
                  </p>

                </div>
              ))}

            </div>

          </div>

        </div>

      </div>
    </AppShell>
  );
}
>>>>>>> feature/aishwarya-manufacturer-pages
