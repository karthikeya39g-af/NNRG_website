"use client";

import React from "react";
import { motion } from "framer-motion";
import { User, Crown, GraduationCap, Quote } from "lucide-react";

const leaders = [
  {
    id: "chairman",
    role: "Chairman's Desk",
    name: "Sri Nalla Narasimha Reddy Garu",
    title: "Chairman, NNRG",
    photo: "/images/nnrg/chairman.jpg",
    icon: Crown,
    color: "brand-blue",
    bg: "bg-brand-blue/10",
    iconColor: "text-brand-blue",
    border: "border-brand-blue",
    message: `Nalla Narasimha Reddy Education Society is established and registered with a primary objective of educating young men and women; to prepare them for fast changing national and international requirements; to fund the needy and promote research in the area of science and technology.

Accordingly, an Integrated Contiguous Campus with multi-disciplinary Technical, Engineering, Pharmacy and Management programs under the banner of Nalla Narasimha Reddy Education Society's (NNRG) Group of Institutions is started at Chowdariguda Village, Ghatkesar Mandal, Medchal-Malkajgiri District, Telangana - 500 088.

The integrated campus consists of the School of Engineering (CSE, CSE-AI&ML, CSE-DS, ECE, Mechanical, Civil, EEE), School of Pharmacy (B.Pharmacy, M.Pharmacy), and School of Management Sciences (MBA).`,
  },
  {
    id: "vice-chairman",
    role: "Vice Chairman's Desk",
    name: "Sri Nalla Prashanth Reddy",
    title: "Vice Chairman, NNRG",
    photo: "",
    icon: Crown,
    color: "brand-orange",
    bg: "bg-brand-orange/10",
    iconColor: "text-brand-orange",
    border: "border-brand-orange",
    message: `Sri Nalla Prashanth Reddy serves as the Vice Chairman of Nalla Narasimha Reddy Education Society's Group of Institutions (NNRG), actively supporting institutional growth, modern infrastructure expansion, industry-academia collaborations, and student innovation initiatives.`,
  },
  {
    id: "director",
    role: "Director's Desk",
    name: "Dr. C. V. Krishna Reddy",
    title: "Director, NNRG",
    photo: "/images/nnrg/director.jpg",
    icon: User,
    color: "brand-purple",
    bg: "bg-brand-purple/10",
    iconColor: "text-brand-purple",
    border: "border-brand-purple",
    message: `Dr. C. V. Krishna Reddy is currently the Director of Nalla Narasimha Reddy Educational Society's Group of Institutions, Hyderabad, Telangana. He obtained his Bachelor's Degree in ECE from Nagarjuna University in 1989, Master's from PSG College of Technology, Coimbatore, and Ph.D. from JNT University, Hyderabad.

He has published and presented over 30 research papers in national and international journals and conferences related to CMOS Analog and Mixed-Signal VLSI Design, Embedded Systems, and Signal Processing, and guides Ph.D. and M.Tech scholars.

He has organized numerous workshops, symposia, and seminars including AICTE-sponsored programs, inspiring students and faculty to achieve academic and research excellence.`,
  },
  {
    id: "dean",
    role: "Dean's Desk — School of Engineering",
    name: "Dr. G. Janardhana Raju",
    title: "Dean - School of Engineering, NNRG",
    photo: "/images/nnrg/dean-soe.jpg",
    icon: GraduationCap,
    color: "brand-red",
    bg: "bg-brand-red/10",
    iconColor: "text-brand-red",
    border: "border-brand-red",
    message: `Dr. G. Janardhana Raju is a dedicated academician with 27 years of professional experience, including 25 years in teaching and 2 years of industrial experience as an SAP MM Consultant. He obtained his Ph.D. in Industrial Engineering from JNTU Hyderabad (2006), M.Tech. from SVU College of Engineering, Tirupati (1999), and B.Tech. in Mechanical Engineering (1996).

He has published and presented 70 research papers in reputed national and international journals and conferences, guided Ph.D. scholars to completion, and is committed to enhancing educational quality and holistic student development.`,
  },
  {
    id: "dean-pharmacy",
    role: "Dean's Desk — School of Pharmacy",
    name: "Prof. Krishna Mohan Chinnala",
    title: "Dean - School of Pharmacy, NNRG",
    photo: "/images/nnrg/dean-sop.jpg",
    icon: GraduationCap,
    color: "brand-blue",
    bg: "bg-brand-blue/10",
    iconColor: "text-brand-blue",
    border: "border-brand-blue",
    message: `Prof. Krishna Mohan Chinnala serves as Dean, School of Pharmacy at NNRG Integrated Campus, Hyderabad. He obtained his B.Pharm (1994) and Ph.D. (2009) from University College of Pharmaceutical Sciences, Kakatiya University, Warangal, and M.Pharm (1998) from Andhra University, Visakhapatnam.

He received AICTE Junior Research Fellowship (1996-1998), DBT Senior Research Fellowship (2003-2006), and has been honored with the Best Pharmacy Teacher Award (TSPC) and Education Excellence Award (Best Researcher).`,
  },
  {
    id: "dean-mba",
    role: "Dean's Desk — School of Management Sciences",
    name: "Dr. T. Ravindra Reddy",
    title: "Dean - School of Management Sciences, NNRG",
    photo: "/images/nnrg/dean-som.jpg",
    icon: GraduationCap,
    color: "brand-purple",
    bg: "bg-brand-purple/10",
    iconColor: "text-brand-purple",
    border: "border-brand-purple",
    message: `Dr. T. Ravindra Reddy, Dean, School of Management Sciences, obtained his Ph.D. from Andhra University, Visakhapatnam, MBA from Kakatiya University, Warangal, and M.Com & B.Com from Sri Krishnadevaraya University, Anantapur.

With over 27 years of teaching and research experience in Marketing and Finance, he leads the MBA program with a focus on academic rigor, case-study learning, and industry readiness.`,
  },
];

