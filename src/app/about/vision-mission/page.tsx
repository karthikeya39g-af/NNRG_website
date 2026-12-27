"use client";

import React from "react";
import { motion } from "framer-motion";
import { Eye, Target, Star, Award, Lightbulb, BookOpen, Users, Globe } from "lucide-react";

const values = [
  { icon: Star, title: "Excellence", desc: "Striving for the highest standards in education, research, and service to society.", color: "text-brand-blue", bg: "bg-brand-blue/10" },
  { icon: Lightbulb, title: "Innovation", desc: "Encouraging creative thinking, problem solving, and technological advancement.", color: "text-brand-purple", bg: "bg-brand-purple/10" },
  { icon: Users, title: "Integrity", desc: "Upholding ethical values, transparency, and honesty in all activities.", color: "text-brand-red", bg: "bg-brand-red/10" },
  { icon: Globe, title: "Inclusivity", desc: "Providing equal opportunities to every student regardless of background.", color: "text-brand-orange", bg: "bg-brand-orange/10" },
  { icon: BookOpen, title: "Knowledge", desc: "Promoting a culture of continuous learning and intellectual curiosity.", color: "text-brand-blue", bg: "bg-brand-blue/10" },
  { icon: Award, title: "Leadership", desc: "Developing future leaders who make a positive impact on society.", color: "text-brand-purple", bg: "bg-brand-purple/10" },
];

const peos = [
  "Graduates will have the ability to apply their knowledge of mathematics, science, and engineering to solve complex engineering problems.",
  "Graduates will demonstrate competency in their chosen career through continuous professional development and lifelong learning.",
  "Graduates will exhibit professional, ethical, and societal responsibility while working collaboratively in multidisciplinary teams.",
];

const psos = [
  "Apply foundational knowledge of data science, statistics, and computing techniques to effectively analyze data and develop solutions for real-world problems.",
  "Ability to develop and apply machine learning and data analytics models for intelligent decision-making in real-world applications.",
];

