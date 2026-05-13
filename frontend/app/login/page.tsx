"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import {
  Factory,
  Building2,
  Shield,
  ArrowRight,
  ShieldCheck,
  Mail,
  Phone,
  Loader2,
} from "lucide-react";

type AuthStep = "role" | "credential" | "otp";
type RoleType = "manufacturer" | "buyer" | "admin";

interface RoleOption {
  id: RoleType;
  label: string;
  sublabel: string;
  icon: React.ReactNode;
  description: string;
}

const roles: RoleOption[] = [
  {
    id: "manufacturer",
    label: "Manufacturer",
    sublabel: "Manage & Scale",
    icon: <Factory size={24} />,
    description: "Manage RFQs, contracts, milestones and credit access.",
  },
  {
    id: "buyer",
    label: "Buyer / OEM",
    sublabel: "Procure Smart",
    icon: <Building2 size={24} />,
    description: "Discover vendors, create RFQs and manage procurement.",
  },
  {
    id: "admin",
    label: "Admin",
    sublabel: "Oversee Platform",
    icon: <Shield size={24} />,
    description:
      "Monitor platform activity, KYC, disputes, scoring engine and risk systems.",
  },
];

export default function LoginPage() {
  const router = useRouter();

  const [currentStep, setCurrentStep] = useState<AuthStep>("role");
  const [selectedRole, setSelectedRole] = useState<RoleType | null>(null);
  const [credential, setCredential] = useState("");
  const [otp, setOtp] = useState(["", "", "", "", "", ""]);
  const [isLoading, setIsLoading] = useState(false);

  const handleRoleSelect = (roleId: RoleType) => {
    setSelectedRole(roleId);
    setCurrentStep("credential");
  };

  const handleSendOtp = async () => {
    if (!credential.trim()) return;
    setIsLoading(true);
    // Simulate OTP send
    await new Promise((resolve) => setTimeout(resolve, 800));
    setIsLoading(false);
    setCurrentStep("otp");
  };

  const handleOtpChange = (index: number, value: string) => {
    if (!/^\d*$/.test(value)) return;
    const newOtp = [...otp];
    newOtp[index] = value.slice(-1);
    setOtp(newOtp);

    // Auto-focus next input
    if (value && index < 5) {
      const nextInput = document.getElementById(`otp-${index + 1}`);
      nextInput?.focus();
    }
  };

  const handleOtpBackspace = (index: number, e: React.KeyboardEvent) => {
    if (e.key === "Backspace" && !otp[index] && index > 0) {
      const prevInput = document.getElementById(`otp-${index - 1}`);
      prevInput?.focus();
    }
  };

  const handleVerifyOtp = async () => {
    const otpValue = otp.join("");
    if (otpValue.length !== 6) return;

    setIsLoading(true);
    // Simulate verification
    await new Promise((resolve) => setTimeout(resolve, 1000));
    setIsLoading(false);

    // Redirect based on role
    if (selectedRole === "manufacturer") {
      router.push("/dashboard");
    } else if (selectedRole === "buyer") {
      router.push("/buyer/dashboard");
    } else {
      router.push("/admin/platform-overview");
    }
  };

  const handleBackStep = () => {
    if (currentStep === "otp") {
      setCurrentStep("credential");
      setOtp(["", "", "", "", "", ""]);
    } else if (currentStep === "credential") {
      setCurrentStep("role");
      setSelectedRole(null);
      setCredential("");
    }
  };

  const isCredentialValid = (cred: string): boolean => {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    const phoneRegex = /^\+?[\d\s-]{10,}$/;
    return emailRegex.test(cred) || phoneRegex.test(cred);
  };

  return (
    <div className="min-h-screen bg-slate-50 flex items-center justify-center p-4 sm:p-6">
      <div className="w-full max-w-7xl">
        <div className="grid lg:grid-cols-2 gap-0 bg-white border border-slate-200 rounded-3xl shadow-2xl overflow-hidden">
          {/* LEFT SIDE - HERO */}
          <div className="relative bg-gradient-to-br from-slate-900 via-blue-900 to-slate-900 text-white p-8 sm:p-12 lg:p-14 flex flex-col justify-between overflow-hidden">
            {/* Background Glow */}
            <div className="absolute top-0 right-0 w-[500px] h-[500px] bg-blue-500/10 blur-3xl rounded-full" />
            <div className="absolute bottom-0 left-0 w-[300px] h-[300px] bg-blue-600/5 blur-3xl rounded-full" />

            {/* Logo */}
            <div className="relative z-10">
              <div className="flex items-center gap-3 mb-12">
                <div className="w-12 h-12 rounded-2xl bg-gradient-to-br from-blue-400 to-blue-600 flex items-center justify-center shadow-lg">
                  <ShieldCheck size={24} className="text-white" />
                </div>
                <div>
                  <h1 className="text-2xl font-bold tracking-tight">Orbitt</h1>
                  <p className="text-sm text-blue-200">Trust Infrastructure</p>
                </div>
              </div>

              {/* Hero Content */}
              <div>
                <p className="uppercase tracking-[0.2em] text-xs text-blue-300 font-semibold">
                  Manufacturing Intelligence
                </p>

                <h2 className="mt-6 text-4xl sm:text-5xl lg:text-6xl leading-tight font-bold tracking-tight">
                  Secure procurement
                  <br />
                  for modern
                  <br />
                  <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-300 to-blue-400">
                    industries.
                  </span>
                </h2>

                <p className="mt-8 text-slate-300 leading-8 text-base sm:text-lg max-w-xl">
                  Connect OEM buyers and manufacturers through trusted
                  procurement workflows, RFQs, digital contracts, and
                  intelligent dispute resolution.
                </p>
              </div>
            </div>

            {/* Stats */}
            <div className="relative z-10 grid grid-cols-3 gap-3 sm:gap-4 mt-12 sm:mt-16">
              <div className="bg-white/5 border border-white/10 rounded-2xl p-4 sm:p-6 backdrop-blur-sm hover:bg-white/8 transition-colors">
                <h3 className="text-2xl sm:text-3xl font-bold">71M+</h3>
                <p className="text-slate-300 text-xs sm:text-sm mt-2">
                  MSMEs in India
                </p>
              </div>

              <div className="bg-white/5 border border-white/10 rounded-2xl p-4 sm:p-6 backdrop-blur-sm hover:bg-white/8 transition-colors">
                <h3 className="text-2xl sm:text-3xl font-bold">₹50K Cr</h3>
                <p className="text-slate-300 text-xs sm:text-sm mt-2">
                  Unpaid dues
                </p>
              </div>

              <div className="bg-white/5 border border-white/10 rounded-2xl p-4 sm:p-6 backdrop-blur-sm hover:bg-white/8 transition-colors">
                <h3 className="text-2xl sm:text-3xl font-bold">24/7</h3>
                <p className="text-slate-300 text-xs sm:text-sm mt-2">
                  Trust monitoring
                </p>
              </div>
            </div>
          </div>

          {/* RIGHT SIDE - AUTH */}
          <div className="p-8 sm:p-12 lg:p-14 flex items-center min-h-full">
            <div className="w-full max-w-md mx-auto">
              {/* Header */}
              <div>
                <span className="inline-flex px-3 py-1.5 rounded-full bg-blue-50 text-blue-700 text-xs font-semibold border border-blue-100">
                  Enterprise Access
                </span>

                <h1 className="mt-6 text-3xl sm:text-4xl font-bold text-slate-900 tracking-tight">
                  {currentStep === "role" && "Welcome"}
                  {currentStep === "credential" && "Verify credential"}
                  {currentStep === "otp" && "Enter OTP"}
                </h1>

                <p className="mt-3 text-slate-600 text-base leading-7">
                  {currentStep === "role" &&
                    "Select your role to access your workspace."}
                  {currentStep === "credential" &&
                    "We'll send a one-time password to verify your identity."}
                  {currentStep === "otp" &&
                    `Enter the 6-digit code sent to ${credential}`}
                </p>
              </div>

              {/* ROLE SELECTION STEP */}
              {currentStep === "role" && (
                <div className="mt-10 space-y-4">
                  <label className="text-sm font-semibold text-slate-700 uppercase tracking-wide block">
                    Continue As
                  </label>

                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                    {roles.map((role) => (
                      <button
                        key={role.id}
                        onClick={() => handleRoleSelect(role.id)}
                        className={`group rounded-2xl border-2 p-5 text-left transition-all duration-300 ${
                          selectedRole === role.id
                            ? "border-blue-500 bg-gradient-to-br from-blue-50 to-blue-100/50 shadow-lg shadow-blue-200/20"
                            : "border-slate-200 hover:border-slate-300 bg-white hover:shadow-md"
                        }`}
                      >
                        <div
                          className={`w-12 h-12 rounded-xl flex items-center justify-center transition-all ${
                            selectedRole === role.id
                              ? "bg-gradient-to-br from-blue-500 to-blue-600 text-white shadow-lg"
                              : "bg-slate-900 text-white group-hover:bg-slate-800"
                          }`}
                        >
                          {role.icon}
                        </div>

                        <div className="mt-4">
                          <h3 className="font-semibold text-slate-900 text-sm">
                            {role.label}
                          </h3>
                          <p className="text-xs text-slate-500 mt-1">
                            {role.sublabel}
                          </p>
                        </div>

                        <p className="mt-3 text-xs text-slate-600 leading-5">
                          {role.description}
                        </p>
                      </button>
                    ))}
                  </div>

                  <button
                    onClick={() =>
                      selectedRole && setCurrentStep("credential")
                    }
                    disabled={!selectedRole}
                    className="w-full mt-8 h-12 rounded-xl bg-slate-900 hover:bg-slate-800 disabled:bg-slate-300 disabled:cursor-not-allowed transition-all text-white font-semibold flex items-center justify-center gap-2 shadow-lg"
                  >
                    Continue
                    <ArrowRight size={18} />
                  </button>
                </div>
              )}

              {/* CREDENTIAL STEP */}
              {currentStep === "credential" && (
                <div className="mt-10 space-y-6">
                  <div>
                    <label className="text-sm font-semibold text-slate-700 block mb-3">
                      Email or Phone Number
                    </label>

                    <div className="relative">
                      <div className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400">
                        {credential.includes("@") ||
                        credential.includes(".") ? (
                          <Mail size={20} />
                        ) : (
                          <Phone size={20} />
                        )}
                      </div>

                      <input
                        type="text"
                        value={credential}
                        onChange={(e) => setCredential(e.target.value)}
                        placeholder="you@company.com or +91 9876543210"
                        className="w-full h-12 rounded-xl border border-slate-300 bg-white pl-12 pr-4 text-slate-900 outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
                      />
                    </div>

                    <p className="mt-2 text-xs text-slate-500">
                      Enter your business email or phone number
                    </p>
                  </div>

                  <div className="flex flex-col gap-3">
                    <button
                      onClick={handleSendOtp}
                      disabled={!isCredentialValid(credential) || isLoading}
                      className="w-full h-12 rounded-xl bg-blue-600 hover:bg-blue-700 disabled:bg-slate-300 disabled:cursor-not-allowed transition-all text-white font-semibold flex items-center justify-center gap-2 shadow-lg"
                    >
                      {isLoading ? (
                        <>
                          <Loader2 size={18} className="animate-spin" />
                          Sending...
                        </>
                      ) : (
                        <>
                          Send OTP
                          <ArrowRight size={18} />
                        </>
                      )}
                    </button>

                    <button
                      onClick={handleBackStep}
                      className="w-full h-12 rounded-xl border border-slate-300 bg-white hover:bg-slate-50 transition-all text-slate-900 font-semibold"
                    >
                      Back
                    </button>
                  </div>
                </div>
              )}

              {/* OTP VERIFICATION STEP */}
              {currentStep === "otp" && (
                <div className="mt-10 space-y-8">
                  <div>
                    <label className="text-sm font-semibold text-slate-700 block mb-4">
                      6-Digit Verification Code
                    </label>

                    <div className="flex gap-2 sm:gap-3 justify-center">
                      {otp.map((digit, index) => (
                        <input
                          key={index}
                          id={`otp-${index}`}
                          type="text"
                          maxLength={1}
                          value={digit}
                          onChange={(e) =>
                            handleOtpChange(index, e.target.value)
                          }
                          onKeyDown={(e) => handleOtpBackspace(index, e)}
                          placeholder="0"
                          className="w-10 h-12 sm:w-12 sm:h-14 rounded-lg border-2 border-slate-300 bg-white text-center text-lg font-semibold text-slate-900 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all"
                        />
                      ))}
                    </div>

                    <p className="mt-4 text-center text-sm text-slate-500">
                      Check your email or SMS for the code
                    </p>
                  </div>

                  <div className="flex flex-col gap-3">
                    <button
                      onClick={handleVerifyOtp}
                      disabled={otp.join("").length !== 6 || isLoading}
                      className="w-full h-12 rounded-xl bg-emerald-600 hover:bg-emerald-700 disabled:bg-slate-300 disabled:cursor-not-allowed transition-all text-white font-semibold flex items-center justify-center gap-2 shadow-lg"
                    >
                      {isLoading ? (
                        <>
                          <Loader2 size={18} className="animate-spin" />
                          Verifying...
                        </>
                      ) : (
                        <>
                          Verify & Continue
                          <ArrowRight size={18} />
                        </>
                      )}
                    </button>

                    <button
                      onClick={handleBackStep}
                      className="w-full h-12 rounded-xl border border-slate-300 bg-white hover:bg-slate-50 transition-all text-slate-900 font-semibold"
                    >
                      Back
                    </button>

                    <button className="w-full py-2 text-sm font-semibold text-blue-600 hover:text-blue-700 transition-colors">
                      Didn't receive code? Resend
                    </button>
                  </div>
                </div>
              )}

              {/* Footer */}
              {currentStep === "role" && (
                <div className="mt-10 text-center text-sm text-slate-600">
                  <p>
                    Don't have an account?{" "}
                    <button className="text-blue-600 font-semibold hover:text-blue-700 transition-colors">
                      Request access
                    </button>
                  </p>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}