"use client";

import React, { useEffect, useMemo, useState } from "react";
import { ArrowRight, ShieldCheck, Package, ShoppingCart, Wrench } from "lucide-react";
import { Card } from "@/components/ui/Card";

export type ContractType =
  | "work-order"
  | "purchase-order"
  | "service-agreement";

interface NewContractModalProps {
  open: boolean;
  onClose: () => void;
  onSubmit?: (payload: {
    contractType: ContractType;
    buyerCompany: string;
    totalValue: string;
    deliveries: string;
    paymentWindow: string;
    scope: string;
  }) => void;
}

const contractOptions: Array<{
  key: ContractType;
  title: string;
  subtitle: string;
  icon: React.ComponentType<{ size?: number; className?: string }>;
}> = [
  {
    key: "work-order",
    title: "Work Order — Supply of Goods",
    subtitle:
      "Most common. You manufacture and deliver physical parts in one or more batches. Price, quantity, delivery date, and payment terms are all locked in.",
    icon: Package,
  },
  {
    key: "purchase-order",
    title: "Purchase Order (PO) Acceptance",
    subtitle:
      "The buyer has already sent you a PO. This converts it into a timestamped Orbitt contract for legal protection and score tracking.",
    icon: ShoppingCart,
  },
  {
    key: "service-agreement",
    title: "Service / Job Work Agreement",
    subtitle:
      "You are doing work on material that belongs to the buyer. The material is returned after the job.",
    icon: Wrench,
  },
];

