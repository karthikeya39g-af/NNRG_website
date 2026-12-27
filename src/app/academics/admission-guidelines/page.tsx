"use client";

import React from "react";
import Link from "next/link";
import { motion } from "framer-motion";
import { ArrowLeft, CheckCircle, ClipboardList, FileText, GraduationCap } from "lucide-react";

const seatIntake = [
  { program: "B.Tech – Computer Science & Engineering (CSE)", total: 420, catA: 294, catB: 126 },
  { program: "B.Tech – CSE (AI & ML)", total: 240, catA: 168, catB: 72 },
  { program: "B.Tech – CSE (Data Science)", total: 180, catA: 126, catB: 54 },
  { program: "B.Tech – Electronics & Communication Engineering (ECE)", total: 180, catA: 126, catB: 54 },
  { program: "B.Tech – Civil Engineering", total: 30, catA: 21, catB: 9 },
  { program: "M.Tech – ECE (Embedded System & VLSI)", total: 18, catA: 13, catB: 5 },
  { program: "B.Pharmacy", total: 100, catA: 70, catB: 30 },
  { program: "M.Pharmacy (Pharmaceutics)", total: 15, catA: 11, catB: 4 },
  { program: "M.Pharmacy (Pharmaceutical Analysis)", total: 15, catA: 11, catB: 4 },
  { program: "Master of Business Administration (MBA)", total: 60, catA: 42, catB: 18 },
];

const documentsRequired = [
  { sno: 1, name: "Aadhar Card", apTs: "YES", national: "YES" },
  { sno: 2, name: "SSC / 10th Class Certificate", apTs: "YES", national: "YES" },
  { sno: 3, name: "Intermediate / 10+2 Certificate", apTs: "YES", national: "YES" },
  { sno: 4, name: "Degree / 10+2+3 or 4 (for PG courses)", apTs: "YES", national: "YES" },
  { sno: 5, name: "Transfer Certificate (TC)", apTs: "YES", national: "YES" },
  { sno: 6, name: "Bonafide Certificates from Class VI to Intermediate / Degree", apTs: "YES", national: "NO" },
  { sno: 7, name: "Passing Certificates from Class X to Degree", apTs: "NO", national: "YES" },
  { sno: 8, name: "TGEAPCET / TGECET / TGICET / TGPGECET Hall Ticket", apTs: "YES", national: "NO" },
  { sno: 9, name: "TGEAPCET / TGECET / TGICET / TGPGECET Rank Card", apTs: "YES", national: "NO" },
  { sno: 10, name: "Caste / Income Certificate (if applicable)", apTs: "YES", national: "YES" },
  { sno: 11, name: "Passport Size Photographs (6 Nos.)", apTs: "YES", national: "YES" },
];

