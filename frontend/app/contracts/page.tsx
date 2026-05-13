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
  const slug = "contracts";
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
    </AppShell>
  );
}
=======

  return (
    <AppShell title={title}>
      <div className="w-full bg-[#f5f2ec] rounded-[26px] border border-[#e4ddd2] p-8">

        {/* TOP */}
        <div className="flex items-start justify-between mb-7">

          <div>
            <h1 className="text-[28px] font-black text-[#151515] tracking-[-0.03em]">
              Contracts
            </h1>

            <p className="text-[14px] text-[#8a8a8a] mt-2">
              Your digital work agreements — every contract is timestamped to
              protect your payment legally
            </p>
          </div>

          <button className="bg-[#c99214] hover:bg-[#b88710] text-white text-[14px] font-bold px-7 py-3 rounded-full transition-all duration-300 shadow-sm">
            + New Contract
          </button>

        </div>

        {/* INFO BAR */}
        <div className="w-full bg-[#fff8ec] border border-[#efcf90] rounded-[20px] px-6 py-5 flex items-start gap-4 mb-7">

          <div className="text-[#d19b1a] text-[18px] mt-[2px]">
            📜
          </div>

          <p className="text-[14px] leading-[28px] text-[#4b4b4b]">
            <span className="font-black text-[#171717]">
              What is a contract on Orbitt?
            </span>{" "}
            A digital agreement between you and the buyer. It records what you
            will deliver, by when, at what price, and when you get paid. Under{" "}
            <span className="underline font-semibold">
              Section 43B(h)
            </span>
            , buyers must pay within 45 days — your contract is your legal
            proof.
          </p>

        </div>

        {/* TABLE */}
        <div className="bg-white border border-[#e8e0d4] rounded-[24px] overflow-hidden">

          {/* HEAD */}
          <div className="grid grid-cols-[2.3fr_1.5fr_1.3fr_1fr_1.3fr_1.3fr_1.2fr] px-7 py-5 bg-[#f8f7fb] border-b border-[#ece5d9]">

            {[
              "CONTRACT",
              "BUYER / COMPANY",
              "TOTAL VALUE",
              "STATUS",
              "NEXT DELIVERY",
              "PAYMENT LAW 43B(h)",
              "SCORE IMPACT",
            ].map((item) => (
              <p
                key={item}
                className="text-[11px] font-bold tracking-[0.22em] text-[#9a9a9a]"
              >
                {item}
              </p>
            ))}

          </div>

          {/* ROW 1 */}
          <div className="grid grid-cols-[2.3fr_1.5fr_1.3fr_1fr_1.3fr_1.3fr_1.2fr] px-7 py-7 border-b border-[#f0ebe3] items-center">

            <div>
              <h2 className="text-[19px] leading-[34px] font-black text-[#131313]">
                CNC Bracket Supply · PO B-2281
              </h2>

              <p className="text-[14px] text-[#8b8b8b] mt-1">
                Bosch India · Started Apr 7, 2026 · 3 deliveries
              </p>
            </div>

            <div className="text-[16px] font-black text-[#181818]">
              Bosch India Pvt Ltd
            </div>

            <div>
              <h2 className="text-[21px] font-black text-[#121212]">
                ₹2,40,000
              </h2>

              <p className="text-[14px] text-[#8a8a8a] mt-1">
                ₹80,000 per batch
              </p>
            </div>

            <div>
              <span className="bg-[#e9f7ef] text-[#0b9a59] text-[13px] font-bold px-4 py-2 rounded-full">
                ● Active
              </span>
            </div>

            <div>
              <p className="text-[15px] text-[#666666]">
                Batch 2 · Apr 15
              </p>

              <p className="text-[14px] text-[#cb8800] font-bold mt-1">
                ↑ Soon
              </p>
            </div>

            <div>
              <span className="bg-[#eaf7ef] text-[#159058] text-[13px] font-bold px-4 py-2 rounded-full">
                ✓ Compliant
              </span>
            </div>

            <div className="text-[#0c9557] text-[16px] font-black leading-[28px]">
              +12 pts on completion
            </div>

          </div>

          {/* ROW 2 */}
          <div className="grid grid-cols-[2.3fr_1.5fr_1.3fr_1fr_1.3fr_1.3fr_1.2fr] px-7 py-7 border-b border-[#f0ebe3] items-center">

            <div>
              <h2 className="text-[19px] leading-[34px] font-black text-[#131313]">
                Sheet Metal Stampings · TKM-0841
              </h2>

              <p className="text-[14px] text-[#8b8b8b] mt-1">
                Toyota Kirloskar · Ongoing since Feb
              </p>
            </div>

            <div className="text-[16px] font-black text-[#181818]">
              Toyota Kirloskar Motor
            </div>

            <div>
              <h2 className="text-[21px] font-black text-[#121212]">
                ₹5,60,000
              </h2>

              <p className="text-[14px] text-[#8a8a8a] mt-1">
                Monthly delivery schedule
              </p>
            </div>

            <div>
              <span className="bg-[#e9f7ef] text-[#0b9a59] text-[13px] font-bold px-4 py-2 rounded-full">
                ● Active
              </span>
            </div>

            <div>
              <p className="text-[15px] text-[#666666]">
                Batch 4 · Apr 22
              </p>
            </div>

            <div>
              <span className="bg-[#eaf7ef] text-[#159058] text-[13px] font-bold px-4 py-2 rounded-full">
                ✓ Compliant
              </span>
            </div>

            <div className="text-[#0c9557] text-[16px] font-black leading-[28px]">
              +8 pts on completion
            </div>

          </div>

          {/* ROW 3 */}
          <div className="grid grid-cols-[2.3fr_1.5fr_1.3fr_1fr_1.3fr_1.3fr_1.2fr] px-7 py-7 border-b border-[#f0ebe3] items-center">

            <div>
              <h2 className="text-[19px] leading-[34px] font-black text-[#131313]">
                Precision Pins · SA-2024
              </h2>

              <p className="text-[14px] text-[#8b8b8b] mt-1">
                Sunrise Automotive · Dispute filed Apr 1
              </p>
            </div>

            <div className="text-[16px] font-black text-[#181818]">
              Sunrise Automotive
            </div>

            <div>
              <h2 className="text-[21px] font-black text-[#121212]">
                ₹87,000
              </h2>

              <p className="text-[14px] text-[#e04c4c] mt-1">
                Payment withheld
              </p>
            </div>

            <div>
              <span className="bg-[#fff1f1] text-[#d44d4d] text-[13px] font-bold px-4 py-2 rounded-full">
                ● Disputed
              </span>
            </div>

            <div>
              <p className="text-[15px] text-[#777777]">
                Waiting for resolution
              </p>
            </div>

            <div>
              <span className="bg-[#fff4dc] text-[#d38b00] text-[13px] font-bold px-4 py-2 rounded-full">
                ⚠ Violation
              </span>
            </div>

            <div className="text-[#8a8a8a] text-[15px] leading-[28px] font-medium">
              Score frozen during dispute
            </div>

          </div>

          {/* ROW 4 */}
          <div className="grid grid-cols-[2.3fr_1.5fr_1.3fr_1fr_1.3fr_1.3fr_1.2fr] px-7 py-7 items-center">

            <div>
              <h2 className="text-[19px] leading-[34px] font-black text-[#131313]">
                Fasteners Supply · KL-0045
              </h2>

              <p className="text-[14px] text-[#8b8b8b] mt-1">
                Kalyani Stamping · Completed Mar 30
              </p>
            </div>

            <div className="text-[16px] font-black text-[#181818]">
              Kalyani Stamping Works
            </div>

            <div>
              <h2 className="text-[21px] font-black text-[#121212]">
                ₹45,000
              </h2>

              <p className="text-[14px] text-[#8a8a8a] mt-1">
                Paid in full
              </p>
            </div>

            <div>
              <span className="bg-[#f3f3f3] text-[#8f8f8f] text-[13px] font-bold px-4 py-2 rounded-full">
                ● Completed
              </span>
            </div>

            <div>
              <p className="text-[15px] text-[#777777]">—</p>
            </div>

            <div>
              <span className="bg-[#eaf7ef] text-[#159058] text-[13px] font-bold px-4 py-2 rounded-full">
                ✓ Compliant
              </span>
            </div>

            <div className="text-[#0c9557] text-[16px] font-black">
              +6 pts added ✓
            </div>

          </div>

        </div>

      </div>
    </AppShell>
  );
}
>>>>>>> feature/aishwarya-manufacturer-pages
