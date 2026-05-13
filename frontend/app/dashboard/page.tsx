<<<<<<< HEAD
export default function DashboardPage() {
  return (
    <div className="flex items-center justify-center min-h-[60vh]">
      <div className="text-center">
        <div className="w-14 h-14 bg-blue-50 rounded-2xl flex items-center justify-center mx-auto mb-4">
          <span className="text-2xl">🚀</span>
        </div>
        <h2 className="text-lg font-semibold text-slate-800">Dashboard</h2>
        <p className="text-sm text-slate-500 mt-1">This section is coming soon.</p>
      </div>
    </div>
  );
}
=======
"use client";

import { useEffect, useState } from "react";

export default function DashboardPage() {

  const [orbitScore, setOrbitScore] = useState(0);
  const [contracts, setContracts] = useState(0);
  const [receivables, setReceivables] = useState(0);
  const [rfqs, setRfqs] = useState(0);
  const [transactions, setTransactions] = useState(0);
  const [rateBenefit, setRateBenefit] = useState(0);

  useEffect(() => {

    let orbit = 0;
    let contract = 0;
    let receive = 0;
    let rfq = 0;
    let transaction = 0;
    let rate = 0;

    const interval = setInterval(() => {

      if (orbit < 742) {
        orbit += 8;
        setOrbitScore(Math.min(orbit, 742));
      }

      if (contract < 12) {
        contract += 1;
        setContracts(Math.min(contract, 12));
      }

      if (receive < 4.2) {
        receive += 0.1;
        setReceivables(Number(Math.min(receive, 4.2).toFixed(1)));
      }

      if (rfq < 3) {
        rfq += 1;
        setRfqs(Math.min(rfq, 3));
      }

      if (transaction < 47) {
        transaction += 1;
        setTransactions(Math.min(transaction, 47));
      }

      if (rate < 2.8) {
        rate += 0.1;
        setRateBenefit(Number(Math.min(rate, 2.8).toFixed(1)));
      }

    }, 25);

    return () => clearInterval(interval);

  }, []);

  return (

    <div className="space-y-4 w-full max-w-[1600px] mx-auto bg-[#f4f1eb] min-h-screen p-4">

      {/* TOP STATS */}
      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">

        <div className="bg-white rounded-[24px] border border-[#e7dfd1] border-t-[2px] border-t-[#d4af37] p-5 shadow-sm">
          <p className="text-[10px] font-semibold tracking-[0.22em] uppercase text-[#8b857b]">
            Orbit Score
          </p>

          <h2 className="text-[38px] font-black text-[#d4af37] leading-none mt-3">
            {orbitScore}
          </h2>

          <p className="text-[12px] text-emerald-500 font-semibold mt-2">
            ↑ +18 this month
          </p>
        </div>

        <div className="bg-white rounded-[24px] border border-[#e7dfd1] border-t-[2px] border-t-emerald-500 p-5 shadow-sm">
          <p className="text-[10px] font-semibold tracking-[0.22em] uppercase text-[#8b857b]">
            Active Contracts
          </p>

          <h2 className="text-[38px] font-black text-[#111111] leading-none mt-3">
            {contracts}
          </h2>

          <p className="text-[12px] text-emerald-500 font-semibold mt-2">
            ↑ 3 new this week
          </p>
        </div>

        <div className="bg-white rounded-[24px] border border-[#e7dfd1] border-t-[2px] border-t-red-500 p-5 shadow-sm">
          <p className="text-[10px] font-semibold tracking-[0.22em] uppercase text-[#8b857b]">
            Overdue Receivables
          </p>

          <h2 className="text-[38px] font-black text-[#111111] leading-none mt-3">
            ₹{receivables}L
          </h2>

          <p className="text-[12px] text-red-500 font-semibold mt-2">
            ↑ 2 invoices overdue
          </p>
        </div>

        <div className="bg-white rounded-[24px] border border-[#e7dfd1] border-t-[2px] border-t-blue-500 p-5 shadow-sm">
          <p className="text-[10px] font-semibold tracking-[0.22em] uppercase text-[#8b857b]">
            Open RFQs
          </p>

          <h2 className="text-[38px] font-black text-blue-500 leading-none mt-3">
            {rfqs}
          </h2>

          <p className="text-[12px] text-[#7a7a7a] font-semibold mt-2">
            ↑ Awaiting response
          </p>
        </div>

      </div>

      {/* CENTER GRID */}
      <div className="grid grid-cols-1 xl:grid-cols-[1.7fr_1fr] gap-4">

        {/* ORBIT SCORE CARD */}
        <div className="relative overflow-hidden rounded-[28px] border border-[#2b2419] bg-gradient-to-br from-[#111111] via-[#1a1814] to-[#342710] min-h-[300px] p-8">

          <div className="absolute right-0 top-0 w-[280px] h-[280px] bg-[#d4af37]/20 blur-[110px] rounded-full"></div>

          <div className="relative z-10 flex justify-between h-full">

            <div className="flex gap-8">

              {/* PROGRESS */}
              <div className="relative w-[130px] h-[130px] flex items-center justify-center mt-10">

                <svg
                  className="absolute inset-0 -rotate-90"
                  width="130"
                  height="130"
                >

                  <circle
                    cx="65"
                    cy="65"
                    r="52"
                    stroke="#2b2b2b"
                    strokeWidth="9"
                    fill="none"
                  />

                  <circle
                    cx="65"
                    cy="65"
                    r="52"
                    stroke="#d4af37"
                    strokeWidth="9"
                    fill="none"
                    strokeLinecap="round"
                    strokeDasharray="326"
                    strokeDashoffset={326 - (orbitScore / 1000) * 326}
                    style={{
                      transition: "stroke-dashoffset 0.3s ease"
                    }}
                  />

                </svg>

                <div className="text-center">

                  <h1 className="text-[30px] font-black text-white leading-none">
                    {orbitScore}
                  </h1>

                  <p className="text-[#9d9d9d] text-[11px] mt-1">
                    /1000
                  </p>

                </div>

              </div>

              {/* TEXT */}
              <div className="pt-10">

                <p className="text-[#d4af37] uppercase tracking-[0.22em] font-bold text-[11px]">
                  Strong · Top 28% of Peenya Cluster
                </p>

                <h1 className="text-[52px] font-black text-white leading-none mt-4">
                  Your Orbitt Score
                </h1>

                <p className="text-[#c9c9c9] leading-8 mt-5 max-w-[500px] text-[17px]">
                  47 verified transactions, delivery quality,
                  dispute resolution. 3 NBFC partners unlocked.
                  Reach 800+ for supply chain finance.
                </p>

                <div className="flex gap-3 mt-7 flex-wrap">

                  <div className="px-4 py-2 rounded-full border border-[#343434] bg-[#171717] text-white text-[12px]">
                    94% on-time delivery
                  </div>

                  <div className="px-4 py-2 rounded-full border border-[#343434] bg-[#171717] text-white text-[12px]">
                    0 open disputes
                  </div>

                  <div className="px-4 py-2 rounded-full border border-[#343434] bg-[#171717] text-white text-[12px]">
                    43B(h) compliant
                  </div>

                </div>

              </div>

            </div>

            {/* RIGHT SIDE */}
            <div className="space-y-5 pt-4">

              <div className="bg-[#1b1b1b]/90 border border-[#343434] rounded-[22px] p-7 min-w-[160px]">

                <h2 className="text-[48px] font-black text-white leading-none">
                  {transactions}
                </h2>

                <p className="text-[#8b8b8b] uppercase tracking-[0.18em] mt-2 text-[10px]">
                  Transactions
                </p>

              </div>

              <div className="bg-[#1b1b1b]/90 border border-[#343434] rounded-[22px] p-7 min-w-[160px]">

                <h2 className="text-[48px] font-black text-[#f4cf5d] leading-none">
                  {rateBenefit}%
                </h2>

                <p className="text-[#8b8b8b] uppercase tracking-[0.18em] mt-2 text-[10px]">
                  Rate Benefit
                </p>

              </div>

            </div>

          </div>

          <div className="absolute bottom-4 right-8 text-[78px] font-black tracking-[0.20em] text-white/[0.03] uppercase">
            ORBITT SCORE
          </div>

        </div>

        {/* RECENT ACTIVITY */}
        <div className="bg-white rounded-[28px] border border-[#e7dfd1] p-7 shadow-sm">

          <div className="flex items-center justify-between">

            <div>
              <h2 className="text-[22px] font-black text-[#111111]">
                Recent Activity
              </h2>

              <p className="text-[#8b8b8b] mt-1 text-[12px]">
                Last 7 days
              </p>
            </div>

            <button className="text-[#d4af37] font-bold text-[12px]">
              View all
            </button>

          </div>

          <div className="space-y-8 mt-10">

            <div className="flex gap-4">

              <div className="w-3 h-3 rounded-full bg-[#d4af37] mt-2"></div>

              <div>
                <h3 className="text-[18px] font-bold text-[#111111]">
                  Bosch India PO B-2281 signed
                </h3>

                <p className="text-[#7a7a7a] mt-1 text-[13px]">
                  CNC bracket × 500 · ₹2,40,000 · Today
                </p>
              </div>

            </div>

            <div className="flex gap-4">

              <div className="w-3 h-3 rounded-full bg-emerald-400 mt-2"></div>

              <div>
                <h3 className="text-[18px] font-bold text-[#111111]">
                  Milestone confirmed — TKM-0841 Batch 3
                </h3>

                <p className="text-[#7a7a7a] mt-1 text-[13px]">
                  Toyota Kirloskar · Yesterday
                </p>
              </div>

            </div>

            <div className="flex gap-4">

              <div className="w-3 h-3 rounded-full bg-red-400 mt-2"></div>

              <div>
                <h3 className="text-[18px] font-bold text-[#111111]">
                  Payment overdue — Sunrise Automotive
                </h3>

                <p className="text-[#7a7a7a] mt-1 text-[13px]">
                  ₹87,000 · 8 days late
                </p>
              </div>

            </div>

            <div className="flex gap-4">

              <div className="w-3 h-3 rounded-full bg-[#d4af37] mt-2"></div>

              <div>
                <h3 className="text-[18px] font-bold text-[#111111]">
                  Orbit Score updated +18 pts
                </h3>

                <p className="text-[#7a7a7a] mt-1 text-[13px]">
                  5 transactions resolved this month
                </p>
              </div>

            </div>

          </div>

        </div>

      </div>

      {/* BOTTOM GRID */}
      <div className="grid grid-cols-1 xl:grid-cols-2 gap-4">

        {/* DISPUTES */}
        <div className="bg-white border border-[#e7dfd1] rounded-[28px] p-7 shadow-sm">

          <div className="flex items-center justify-between">

            <div>
              <h2 className="text-[22px] font-black text-[#111111]">
                Open Disputes
              </h2>

              <p className="text-[#8b8b8b] mt-1 text-[12px]">
                2 require action
              </p>
            </div>

            <button className="text-[#d4af37] font-bold text-[12px]">
              Manage
            </button>

          </div>

          <div className="space-y-5 mt-8">

            <div className="bg-[#fff5f5] border border-[#f0b8b8] rounded-[22px] p-6">

              <h3 className="text-red-500 text-[18px] font-bold">
                Sunrise Automotive — Quality Rejection
              </h3>

              <p className="text-red-400 mt-2 text-[13px]">
                ₹87,000 · Claim: 12% defect rate · Response due Apr 22
              </p>

              <div className="flex gap-3 mt-5">

                <button className="px-4 py-2 rounded-full bg-white border border-[#d7d7d7] text-[12px] font-semibold">
                  Respond
                </button>

                <button className="px-4 py-2 rounded-full bg-[#fff0c8] text-[#9a6d00] text-[12px] font-semibold">
                  Under Review
                </button>

              </div>

            </div>

            <div className="bg-[#fff5f5] border border-[#f0b8b8] rounded-[22px] p-6">

              <h3 className="text-red-500 text-[18px] font-bold">
                Mahindra Tier-2 — Payment Delayed
              </h3>

              <p className="text-red-400 mt-2 text-[13px]">
                ₹1,23,000 · 43 days past due · Section 43B(h) violation
              </p>

              <button className="mt-5 px-4 py-2 rounded-full bg-white border border-[#d7d7d7] text-[12px] font-semibold">
                View case
              </button>

            </div>

          </div>

        </div>

        {/* RFQ */}
        <div className="bg-white border border-[#e7dfd1] rounded-[28px] p-7 shadow-sm">

          <div className="flex items-center justify-between">

            <div>
              <h2 className="text-[22px] font-black text-[#111111]">
                RFQ Inbox
              </h2>

              <p className="text-[#8b8b8b] mt-1 text-[12px]">
                3 new requests match your capabilities
              </p>
            </div>

            <button className="text-[#d4af37] font-bold text-[12px]">
              View all
            </button>

          </div>

          <div className="space-y-5 mt-8">

            <div className="bg-gradient-to-br from-[#ffffff] via-[#f8f5ef] to-[#efe6d6] border border-[#e2d4b7] rounded-[22px] p-6 flex items-center justify-between">

              <div>

                <h3 className="text-[18px] font-bold text-[#111111]">
                  CNC Shafts — 5-Axis
                </h3>

                <p className="text-[#7a7a7a] mt-2 text-[13px]">
                  Mahindra R&D · 200 units · ±0.02mm · 3 weeks
                </p>

                <div className="flex gap-3 mt-4">

                  <span className="px-3 py-1 rounded-full bg-blue-100 text-blue-600 text-[11px] font-bold">
                    New RFQ
                  </span>

                  <span className="px-3 py-1 rounded-full bg-[#f4ead0] text-[#8d6a00] text-[11px] font-bold">
                    91% match
                  </span>

                </div>

              </div>

              <div className="text-right">

                <h2 className="text-[34px] font-black text-[#111111]">
                  ₹1.8L
                </h2>

                <p className="text-[#8b8b8b] text-[11px] mt-1">
                  est. budget
                </p>

              </div>

            </div>

            <div className="bg-gradient-to-br from-[#ffffff] via-[#f8f5ef] to-[#efe6d6] border border-[#e2d4b7] rounded-[22px] p-6 flex items-center justify-between">

              <div>

                <h3 className="text-[18px] font-bold text-[#111111]">
                  VMC Aluminium Castings
                </h3>

                <p className="text-[#7a7a7a] mt-2 text-[13px]">
                  Bosch India · 500 pcs · AS9100 required
                </p>

                <div className="flex gap-3 mt-4">

                  <span className="px-3 py-1 rounded-full bg-[#f4ead0] text-[#8d6a00] text-[11px] font-bold">
                    87% match
                  </span>

                </div>

              </div>

              <div className="text-right">

                <h2 className="text-[34px] font-black text-[#111111]">
                  ₹3.2L
                </h2>

                <p className="text-[#8b8b8b] text-[11px] mt-1">
                  est. budget
                </p>

              </div>

            </div>

          </div>

        </div>

      </div>

    </div>
  );
}
>>>>>>> feature/aishwarya-manufacturer-pages
