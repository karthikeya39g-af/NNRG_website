"use client";
import React from "react";
import Image from "next/image";
import { motion } from "framer-motion";
import { ArrowRight } from "lucide-react";
import Link from "next/link";

export default function Hero() {
  return (
    <section className="relative w-full min-h-screen h-auto py-16 sm:py-24 flex flex-col justify-center overflow-hidden bg-black">
      {/* Background Image */}
      <div className="absolute inset-0 w-full h-full">
        <Image 
          src="/images/nnrg-campus.png" 
          alt="NNRG Campus" 
          fill
          priority
          sizes="100vw"
          className="object-cover object-[50%_80%]" 
        />
      </div>

      {/* Rich Dark Gradient Overlay for clear text legibility while showing NNRG campus */}
      <div className="absolute inset-0 bg-gradient-to-b from-[#0a0f1d]/40 via-[#0a0f1d]/55 to-[#0a0f1d]/90 pointer-events-none"></div>

      {/* Content Layout - Centered Vertically */}
      <div className="relative z-10 w-full max-w-5xl mx-auto px-4 sm:px-6 md:px-12 flex flex-col items-center text-center mt-12 sm:mt-16 md:mt-20">
        <motion.h1 
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.3 }}
          className="text-2xl md:text-3xl font-semibold text-white tracking-[0.2em] mb-3 uppercase drop-shadow-[0_2px_10px_rgba(0,0,0,0.8)]"
        >
          NNRG
        </motion.h1>

        <motion.h2
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.4 }}
          className="text-4xl sm:text-5xl md:text-6xl lg:text-7xl font-black font-poppins text-transparent bg-clip-text bg-gradient-to-r from-red-400 via-orange-300 to-purple-400 leading-[1.1] mb-5 drop-shadow-[0_6px_24px_rgba(0,0,0,0.75)]"
        >
          Department of<br className="hidden md:block" /> Data Science
        </motion.h2>
        
        <motion.h3 
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.5 }}
          className="text-xl sm:text-2xl md:text-3xl font-medium text-white mb-6 drop-shadow-[0_2px_12px_rgba(0,0,0,0.9)]"
        >
          Building Tomorrow&apos;s AI Leaders
        </motion.h3>

        <motion.p 
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.6 }}
          className="inline-block px-4 py-1.5 rounded-full bg-black/35 backdrop-blur-sm border border-white/15 text-[10px] sm:text-xs md:text-sm text-gray-100 font-inter font-semibold tracking-[0.25em] uppercase mb-10 shadow-md"
        >
          AI &bull; ML &bull; Big Data &bull; Cloud
        </motion.p>

        {/* 3 Interactive CTA Buttons */}
        <motion.div 
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.7 }}
          className="flex flex-col sm:flex-row items-stretch sm:items-center justify-center gap-4 sm:gap-6 w-full max-w-[280px] sm:max-w-none"
        >
          <Link
            href="/programs"
            className="w-full sm:w-auto px-6 sm:px-10 py-3 sm:py-4 bg-white text-black rounded-full font-bold text-base sm:text-lg shadow-[0_8px_24px_rgba(255,255,255,0.25)] hover:shadow-[0_12px_32px_rgba(255,255,255,0.4)] hover:-translate-y-1 transition-all flex items-center justify-center gap-2"
          >
            🚀 Explore Programs
          </Link>
          <Link
            href="/curriculum"
            className="w-full sm:w-auto px-6 sm:px-10 py-3 sm:py-4 bg-black/40 backdrop-blur-sm border-2 border-white/70 text-white rounded-full font-bold text-base sm:text-lg hover:bg-white/15 hover:border-white hover:-translate-y-0.5 transition-all flex items-center justify-center gap-2"
          >
            📘 Curriculum
          </Link>
          <Link
            href="#contact"
            className="w-full sm:w-auto px-6 sm:px-6 py-3 sm:py-4 bg-black/30 backdrop-blur-sm text-gray-100 rounded-full font-bold text-base sm:text-lg hover:text-white hover:bg-black/45 transition-all flex items-center justify-center gap-2 group"
          >
            Admissions <ArrowRight size={20} className="group-hover:translate-x-1 transition-transform" />
          </Link>
        </motion.div>

        {/* Scroll Indicator (in-flow below CTA buttons so it never collides) */}
        <motion.div 
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1.2, duration: 0.8 }}
          className="mt-10 flex flex-col items-center text-gray-300"
        >
          <span className="text-[10px] font-semibold tracking-[0.3em] uppercase mb-2 text-center drop-shadow">Explore the Department</span>
          <motion.div animate={{ y: [0, 6, 0] }} transition={{ repeat: Infinity, duration: 1.5, ease: "easeInOut" }}>
            <ArrowRight className="rotate-90" size={16} />
          </motion.div>
        </motion.div>
      </div>
    </section>
  );
}
