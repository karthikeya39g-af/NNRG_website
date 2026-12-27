"use client";

import React, { useState } from "react";
import { motion } from "framer-motion";
import { Image as ImageIcon, ExternalLink, X, ChevronLeft, ChevronRight, ZoomIn } from "lucide-react";

const categories = ["All", "Academic", "Technical", "Sports", "Cultural", "Achievements"];

interface GalleryItem {
  title: string;
  category: string;
  year: string;
  image: string;
  desc: string;
}

const galleryItems: GalleryItem[] = [
  // Technical
  { title: "Rapid Prototyping Workshop", category: "Technical", year: "2024", image: "/images/nnrg/gallery/technical_01.jpg", desc: "Hands-on prototyping and hardware innovation session at NNRG." },
  { title: "Ethical Hacking Workshop", category: "Technical", year: "2024", image: "/images/nnrg/gallery/technical_02.jpg", desc: "Cybersecurity and ethical hacking technical training for engineering students." },
  { title: "IBM SkillsBuild Program", category: "Technical", year: "2025", image: "/images/nnrg/gallery/technical_03.jpg", desc: "IBM SkillsBuild AI & Cyber Security training in association with ICT Academy." },
  { title: "QGIS Spatial Computing Workshop", category: "Technical", year: "2025", image: "/images/nnrg/gallery/technical_04.jpg", desc: "Technical workshop on QGIS and geospatial data analysis." },
  { title: "Entrepreneurship & Startup Session", category: "Technical", year: "2024", image: "/images/nnrg/gallery/technical_05.jpeg", desc: "IIC entrepreneurship awareness and startup mentoring program." },
  { title: "UI/UX Design Enrichment Program", category: "Technical", year: "2025", image: "/images/nnrg/gallery/technical_06.jpg", desc: "5-day Student Enrichment Program on UI/UX Design by CSE." },
  { title: "Zscaler Zero Trust Cloud Security", category: "Technical", year: "2025", image: "/images/nnrg/gallery/technical_07.jpeg", desc: "Three-day TechCamp by IIIC & Zscaler through EduSkills Foundation." },
  { title: "Future Flexi Tech Session", category: "Technical", year: "2024", image: "/images/nnrg/gallery/technical_08.jpeg", desc: "Industry-academia technical orientation for emerging engineering domains." },
  { title: "CSIR Research & Innovation", category: "Technical", year: "2024", image: "/images/nnrg/gallery/technical_09.jpeg", desc: "CSIR-sponsored innovation and research collaboration program at NNRG." },

  // Academic & Labs
  { title: "Computer Center — Lab 1", category: "Academic", year: "2025", image: "/images/nnrg/gallery/academic_01.jpg", desc: "Main computing laboratory equipped with high-speed networked workstations." },
  { title: "Computer Center — Lab 2", category: "Academic", year: "2025", image: "/images/nnrg/gallery/academic_02.jpg", desc: "Programming and data structures practical laboratory." },
  { title: "Computer Center — Lab 3", category: "Academic", year: "2025", image: "/images/nnrg/gallery/academic_03.jpg", desc: "Dedicated lab for software engineering, AI, and database systems." },
  { title: "Computer Center — Lab 4", category: "Academic", year: "2025", image: "/images/nnrg/gallery/academic_04.jpg", desc: "Advanced computing facility supporting project development and coding." },
  { title: "Computer Center — Lab 5", category: "Academic", year: "2025", image: "/images/nnrg/gallery/academic_05.jpg", desc: "Modern workstation lab for undergraduate and postgraduate coursework." },
  { title: "Guest Lecture — Civil Engineering", category: "Academic", year: "2024", image: "/images/nnrg/gallery/academic_06.jpeg", desc: "Expert guest lecture on landslide mitigation and geotechnical engineering." },
  { title: "AI & Automation Solutions Talk", category: "Academic", year: "2024", image: "/images/nnrg/gallery/academic_07.png", desc: "Expert talk on Artificial Intelligence and industrial automation." },
  { title: "Beyond Engineering Seminar", category: "Academic", year: "2024", image: "/images/nnrg/gallery/academic_08.jpeg", desc: "Interdisciplinary seminar on career pathways beyond classroom engineering." },
  { title: "Department Research Colloquium", category: "Academic", year: "2024", image: "/images/nnrg/gallery/academic_09.jpeg", desc: "Faculty and student research presentation and academic review." },

  // Sports
  { title: "Kabaddi Championship", category: "Sports", year: "2024", image: "/images/nnrg/gallery/sports_01.jpg", desc: "NNRG students competing in the inter-collegiate Kabaddi tournament." },
  { title: "Kho-Kho Tournament", category: "Sports", year: "2024", image: "/images/nnrg/gallery/sports_02.jpg", desc: "Annual Kho-Kho championship on NNRG campus grounds." },
  { title: "Football Match", category: "Sports", year: "2024", image: "/images/nnrg/gallery/sports_03.jpg", desc: "NNRG football team in action during inter-college sports." },
  { title: "Eenadu Sports Meet", category: "Sports", year: "2024", image: "/images/nnrg/gallery/sports_04.jpg", desc: "NNRG teams participating in Eenadu Champions Trophy." },
  { title: "Sakshi Sports Tournament", category: "Sports", year: "2024", image: "/images/nnrg/gallery/sports_05.jpg", desc: "Students representing NNRG in regional athletics and team sports." },
  { title: "Inter-College Football Cup", category: "Sports", year: "2024", image: "/images/nnrg/gallery/sports_06.jpg", desc: "Competitive inter-collegiate football fixture." },
  { title: "NNRG Cricket Team", category: "Sports", year: "2024", image: "/images/nnrg/gallery/sports_07.jpg", desc: "NNRG cricket squad on the campus cricket ground." },
  { title: "Srinidhi Football Invitational", category: "Sports", year: "2024", image: "/images/nnrg/gallery/sports_08.jpg", desc: "Inter-engineering college football tournament participation." },
  { title: "CVR Cricket Championship", category: "Sports", year: "2024", image: "/images/nnrg/gallery/sports_09.jpg", desc: "NNRG cricket team competing in inter-college tournament." },

  // Cultural & NSS
  { title: "NNRG Alumni Meet 2024-25", category: "Cultural", year: "2025", image: "/images/nnrg/gallery/cultural_01.png", desc: "Annual alumni homecoming connecting graduates and current students." },
  { title: "Alumni Meet 2023-24", category: "Cultural", year: "2024", image: "/images/nnrg/gallery/cultural_02.jpg", desc: "Alumni interaction and cultural gathering at NNRG." },
  { title: "Alumni Tech Talk", category: "Cultural", year: "2024", image: "/images/nnrg/gallery/cultural_03.jpg", desc: "Technology knowledge-sharing session by NNRG alumni." },
  { title: "Alumni Reciprocation Day", category: "Cultural", year: "2024", image: "/images/nnrg/gallery/cultural_04.jpg", desc: "Graduates mentoring juniors on industry expectations." },
  { title: "World Environment Day — NSS", category: "Cultural", year: "2025", image: "/images/nnrg/gallery/cultural_05.png", desc: "Tree plantation and green campus drive by NNRG NSS volunteers." },
  { title: "NSS Blood Donation Camp", category: "Cultural", year: "2025", image: "/images/nnrg/gallery/cultural_06.png", desc: "Community blood donation camp organized by NNRG NSS unit." },
  { title: "Anti-Drug Awareness Programme", category: "Cultural", year: "2025", image: "/images/nnrg/gallery/cultural_07.png", desc: "Student awareness rally and seminar by NNRG NSS." },
  { title: "Voluntary Blood Donation Drive", category: "Cultural", year: "2025", image: "/images/nnrg/gallery/cultural_08.png", desc: "Students and faculty participating in campus blood donation drive." },
  { title: "Road Safety & Helmet Awareness", category: "Cultural", year: "2025", image: "/images/nnrg/gallery/cultural_09.png", desc: "NSS road safety awareness campaign for students." },

  // Achievements
  { title: "MSME-5.0 Idea Hackathon Winners", category: "Achievements", year: "2025", image: "/images/nnrg/banner-hackathon.jpg", desc: "NNRG recognized as Host Institute with winning student hackathon teams." },
  { title: "HR Campus Connect Program", category: "Achievements", year: "2024", image: "/images/nnrg/event-campus-connect.jpg", desc: "Corporate HR leaders engaging with NNRG students for placements." },
  { title: "IIC Rating Certificate", category: "Achievements", year: "2024", image: "/images/nnrg/iic-cert-2023.jpeg", desc: "Ministry of Education's Innovation Cell rating certificate awarded to NNRG." },
  { title: "Campus Placement Achievers", category: "Achievements", year: "2025", image: "/images/nnrg/placement-pranathi.jpg", desc: "NNRG Data Science & Engineering students placed in top companies." },
];

