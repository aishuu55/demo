<<<<<<< HEAD
import { AppShell } from "@/components/layout/AppShell";
=======
"use client";

import { AppShell } from "@/components/layout/AppShell";
import { useEffect, useState } from "react";
>>>>>>> feature/aishwarya-manufacturer-pages

const titles: Record<string, string> = {
  "orbit-score": "Orbit Score",
  "quote-requests": "Quote Requests",
  contracts: "Contracts",
  milestones: "Milestones",
  disputes: "Disputes",
  "credit-access": "Credit Access",
};

export default function Page() {
  const slug = "orbit-score";
  const title = titles[slug] || slug;
<<<<<<< HEAD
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
      
=======

  const [score, setScore] = useState(0);

  const [delivery, setDelivery] = useState(0);
  const [quality, setQuality] = useState(0);
  const [compliance, setCompliance] = useState(0);
  const [dispute, setDispute] = useState(0);
  const [rfq, setRfq] = useState(0);

  useEffect(() => {
    let orbit = 0;

    const interval = setInterval(() => {
      orbit += 8;

      if (orbit >= 742) {
        orbit = 742;
        clearInterval(interval);
      }

      setScore(orbit);

      setDelivery(Math.min(Math.floor((orbit / 742) * 94), 94));
      setQuality(Math.min(Math.floor((orbit / 742) * 88), 88));
      setCompliance(Math.min(Math.floor((orbit / 742) * 96), 96));
      setDispute(Math.min(Math.floor((orbit / 742) * 72), 72));
      setRfq(Math.min(Math.floor((orbit / 742) * 68), 68));
    }, 14);

    return () => clearInterval(interval);
  }, []);

  const progress = (score / 1000) * 360;

  return (
    <AppShell title={title}>
      <div className="space-y-5 w-full max-w-[1700px] mx-auto px-2 sm:px-4 md:px-5 lg:px-6 transition-all duration-300">

        {/* HERO */}
        <div className="relative overflow-hidden rounded-[28px] border border-[#2d2618] bg-gradient-to-r from-[#151515] via-[#1a1a1a] to-[#20180d] px-5 md:px-8 py-8 shadow-xl">

          <div className="absolute inset-0 bg-[radial-gradient(circle_at_75%_50%,rgba(201,146,20,0.22),transparent_40%)]" />

          <div className="relative flex flex-col xl:flex-row xl:items-center justify-between gap-8">

            <div className="flex flex-col md:flex-row items-start md:items-center gap-7">

              {/* ORBIT CIRCLE */}
              <div className="relative flex items-center justify-center">

                <div
                  className="w-[118px] h-[118px] rounded-full transition-all duration-300"
                  style={{
                    background: `conic-gradient(#d4a12a ${progress}deg,#2d2d2d ${progress}deg)`,
                  }}
                >
                  <div className="absolute top-[10px] left-[10px] w-[98px] h-[98px] rounded-full bg-[#171717] border border-[#2f2f2f] flex flex-col items-center justify-center">
                    <h2 className="text-[42px] md:text-[48px] font-black text-white leading-none">
                      {score}
                    </h2>

                    <p className="text-[12px] text-[#8d8d8d] mt-1">
                      / 1000
                    </p>
                  </div>
                </div>

              </div>

              {/* TEXT */}
              <div>

                <p className="text-[#d0a028] text-[10px] md:text-[11px] font-bold tracking-[0.22em] uppercase">
                  Strong — Top 28% · 18-Month History
                </p>

                <h1 className="text-[32px] md:text-[42px] font-black text-white mt-2 tracking-[-0.03em] leading-tight">
                  Your Orbitt Score
                </h1>

                <p className="text-[#b9b9b9] text-[14px] md:text-[16px] leading-[28px] md:leading-[32px] mt-3 max-w-[720px]">
                  47 verified transactions. 3 NBFC lending partners unlocked.
                  Reach 800+ for OEM-anchored supply chain finance.
                </p>

                <div className="flex flex-wrap gap-3 mt-5">

                  {[
                    "47 transactions",
                    "94% on-time",
                    "3 NBFCs unlocked",
                    "IISc validated",
                  ].map((item) => (
                    <div
                      key={item}
                      className="bg-[#2b2b2b]/70 border border-[#3c3c3c] text-[#f2f2f2] text-[12px] md:text-[13px] px-4 py-2 rounded-full"
                    >
                      {item}
                    </div>
                  ))}

                </div>

              </div>

            </div>

            {/* RIGHT BOXES */}
            <div className="flex flex-row xl:flex-col gap-4 w-full xl:w-auto">

              <div className="flex-1 xl:w-[140px] rounded-[18px] border border-[#3d3528] bg-[#27231d]/70 p-5 text-center backdrop-blur-sm">

                <h2 className="text-[32px] md:text-[38px] font-black text-white leading-none">
                  94%
                </h2>

                <p className="text-[#8f8f8f] text-[10px] md:text-[11px] tracking-[0.18em] uppercase mt-2">
                  On-Time Delivery
                </p>

              </div>

              <div className="flex-1 xl:w-[140px] rounded-[18px] border border-[#3d3528] bg-[#27231d]/70 p-5 text-center backdrop-blur-sm">

                <h2 className="text-[32px] md:text-[38px] font-black text-white leading-none">
                  0
                </h2>

                <p className="text-[#8f8f8f] text-[10px] md:text-[11px] tracking-[0.18em] uppercase mt-2">
                  Open Disputes
                </p>

              </div>

            </div>

          </div>

          <h1 className="absolute bottom-2 right-7 text-[34px] md:text-[52px] xl:text-[74px] font-black tracking-[0.18em] text-[#ffffff08]">
            ORBITT SCORE
          </h1>

        </div>

        {/* BOTTOM */}
        <div className="grid grid-cols-1 xl:grid-cols-2 gap-5">

          {/* SCORE BREAKDOWN */}
          <div className="bg-white border border-[#e6ddd0] rounded-[28px] p-5 md:p-7">

            <div className="flex items-center justify-between mb-7">

              <h2 className="text-[28px] md:text-[36px] font-black tracking-[-0.03em] text-[#181818]">
                Score Breakdown
              </h2>

            </div>

            <div className="space-y-7">

              {[
                {
                  label: "Delivery Timeliness",
                  value: delivery,
                  color: "from-[#17935e] to-[#1fc17b]",
                  text: "text-[#14925c]",
                },
                {
                  label: "Quality Acceptance Rate",
                  value: quality,
                  color: "from-[#16915c] to-[#1ec178]",
                  text: "text-[#14925c]",
                },
                {
                  label: "Contract Compliance",
                  value: compliance,
                  color: "from-[#168f5a] to-[#1cc678]",
                  text: "text-[#14925c]",
                },
                {
                  label: "Dispute Resolution Speed",
                  value: dispute,
                  color: "from-[#bb7b0d] to-[#dca128]",
                  text: "text-[#bb7b0d]",
                },
                {
                  label: "RFQ Response Time",
                  value: rfq,
                  color: "from-[#bb7b0d] to-[#dca128]",
                  text: "text-[#bb7b0d]",
                },
              ].map((item) => (
                <div key={item.label}>
                  <div className="flex justify-between mb-2">
                    <p className="text-[14px] md:text-[15px] text-[#4b4b4b]">
                      {item.label}
                    </p>

                    <p className={`text-[14px] md:text-[15px] font-bold ${item.text}`}>
                      {item.value}
                    </p>
                  </div>

                  <div className="h-[8px] rounded-full bg-[#ececec] overflow-hidden">
                    <div
                      className={`h-full rounded-full bg-gradient-to-r ${item.color} transition-all duration-700`}
                      style={{ width: `${item.value}%` }}
                    />
                  </div>
                </div>
              ))}

            </div>

          </div>

          {/* SCORE TIERS */}
          <div className="bg-white border border-[#e6ddd0] rounded-[28px] p-5 md:p-7">

            <div className="flex flex-col md:flex-row md:items-center justify-between mb-6 gap-2">

              <h2 className="text-[28px] md:text-[36px] font-black tracking-[-0.03em] text-[#181818]">
                Score Tiers
              </h2>

              <p className="text-[12px] md:text-[13px] text-[#969696]">
                Tap a tier to learn what it unlocks
              </p>

            </div>

            <div className="space-y-4">

              <div className="border border-[#e5e5e5] rounded-[18px] p-5">
                <p className="font-bold text-[#3d3d3d] text-[15px]">
                  300–499 · Entry Level
                </p>

                <p className="text-[13px] md:text-[14px] text-[#9a9a9a] mt-1">
                  Just getting started on Orbitt
                </p>
              </div>

              <div className="border border-[#efcf90] bg-[#fff7e7] rounded-[18px] p-5">
                <p className="font-bold text-[#bb7b0d] text-[15px]">
                  500–699 · Established
                </p>

                <p className="text-[13px] md:text-[14px] text-[#c28a16] mt-1">
                  You have a track record buyers trust
                </p>
              </div>

              <div className="border-2 border-[#d4a12a] bg-[#fffaf0] rounded-[18px] p-5 relative">

                <div className="absolute right-4 top-4 bg-[#d4a12a] text-white text-[9px] md:text-[10px] font-bold px-3 py-1 rounded-full">
                  ← YOU ARE HERE
                </div>

                <p className="font-black text-[#161616] text-[15px]">
                  700–799 · Strong
                </p>

                <p className="text-[13px] md:text-[14px] text-[#bb7b0d] mt-1">
                  Top 28% of manufacturers in your cluster
                </p>

              </div>

              <div className="border border-[#d8efe3] bg-[#f4fffa] rounded-[18px] p-5">
                <p className="font-bold text-[#59a886] text-[15px]">
                  800–1000 · Elite
                </p>

                <p className="text-[13px] md:text-[14px] text-[#8db7a5] mt-1">
                  Top tier — 58 points away
                </p>
              </div>

            </div>

          </div>

        </div>

      </div>
>>>>>>> feature/aishwarya-manufacturer-pages
    </AppShell>
  );
}