export default function AdmissionGuidelinesPage() {
  return (
    <div className="min-h-screen bg-[#fafafc]">
      {/* Hero */}
      <section className="relative overflow-hidden bg-gradient-to-br from-[#1a2b4c] via-indigo-800 to-[#7C3AED] py-20 px-6">
        <div className="max-w-5xl mx-auto">
          <Link
            href="/academics"
            className="inline-flex items-center gap-2 text-white/80 hover:text-white text-sm font-medium mb-6 transition-colors"
          >
            <ArrowLeft size={16} /> Back to Academics
          </Link>
          <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.6 }}>
            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-white/10 border border-white/20 text-white/90 text-xs font-semibold uppercase tracking-wider mb-4">
              <ClipboardList size={14} /> Official Admission Guidelines
            </div>
            <h1 className="text-3xl md:text-5xl font-extrabold text-white mb-4">
              Admission Process &amp; Guidelines
            </h1>
            <p className="text-lg text-white/80 max-w-3xl">
              Complete eligibility criteria, A-Category (Counseling) &amp; B-Category (Management) seat distribution, and required documents for NNRG admissions.
            </p>
          </motion.div>
        </div>
      </section>

      <div className="max-w-5xl mx-auto px-6 py-16 space-y-14">
        {/* Program-wise Admission Pattern */}
        <section className="grid md:grid-cols-3 gap-6">
          <div className="bg-white rounded-2xl p-7 shadow-md border-t-4 border-brand-blue">
            <GraduationCap className="text-brand-blue mb-3" size={28} />
            <h2 className="text-xl font-bold text-gray-900 mb-3">B.Tech &amp; Lateral Entry</h2>
            <p className="text-gray-600 text-sm leading-relaxed text-justify mb-3">
              Minimum qualification for first-year B.Tech is a pass in Intermediate (10+2) conducted by the Board of Intermediate Education, Telangana/A.P. or equivalent with Mathematics, Physics, and Chemistry.
            </p>
            <ul className="space-y-2 text-sm text-gray-600">
              <li className="flex items-start gap-2">
                <CheckCircle size={15} className="text-brand-blue mt-0.5 flex-shrink-0" />
                <span><strong>70% A-Category:</strong> Allotted based on merit in <strong>TGEAPCET</strong>.</span>
              </li>
              <li className="flex items-start gap-2">
                <CheckCircle size={15} className="text-brand-blue mt-0.5 flex-shrink-0" />
                <span><strong>30% B-Category:</strong> Filled under Management / NRI / NRI-Sponsored norms.</span>
              </li>
              <li className="flex items-start gap-2">
                <CheckCircle size={15} className="text-brand-blue mt-0.5 flex-shrink-0" />
                <span><strong>Lateral Entry (10%):</strong> Direct II-year admission based on <strong>TGECET</strong> merit.</span>
              </li>
            </ul>
          </div>

          <div className="bg-white rounded-2xl p-7 shadow-md border-t-4 border-emerald-600">
            <GraduationCap className="text-emerald-600 mb-3" size={28} />
            <h2 className="text-xl font-bold text-gray-900 mb-3">B.Pharmacy</h2>
            <p className="text-gray-600 text-sm leading-relaxed text-justify mb-3">
              Minimum qualification for first-year B.Pharmacy is a pass in Intermediate (10+2) or equivalent with Mathematics / Biology, Physics, and Chemistry as optional subjects.
            </p>
            <ul className="space-y-2 text-sm text-gray-600">
              <li className="flex items-start gap-2">
                <CheckCircle size={15} className="text-emerald-600 mt-0.5 flex-shrink-0" />
                <span><strong>70% A-Category:</strong> Allotted based on merit in <strong>TGEAPCETB</strong>.</span>
              </li>
              <li className="flex items-start gap-2">
                <CheckCircle size={15} className="text-emerald-600 mt-0.5 flex-shrink-0" />
                <span><strong>30% B-Category:</strong> Filled under Management / NRI norms as per PCI &amp; state rules.</span>
              </li>
            </ul>
          </div>

          <div className="bg-white rounded-2xl p-7 shadow-md border-t-4 border-brand-purple">
            <GraduationCap className="text-brand-purple mb-3" size={28} />
            <h2 className="text-xl font-bold text-gray-900 mb-3">MBA &amp; PG Courses</h2>
            <p className="text-gray-600 text-sm leading-relaxed text-justify mb-3">
              Minimum qualification for MBA is a pass in an undergraduate degree (10+2+3). M.Tech and M.Pharmacy require B.Tech / B.Pharmacy respectively.
            </p>
            <ul className="space-y-2 text-sm text-gray-600">
              <li className="flex items-start gap-2">
                <CheckCircle size={15} className="text-brand-purple mt-0.5 flex-shrink-0" />
                <span><strong>70% A-Category:</strong> Allotted based on merit in <strong>TGICET</strong> (MBA) or <strong>TGPGECET</strong> (M.Tech / M.Pharm).</span>
              </li>
              <li className="flex items-start gap-2">
                <CheckCircle size={15} className="text-brand-purple mt-0.5 flex-shrink-0" />
                <span><strong>30% B-Category:</strong> Filled as per state government &amp; institutional guidelines.</span>
              </li>
            </ul>
          </div>
        </section>

        {/* Seat Distribution Table */}
        <section>
          <h2 className="text-2xl font-bold text-gray-900 mb-5">Program-wise Intake &amp; Category Distribution</h2>
          <div className="bg-white rounded-2xl shadow-lg overflow-x-auto border border-gray-100">
            <table className="w-full min-w-[600px]">
              <thead>
                <tr className="bg-gradient-to-r from-brand-blue to-brand-purple text-white">
                  <th className="px-6 py-4 text-left font-semibold">Degree Program</th>
                  <th className="px-6 py-4 text-center font-semibold">Total Intake</th>
                  <th className="px-6 py-4 text-center font-semibold">A-Category (Counseling)</th>
                  <th className="px-6 py-4 text-center font-semibold">B-Category (Management)</th>
                </tr>
              </thead>
              <tbody>
                {seatIntake.map((row, i) => (
                  <tr key={row.program} className={i % 2 === 0 ? "bg-gray-50" : "bg-white"}>
                    <td className="px-6 py-3.5 font-medium text-gray-800 text-sm">{row.program}</td>
                    <td className="px-6 py-3.5 text-center font-bold text-gray-900">{row.total}</td>
                    <td className="px-6 py-3.5 text-center font-semibold text-brand-blue">{row.catA}</td>
                    <td className="px-6 py-3.5 text-center font-semibold text-brand-purple">{row.catB}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        {/* Documents Required */}
        <section>
          <div className="flex items-center gap-3 mb-5">
            <FileText className="text-brand-blue" size={24} />
            <h2 className="text-2xl font-bold text-gray-900">Documents Required at Admission</h2>
          </div>
          <div className="bg-white rounded-2xl shadow-lg overflow-x-auto border border-gray-100">
            <table className="w-full min-w-[600px]">
              <thead>
                <tr className="bg-gray-900 text-white">
                  <th className="px-6 py-4 text-left font-semibold">S.No</th>
                  <th className="px-6 py-4 text-left font-semibold">Name of the Document</th>
                  <th className="px-6 py-4 text-center font-semibold">A.P &amp; T.S Students</th>
                  <th className="px-6 py-4 text-center font-semibold">National Students</th>
                </tr>
              </thead>
              <tbody>
                {documentsRequired.map((doc, i) => (
                  <tr key={doc.sno} className={i % 2 === 0 ? "bg-gray-50" : "bg-white"}>
                    <td className="px-6 py-3 text-gray-500 text-sm">{doc.sno}</td>
                    <td className="px-6 py-3 font-medium text-gray-800 text-sm">{doc.name}</td>
                    <td className="px-6 py-3 text-center">
                      <span className={`px-2.5 py-0.5 rounded-full text-xs font-bold ${doc.apTs === "YES" ? "bg-green-100 text-green-700" : "bg-gray-200 text-gray-600"}`}>
                        {doc.apTs}
                      </span>
                    </td>
                    <td className="px-6 py-3 text-center">
                      <span className={`px-2.5 py-0.5 rounded-full text-xs font-bold ${doc.national === "YES" ? "bg-green-100 text-green-700" : "bg-gray-200 text-gray-600"}`}>
                        {doc.national}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        {/* Enquiry CTA */}
        <section className="bg-gradient-to-r from-[#1a2b4c] to-brand-blue rounded-3xl p-8 md:p-10 text-white flex flex-col md:flex-row items-center justify-between gap-6">
          <div>
            <h3 className="text-2xl font-bold mb-2">Need Admission Assistance?</h3>
            <p className="text-white/80 text-sm">
              Call Admission Enquiry: <strong>+91 9985311103</strong> &bull; Email: <strong>nnrgadmission@nnrg.edu.in</strong>
            </p>
          </div>
          <Link
            href="/contact"
            className="px-6 py-3 bg-white text-brand-blue rounded-xl font-bold text-sm hover:bg-blue-50 transition-colors flex-shrink-0"
          >
            Contact Admissions
          </Link>
        </section>
      </div>
    </div>
  );
}