export default function GalleryPage() {
  const [activeCategory, setActiveCategory] = useState("All");
  const [lightboxIndex, setLightboxIndex] = useState<number | null>(null);

  const filtered = activeCategory === "All"
    ? galleryItems
    : galleryItems.filter((item) => item.category === activeCategory);

  const openLightbox = (index: number) => setLightboxIndex(index);
  const closeLightbox = () => setLightboxIndex(null);
  const showPrev = (e: React.MouseEvent) => {
    e.stopPropagation();
    if (lightboxIndex !== null) {
      setLightboxIndex((lightboxIndex - 1 + filtered.length) % filtered.length);
    }
  };
  const showNext = (e: React.MouseEvent) => {
    e.stopPropagation();
    if (lightboxIndex !== null) {
      setLightboxIndex((lightboxIndex + 1) % filtered.length);
    }
  };

  return (
    <div className="min-h-screen bg-[#fafafc]">
      {/* Hero */}
      <section className="relative overflow-hidden bg-gradient-to-br from-[#1a2b4c] via-[#7C3AED]/70 to-[#E53935]/60 py-24 px-6">
        <div className="absolute inset-0 opacity-10" style={{ backgroundImage: "radial-gradient(circle at 2px 2px, #fff 1px, transparent 0)", backgroundSize: "28px 28px" }} />
        <div className="relative max-w-4xl mx-auto text-center">
          <motion.div initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7 }}>
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-white/10 border border-white/20 text-white/90 text-sm font-medium mb-6">
              <ImageIcon size={16} /> Campus Life ({galleryItems.length} Photos)
            </div>
            <h1 className="text-4xl md:text-6xl font-extrabold text-white mb-6">Gallery</h1>
            <p className="text-xl text-white/80 max-w-2xl mx-auto">
              Glimpses of campus life, laboratories, sports, NSS initiatives, and student achievements at NNRG.
            </p>
          </motion.div>
        </div>
      </section>

      {/* Filter Categories */}
      <section className="max-w-6xl mx-auto px-6 py-8">
        <div className="flex flex-wrap gap-3 justify-center">
          {categories.map((cat) => (
            <button
              key={cat}
              onClick={() => {
                setActiveCategory(cat);
                setLightboxIndex(null);
              }}
              className={`px-5 py-2 rounded-full font-medium text-sm transition-all ${
                activeCategory === cat
                  ? "bg-brand-blue text-white shadow-md"
                  : "bg-white text-gray-600 shadow-sm border border-gray-100 hover:border-brand-blue/30 hover:text-brand-blue"
              }`}
            >
              {cat}
            </button>
          ))}
        </div>
      </section>

      {/* Gallery Grid */}
      <section className="max-w-6xl mx-auto px-6 pb-20">
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {filtered.map((item, i) => (
            <motion.div
              key={`${item.image}-${i}`}
              initial={{ opacity: 0, scale: 0.96 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ delay: Math.min(i * 0.03, 0.3) }}
              whileHover={{ y: -4 }}
              onClick={() => openLightbox(i)}
              className="group cursor-pointer bg-white rounded-2xl shadow-md overflow-hidden border border-gray-100 hover:shadow-xl transition-all duration-300 flex flex-col"
            >
              {/* Uniform 16:10 Container */}
              <div className="relative aspect-[16/10] w-full bg-gray-100 overflow-hidden">
                <img
                  src={item.image}
                  alt={item.title}
                  loading="lazy"
                  className="w-full h-full object-cover object-center group-hover:scale-105 transition-transform duration-500"
                />
                <div className="absolute top-3 right-3 px-2.5 py-1 bg-black/55 backdrop-blur-sm rounded-lg text-white text-xs font-medium">
                  {item.year}
                </div>
                <div className="absolute inset-0 bg-black/0 group-hover:bg-black/25 transition-colors flex items-center justify-center">
                  <div className="w-10 h-10 rounded-full bg-white/90 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity shadow-md">
                    <ZoomIn size={18} className="text-gray-800" />
                  </div>
                </div>
              </div>
              {/* Info */}
              <div className="p-4 flex-1 flex flex-col">
                <span className="text-xs font-bold text-brand-blue uppercase tracking-wider">{item.category}</span>
                <h3 className="font-bold text-gray-900 text-sm mt-1 mb-1 line-clamp-1">{item.title}</h3>
                <p className="text-gray-500 text-xs leading-relaxed line-clamp-2">{item.desc}</p>
              </div>
            </motion.div>
          ))}
        </div>

        {/* Official Gallery Link */}
        <div className="mt-12 text-center">
          <a
            href="https://nnrg.edu.in/media-gallery.php"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-2 px-6 py-3 bg-white border border-gray-200 rounded-xl font-semibold text-gray-700 hover:border-brand-blue hover:text-brand-blue transition-colors shadow-sm"
          >
            View Complete Media Gallery on nnrg.edu.in <ExternalLink size={16} />
          </a>
        </div>
      </section>

      {/* Full-Resolution Lightbox Modal */}
      {lightboxIndex !== null && filtered[lightboxIndex] && (
        <div
          onClick={closeLightbox}
          className="fixed inset-0 z-50 bg-black/85 backdrop-blur-sm flex items-center justify-center p-4"
        >
          <button
            onClick={closeLightbox}
            aria-label="Close preview"
            className="absolute top-5 right-5 p-2.5 rounded-full bg-white/10 hover:bg-white/20 text-white transition-colors"
          >
            <X size={24} />
          </button>

          <button
            onClick={showPrev}
            aria-label="Previous image"
            className="absolute left-4 md:left-8 p-3 rounded-full bg-white/10 hover:bg-white/20 text-white transition-colors"
          >
            <ChevronLeft size={24} />
          </button>

          <div
            onClick={(e) => e.stopPropagation()}
            className="max-w-5xl w-full flex flex-col items-center"
          >
            <img
              src={filtered[lightboxIndex].image}
              alt={filtered[lightboxIndex].title}
              className="max-h-[78vh] w-auto max-w-full rounded-2xl object-contain shadow-2xl bg-black/40"
            />
            <div className="mt-4 text-center text-white">
              <span className="text-xs font-bold uppercase tracking-wider text-blue-300">
                {filtered[lightboxIndex].category} &bull; {filtered[lightboxIndex].year}
              </span>
              <h3 className="text-lg font-bold mt-1">{filtered[lightboxIndex].title}</h3>
              <p className="text-sm text-gray-300 mt-1 max-w-2xl">{filtered[lightboxIndex].desc}</p>
            </div>
          </div>

          <button
            onClick={showNext}
            aria-label="Next image"
            className="absolute right-4 md:right-8 p-3 rounded-full bg-white/10 hover:bg-white/20 text-white transition-colors"
          >
            <ChevronRight size={24} />
          </button>
        </div>
      )}
    </div>
  );
}