export default function VisionMissionPage() {
  return (
    <div className="min-h-screen bg-white">
      {/* Hero */}
      <section className="relative overflow-hidden bg-gradient-to-br from-[#1a2b4c] via-[#1E88E5]/90 to-[#7C3AED] py-24 px-6">
        <div className="absolute inset-0 opacity-10" style={{ backgroundImage: "linear-gradient(#fff 1px, transparent 1px), linear-gradient(90deg, #fff 1px, transparent 1px)", backgroundSize: "40px 40px" }} />
        <div className="relative max-w-4xl mx-auto text-center">
          <motion.div initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7 }}>
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-white/10 border border-white/20 text-white/90 text-sm font-medium mb-6">
              <Star size={16} /> Our Guiding Philosophy
            </div>
            <h1 className="text-4xl md:text-6xl font-extrabold text-white mb-6 leading-tight">
              Vision, Mission & Core Values
            </h1>
            <p className="text-xl text-white/80 max-w-2xl mx-auto leading-relaxed">
              The foundation upon which NNRG builds excellence — guiding every decision, every program, and every interaction.
            </p>
          </motion.div>
        </div>
      </section>

      {/* Vision & Mission Cards */}
      <section className="max-w-6xl mx-auto px-6 -mt-12 relative z-10">
        <div className="grid md:grid-cols-2 gap-8">
          {/* Vision */}
          <motion.div
            initial={{ opacity: 0, x: -40 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.2, duration: 0.7 }}
            className="bg-white rounded-3xl p-10 shadow-2xl border-t-4 border-brand-blue"
          >
            <div className="w-14 h-14 rounded-2xl bg-brand-blue/10 flex items-center justify-center mb-6">
              <Eye className="text-brand-blue" size={28} />
            </div>
            <h2 className="text-2xl font-bold text-gray-900 mb-4 font-poppins">Our Vision</h2>
            <blockquote className="border-l-4 border-brand-blue pl-5 py-3 bg-blue-50/50 rounded-r-2xl font-serif italic text-gray-800 text-xl leading-relaxed text-justify">
              &ldquo;To be a premier institution ensuring globally competent and ethically strong professionals.&rdquo;
            </blockquote>
            <div className="mt-6 pt-5 border-t border-gray-100 text-sm text-gray-600 flex flex-wrap gap-2">
              <span className="px-3 py-1 rounded-full bg-brand-blue/10 text-brand-blue font-semibold">Motto: &ldquo;Dream Big and Aim High&rdquo;</span>
              <span className="px-3 py-1 rounded-full bg-gray-100 text-gray-700 font-medium">Discipline &bull; Hard Work &bull; Respect &amp; Values</span>
            </div>
          </motion.div>

          {/* Mission */}
          <motion.div
            initial={{ opacity: 0, x: 40 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.3, duration: 0.7 }}
            className="bg-white rounded-3xl p-10 shadow-2xl border-t-4 border-brand-purple"
          >
            <div className="w-14 h-14 rounded-2xl bg-brand-purple/10 flex items-center justify-center mb-6">
              <Target className="text-brand-purple" size={28} />
            </div>
            <h2 className="text-2xl font-bold text-gray-900 mb-4 font-poppins">Our Mission</h2>
            <div className="space-y-3">
              {[
                "To provide higher education by refining the traditional methods of teaching to make globally competent professionals.",
                "To impart quality education by providing the state of the art infrastructure and innovative research facilities.",
                "To practise and promote high standards of professional ethics, transparency and accountability.",
              ].map((m, i) => (
                <div key={i} className="flex items-start gap-4 p-3.5 rounded-2xl bg-purple-50/40 border border-purple-100">
                  <span className="px-2.5 py-1 rounded-full bg-gradient-to-br from-brand-purple to-brand-blue text-white font-bold text-xs flex-shrink-0 mt-0.5">
                    M{i + 1}
                  </span>
                  <span className="text-gray-700 text-sm leading-relaxed text-justify">{m}</span>
                </div>
              ))}
            </div>
          </motion.div>
        </div>
      </section>

      {/* Core Values */}
      <section className="max-w-6xl mx-auto px-6 py-20">
        <div className="text-center mb-14">
          <h2 className="text-3xl md:text-4xl font-bold text-gray-900 mb-4">Core Values & HALLMARKS</h2>
          <p className="text-gray-500 text-lg max-w-2xl mx-auto">The principles that define who we are and how we operate every day.</p>
        </div>
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {values.map((v, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.08 }}
              whileHover={{ y: -6 }}
              className="bg-white rounded-2xl p-8 shadow-md border border-gray-100 hover:shadow-xl transition-all"
            >
              <div className={`w-12 h-12 rounded-xl ${v.bg} flex items-center justify-center mb-5`}>
                <v.icon className={v.color} size={24} />
              </div>
              <h3 className="text-xl font-bold text-gray-900 mb-3">{v.title}</h3>
              <p className="text-gray-500 leading-relaxed">{v.desc}</p>
            </motion.div>
          ))}
        </div>
      </section>

      {/* PEOs & PSOs */}
      <section className="bg-gray-50 py-20 px-6">
        <div className="max-w-4xl mx-auto space-y-16">
          <div>
            <div className="text-center mb-10">
              <h2 className="text-3xl font-bold text-gray-900 mb-3">Program Educational Objectives (PEOs)</h2>
              <p className="text-gray-500">Three core long-term objectives our graduates achieve after graduation.</p>
            </div>
            <div className="space-y-4">
              {peos.map((peo, i) => (
                <motion.div
                  key={i}
                  initial={{ opacity: 0, x: -20 }}
                  whileInView={{ opacity: 1, x: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: i * 0.1 }}
                  className="flex items-center gap-5 bg-white rounded-2xl p-6 shadow-sm border border-gray-100"
                >
                  <div className="w-12 h-12 rounded-full bg-gradient-to-br from-brand-blue to-brand-purple flex items-center justify-center text-white font-bold text-sm flex-shrink-0">
                    PEO{i + 1}
                  </div>
                  <p className="text-gray-700 leading-relaxed text-justify">{peo}</p>
                </motion.div>
              ))}
            </div>
          </div>

          <div>
            <div className="text-center mb-10">
              <h2 className="text-3xl font-bold text-gray-900 mb-3">Program Specific Outcomes (PSOs)</h2>
              <p className="text-gray-500">Specialized competencies in Data Science, Machine Learning, and Analytics.</p>
            </div>
            <div className="space-y-4">
              {psos.map((pso, i) => (
                <motion.div
                  key={i}
                  initial={{ opacity: 0, x: -20 }}
                  whileInView={{ opacity: 1, x: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: i * 0.1 }}
                  className="flex items-center gap-5 bg-white rounded-2xl p-6 shadow-sm border border-gray-100"
                >
                  <div className="w-12 h-12 rounded-full bg-gradient-to-br from-brand-purple to-brand-red flex items-center justify-center text-white font-bold text-sm flex-shrink-0">
                    PSO{i + 1}
                  </div>
                  <p className="text-gray-700 leading-relaxed text-justify">{pso}</p>
                </motion.div>
              ))}
            </div>
          </div>
        </div>
      </section>
    </div>
  );
}
