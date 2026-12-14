"use client";

import React, { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { motion, useInView } from "framer-motion";
import { ArrowRight, Sparkles } from "lucide-react";
import { placementStats, topRecruiters } from "@/data/placements";

function AnimatedValue({ value }: { value: string }) {
  const ref = useRef<HTMLSpanElement>(null);
  const isInView = useInView(ref, { once: true, margin: "-40px" });
  const [display, setDisplay] = useState(value);

  useEffect(() => {
    if (!isInView) return;
    const match = value.match(/^(\d+(?:\.\d+)?)(.*)$/);
    if (!match) return;

    const target = parseFloat(match[1]);
    const suffix = match[2];
    const isDecimal = match[1].includes(".");
    const duration = 1200;
    const start = performance.now();

    let rafId: number;
    const tick = (now: number) => {
      const progress = Math.min((now - start) / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      const current = target * eased;
      setDisplay(`${isDecimal ? current.toFixed(1) : Math.round(current)}${suffix}`);
      if (progress < 1) {
        rafId = requestAnimationFrame(tick);
      }
    };

    rafId = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(rafId);
  }, [isInView, value]);

  return <span ref={ref}>{display}</span>;
}

export default function CampusPulse() {
  const handleMouseMove = (e: React.MouseEvent<HTMLDivElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    e.currentTarget.style.setProperty("--x", `${e.clientX - rect.left}px`);
    e.currentTarget.style.setProperty("--y", `${e.clientY - rect.top}px`);
  };

  return (
    <section className="w-full py-20 aurora-bg text-white relative overflow-hidden">
      <div className="max-w-7xl mx-auto px-6 md:px-12 relative z-10">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
          className="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-12"
        >
          <div>
            <span className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/10 border border-white/20 text-xs font-semibold tracking-widest uppercase text-blue-200 mb-4">
              <Sparkles size={14} /> Campus Impact &amp; Placements
            </span>
            <h2 className="text-3xl sm:text-4xl md:text-5xl font-extrabold font-poppins">
              Proven Excellence in{" "}
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-300 via-cyan-200 to-indigo-300">
                Numbers
              </span>
            </h2>
          </div>

          <Link
            href="/placements"
            className="inline-flex items-center gap-2 px-5 py-2.5 rounded-full bg-white/10 hover:bg-white/20 border border-white/20 text-sm font-semibold transition-all w-max group"
          >
            View Placement Records
            <ArrowRight size={16} className="group-hover:translate-x-1 transition-transform" />
          </Link>
        </motion.div>

        {/* Interactive Card-Shine Stats Grid */}
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-6 mb-16">
          {placementStats.map((stat, idx) => (
            <motion.div
              key={stat.label}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: idx * 0.1 }}
              onMouseMove={handleMouseMove}
              className="card-shine rounded-2xl bg-white/10 backdrop-blur-md border border-white/15 p-6 sm:p-8 flex flex-col justify-between hover:border-blue-300/40 transition-colors"
            >
              <div className="text-3xl sm:text-4xl mb-3">{stat.icon}</div>
              <div>
                <div className="text-2xl sm:text-4xl font-black font-poppins text-white mb-1">
                  <AnimatedValue value={stat.value} />
                </div>
                <div className="text-xs sm:text-sm text-blue-100/80 font-medium">
                  {stat.label}
                </div>
              </div>
            </motion.div>
          ))}
        </div>

        {/* Top Recruiters Marquee */}
        <div>
          <p className="text-center text-xs font-semibold uppercase tracking-[0.25em] text-blue-200/70 mb-6">
            Our Top Recruiters &amp; Industry Partners
          </p>
          <div className="marquee py-2">
            <div className="marquee__content items-center">
              {topRecruiters.map((company) => (
                <span
                  key={`a-${company}`}
                  className="px-5 py-2.5 rounded-full bg-white/10 border border-white/15 text-sm font-semibold text-white/90 whitespace-nowrap hover:bg-white/20 hover:border-white/30 transition-colors"
                >
                  {company}
                </span>
              ))}
            </div>
            <div className="marquee__content items-center" aria-hidden="true">
              {topRecruiters.map((company) => (
                <span
                  key={`b-${company}`}
                  className="px-5 py-2.5 rounded-full bg-white/10 border border-white/15 text-sm font-semibold text-white/90 whitespace-nowrap hover:bg-white/20 hover:border-white/30 transition-colors"
                >
                  {company}
                </span>
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