export function NewContractModal({ open, onClose, onSubmit }: NewContractModalProps) {
  const [contractType, setContractType] = useState<ContractType>("work-order");
  const [buyerCompany, setBuyerCompany] = useState("");
  const [totalValue, setTotalValue] = useState("");
  const [deliveries, setDeliveries] = useState("");
  const [paymentWindow, setPaymentWindow] = useState("");
  const [scope, setScope] = useState("");

  useEffect(() => {
    if (!open) return;

    function handleEscape(event: KeyboardEvent) {
      if (event.key === "Escape") {
        onClose();
      }
    }

    document.addEventListener("keydown", handleEscape);
    return () => document.removeEventListener("keydown", handleEscape);
  }, [open, onClose]);

  useEffect(() => {
    if (open) {
      setContractType("work-order");
      setBuyerCompany("");
      setTotalValue("");
      setDeliveries("");
      setPaymentWindow("");
      setScope("");
    }
  }, [open]);

  const selectedOption = useMemo(
    () => contractOptions.find((option) => option.key === contractType),
    [contractType]
  );

  const handleSubmit = () => {
    const payload = {
      contractType,
      buyerCompany,
      totalValue,
      deliveries,
      paymentWindow,
      scope,
    };

    console.log("Create New Contract", payload);
    onSubmit?.(payload);
    onClose();
  };

  if (!open) {
    return null;
  }

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center px-4 py-6 sm:px-6">
      <div
        className="absolute inset-0 bg-slate-950/40 backdrop-blur-sm"
        onClick={onClose}
      />

      <div
        role="dialog"
        aria-modal="true"
        aria-label="Create a New Contract"
        className="relative w-full max-w-4xl overflow-hidden rounded-[28px] border border-slate-200 bg-white shadow-2xl"
      >
        <div className="flex flex-col gap-6 p-6 sm:p-8">
          <div className="space-y-2">
            <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-500">
              Create a New Contract
            </p>
            <h2 className="text-2xl font-semibold text-slate-900">
              Create a New Contract
            </h2>
            <p className="text-sm leading-6 text-slate-600 max-w-2xl">
              A digital contract records your deal and protects your payment under Indian law (Section 43B(h)).
            </p>
          </div>

          <div className="space-y-4">
            <div className="border-b border-slate-200 pb-3">
              <p className="text-xs font-semibold uppercase tracking-[0.22em] text-slate-500">
                Step 1 — Choose a contract type
              </p>
            </div>

            <div className="grid gap-4 md:grid-cols-3">
              {contractOptions.map((option) => {
                const Icon = option.icon;
                const active = contractType === option.key;

                return (
                  <button
                    key={option.key}
                    type="button"
                    onClick={() => setContractType(option.key)}
                    className={`rounded-3xl border p-5 text-left transition-all duration-200 ${
                      active
                        ? "border-blue-500 bg-blue-50 shadow-sm"
                        : "border-slate-200 bg-white hover:border-slate-300 hover:bg-slate-50"
                    }`}
                  >
                    <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-slate-100 text-slate-700 mb-4">
                      <Icon size={20} />
                    </div>
                    <h3 className="text-sm font-semibold text-slate-900 mb-2">
                      {option.title}
                    </h3>
                    <p className="text-sm leading-6 text-slate-600">
                      {option.subtitle}
                    </p>
                  </button>
                );
              })}
            </div>
          </div>

          <div className="space-y-4">
            <div className="border-b border-slate-200 pb-3">
              <p className="text-xs font-semibold uppercase tracking-[0.22em] text-slate-500">
                Step 2 — Fill in the details
              </p>
            </div>

            <div className="grid gap-4 lg:grid-cols-2">
              <label className="space-y-2 text-sm text-slate-700">
                <span className="font-semibold">Buyer Company Name</span>
                <input
                  value={buyerCompany}
                  onChange={(event) => setBuyerCompany(event.target.value)}
                  placeholder="Acme Steel Works Pvt Ltd"
                  className="w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-blue-400 focus:ring-2 focus:ring-blue-100"
                />
              </label>
              <label className="space-y-2 text-sm text-slate-700">
                <span className="font-semibold">Total Contract Value (₹)</span>
                <input
                  type="text"
                  value={totalValue}
                  onChange={(event) => setTotalValue(event.target.value)}
                  placeholder="₹ 1,25,000"
                  className="w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-blue-400 focus:ring-2 focus:ring-blue-100"
                />
              </label>
              <label className="space-y-2 text-sm text-slate-700">
                <span className="font-semibold">Number of Deliveries / Batches</span>
                <input
                  type="text"
                  value={deliveries}
                  onChange={(event) => setDeliveries(event.target.value)}
                  placeholder="e.g. 3"
                  className="w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-blue-400 focus:ring-2 focus:ring-blue-100"
                />
              </label>
              <label className="space-y-2 text-sm text-slate-700">
                <span className="font-semibold">Payment Window</span>
                <input
                  type="text"
                  value={paymentWindow}
                  onChange={(event) => setPaymentWindow(event.target.value)}
                  placeholder="e.g. 30 days after delivery"
                  className="w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-blue-400 focus:ring-2 focus:ring-blue-100"
                />
              </label>
            </div>

            <div className="space-y-2 text-sm text-slate-700">
              <label className="font-semibold">Scope of Work / What You Will Supply</label>
              <textarea
                value={scope}
                onChange={(event) => setScope(event.target.value)}
                placeholder="Describe the material, manufacturing steps, delivery schedule and quality requirements..."
                rows={5}
                className="w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-blue-400 focus:ring-2 focus:ring-blue-100 resize-none"
              />
            </div>
          </div>

          <Card className="border-blue-100 bg-blue-50 p-5">
            <div className="flex items-start gap-4">
              <div className="rounded-2xl bg-blue-600/10 p-3 text-blue-700">
                <ShieldCheck size={20} />
              </div>
              <div>
                <p className="text-sm font-semibold text-slate-900">Orbitt timestamps your contract</p>
                <p className="text-sm text-slate-600 mt-1">
                  Orbitt timestamps this contract the moment both sides sign. This timestamp is legal evidence under Section 43B(h) if a payment dispute ever occurs.
                </p>
              </div>
            </div>
          </Card>

          <div className="flex flex-col gap-3 border-t border-slate-200 pt-4 sm:flex-row sm:items-center sm:justify-between">
            <button
              type="button"
              onClick={onClose}
              className="inline-flex h-12 items-center justify-center rounded-2xl border border-slate-200 bg-white px-5 text-sm font-semibold text-slate-700 transition hover:bg-slate-50"
            >
              Cancel
            </button>
            <button
              type="button"
              onClick={handleSubmit}
              className="inline-flex h-12 items-center justify-center rounded-2xl bg-slate-900 px-5 text-sm font-semibold text-white transition hover:bg-slate-800"
            >
              Send to buyer for signature
              <ArrowRight size={16} className="ml-2" />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
