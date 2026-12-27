"use client";

import React from "react";
import Link from "next/link";
import { motion } from "framer-motion";
import { ArrowLeft, Calendar, Download, FileText } from "lucide-react";

const timetableGroups = [
  {
    program: "B.Tech Time Tables",
    color: "border-brand-blue",
    badge: "bg-brand-blue/10 text-brand-blue",
    items: [
      { title: "B.Tech I Year I Sem (R-25) Regular — Jan 2026", file: "/docs/exam-cell/BTech-I-Year-I-Sem-R25-Regular-Jan-2026.pdf" },
      { title: "B.Tech I Year I Sem (R-22) Supply — Jan 2026", file: "/docs/exam-cell/BTech-I-Year-I-Sem-R22-Supply-Jan-2026.pdf" },
      { title: "B.Tech II Year I Sem (R-22) Regular & Supply — Dec 2025", file: "/docs/exam-cell/BTech-II-Year-I-Sem-R22-Dec-2025.pdf" },
      { title: "B.Tech III Year I Sem (R-22) Regular & Supply — Dec 2025", file: "/docs/exam-cell/BTech-III-Year-I-Sem-R22-Dec-2025.pdf" },
      { title: "B.Tech IV Year I Sem (R-22) Regular — 2025-26", file: "/docs/exam-cell/BTech-IV-Year-I-Sem-R22-2025-26.pdf" },
    ],
  },
  {
    program: "B.Pharmacy Time Tables",
    color: "border-emerald-600",
    badge: "bg-emerald-50 text-emerald-700",
    items: [
      { title: "B.Pharm I Year I Sem (R-25) Regular — March 2026", file: "/docs/exam-cell/BPharm-I-Year-I-Sem-R25-March-2026.pdf" },
      { title: "B.Pharm II Year I Sem (R-22) Regular & Supply — March 2026", file: "/docs/exam-cell/BPharm-II-Year-I-Sem-R22-March-2026.pdf" },
    ],
  },
  {
    program: "MBA & M.Tech Time Tables",
    color: "border-brand-purple",
    badge: "bg-brand-purple/10 text-brand-purple",
    items: [
      { title: "MBA II Year II Sem Regular — June 2025", file: "/docs/exam-cell/MBA-II-Year-II-Sem-Regular-June-2025.pdf" },
      { title: "M.Tech I Year I Sem (R-24) Regular — Feb 2025", file: "/docs/exam-cell/MTech-I-Year-I-Sem-R24-Feb-2025.pdf" },
    ],
  },
];

export default function ExamTimetablesPage() {
  return (
    <div className="min-h-screen bg-[#fafafc]">
      {/* Hero */}
      <section className="relative overflow-hidden bg-gradient-to-br from-[#1a2b4c] via-[#7C3AED]/80 to-[#1E88E5] py-20 px-6">
        <div className="max-w-5xl mx-auto">
          <Link
            href="/academics/exam-cell"
            className="inline-flex items-center gap-2 text-white/80 hover:text-white text-sm font-medium mb-6 transition-colors"
          >
            <ArrowLeft size={16} /> Back to Examination Cell
          </Link>
          <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.6 }}>
            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-white/10 border border-white/20 text-white/90 text-xs font-semibold uppercase tracking-wider mb-4">
              <Calendar size={14} /> Direct PDF Downloads
            </div>
            <h1 className="text-3xl md:text-5xl font-extrabold text-white mb-4">
              Examination Time Tables
            </h1>
            <p className="text-lg text-white/80 max-w-2xl">
              Download official regular and supplementary examination time tables for B.Tech, B.Pharmacy, MBA, and M.Tech directly.
            </p>
          </motion.div>
        </div>
      </section>

      <div className="max-w-5xl mx-auto px-6 py-14 space-y-10">
        {timetableGroups.map((group) => (
          <section key={group.program} className={`bg-white rounded-3xl shadow-md border-l-4 ${group.color} p-6 md:p-8`}>
            <div className="flex items-center justify-between mb-6 flex-wrap gap-3">
              <h2 className="text-xl md:text-2xl font-bold text-gray-900">{group.program}</h2>
              <span className={`px-3 py-1 rounded-full text-xs font-bold ${group.badge}`}>
                {group.items.length} Schedules
              </span>
            </div>
            <div className="space-y-3">
              {group.items.map((item) => (
                <div
                  key={item.file}
                  className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-gray-50 hover:bg-blue-50/40 rounded-2xl px-5 py-4 border border-gray-100 transition-colors"
                >
                  <div className="flex items-center gap-3">
                    <FileText size={18} className="text-brand-blue flex-shrink-0" />
                    <span className="font-medium text-gray-800 text-sm">{item.title}</span>
                  </div>
                  <div className="flex items-center gap-2 flex-shrink-0">
                    <a
                      href={item.file}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="px-4 py-2 rounded-xl bg-white border border-gray-200 text-gray-700 text-xs font-semibold hover:border-brand-blue hover:text-brand-blue transition-colors"
                    >
                      View
                    </a>
                    <a
                      href={item.file}
                      download
                      className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-brand-blue text-white text-xs font-semibold hover:bg-blue-700 transition-colors"
                    >
                      <Download size={14} /> Download
                    </a>
                  </div>
                </div>
              ))}
            </div>
          </section>
        ))}
      </div>
    </div>
  );
}