export default function AdministrationPage() {
  return (
    <div className="min-h-screen bg-[#fafafc]">
      {/* Hero */}
      <section className="relative overflow-hidden bg-gradient-to-br from-[#1a2b4c] to-[#7C3AED] py-24 px-6">
        <div className="absolute inset-0 opacity-10" style={{ backgroundImage: "radial-gradient(circle at 2px 2px, #fff 1px, transparent 0)", backgroundSize: "32px 32px" }} />
        <div className="relative max-w-4xl mx-auto text-center">
          <motion.div initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7 }}>
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-white/10 border border-white/20 text-white/90 text-sm font-medium mb-6">
              <Crown size={16} /> Leadership
            </div>
            <h1 className="text-4xl md:text-6xl font-extrabold text-white mb-6">Administration</h1>
            <p className="text-xl text-white/80 max-w-2xl mx-auto">
              Meet the visionary leaders who guide NNRG towards excellence, innovation, and impact.
            </p>
          </motion.div>
        </div>
      </section>

      {/* Leader Cards */}
      <section className="max-w-5xl mx-auto px-6 py-16 space-y-12">
        {leaders.map((leader, i) => (
          <motion.div
            key={leader.id}
            id={leader.id}
            initial={{ opacity: 0, y: 40 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, margin: "-80px" }}
            transition={{ delay: i * 0.1, duration: 0.6 }}
            className={`bg-white rounded-3xl shadow-xl border-l-4 ${leader.border} overflow-hidden`}
          >
            <div className="p-8 md:p-12">
              {/* Header */}
              <div className="flex flex-col sm:flex-row sm:items-center gap-6 mb-8">
                <div className={`w-24 h-24 rounded-2xl ${leader.bg} overflow-hidden flex items-center justify-center flex-shrink-0 border border-gray-200 shadow-sm`}>
                  {leader.photo ? (
                    <img
                      src={leader.photo}
                      alt={leader.name}
                      className="w-full h-full object-cover object-top"
                    />
                  ) : (
                    <leader.icon className={leader.iconColor} size={40} />
                  )}
                </div>
                <div>
                  <p className={`text-sm font-bold ${leader.iconColor} uppercase tracking-widest mb-1`}>{leader.role}</p>
                  <h2 className="text-2xl md:text-3xl font-bold text-gray-900">{leader.name}</h2>
                  <p className="text-sm text-gray-500 mt-1">{leader.title}</p>
                </div>
              </div>

              {/* Quote */}
              <div className="relative">
                <Quote className={`${leader.iconColor} opacity-20 absolute -top-4 -left-2`} size={48} />
                <div className="pl-6 space-y-4 text-gray-600 text-lg leading-relaxed whitespace-pre-line">
                  {leader.message}
                </div>
              </div>
            </div>
          </motion.div>
        ))}
      </section>
    </div>
  );
}
