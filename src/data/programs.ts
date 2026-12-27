export interface Department {
  slug: string;
  name: string;
  shortName: string;
  school: 'engineering' | 'pharmacy' | 'management';
  intake: number;
  established: number;
  description: string;
  hodName: string;
  hodQualification: string;
  hodDesignation?: string;
  hodExperience?: string;
  hodEmail?: string;
  hodPhoto?: string;
  jntuhId?: string;
  aicteId?: string;
  institutionId?: string;
  fdpCount?: number;
  journalCount?: number;
  conferenceCount?: number;
  vision: string;
  mission: string[];
  color: string;
  icon: string;
  officialUrl?: string;
}

export const departments: Department[] = [
  {
    slug: 'cse',
    name: 'Computer Science and Engineering',
    shortName: 'CSE',
    school: 'engineering',
    intake: 420,
    established: 2009,
    description:
      'The Department of Computer Science and Engineering at NNRG was established in 2009 and offers a 4-year B.Tech program with an intake of 420 students (294 A-Category, 126 B-Category). Equipped with advanced computing centers and experienced faculty, the department prepares students in software engineering, cloud computing, cybersecurity, and data analytics.',
    hodName: 'Dr. K. Rameshwaraiah',
    hodQualification: 'B.Tech(CSE), M.S(CSE), Ph.D(U.K)',
    hodDesignation: 'HOD & Professor',
    hodExperience: '21 Years',
    hodEmail: 'hod.cse@nnrg.edu.in',
    hodPhoto: '/images/nnrg/hod-cse.jpg',
    vision:
      'To be a center of excellence in Computer Science and Engineering education, research, and innovation that produces globally competent professionals.',
    mission: [
      'To provide quality education in Computer Science and Engineering with emphasis on practical knowledge.',
      'To encourage research and development activities among faculty and students.',
      'To establish industry-academia collaboration for enhanced learning.',
      'To develop ethical and socially responsible professionals.',
    ],
    color: 'from-blue-500 to-indigo-600',
    icon: '💻',
    officialUrl: 'https://nnrg.edu.in/computer-science-and-engineering.php',
  },
  {
    slug: 'cse-aiml',
    name: 'CSE (Artificial Intelligence & Machine Learning)',
    shortName: 'CSE (AI&ML)',
    school: 'engineering',
    intake: 240,
    established: 2020,
    description:
      'The Department of CSE (Artificial Intelligence & Machine Learning) offers a 4-year B.Tech program with an intake of 240 students (168 A-Category, 72 B-Category). Students gain deep expertise in artificial intelligence, machine learning, deep learning, NLP, computer vision, and information security.',
    hodName: 'Dr. G. Sravan Kumar',
    hodQualification: 'B.Tech(CSE), M.Tech(CSE), Ph.D(CSE)',
    hodDesignation: 'HOD & Professor',
    hodExperience: '21 Years',
    hodEmail: 'hod.csm@nnrg.edu.in',
    hodPhoto: '/images/nnrg/hod-aiml.png',
    vision:
      'To emerge as a premier department in AI & Machine Learning education, producing innovators who can leverage AI for societal benefit.',
    mission: [
      'To impart quality education in AI and Machine Learning with hands-on experience.',
      'To promote research in emerging areas of AI, Deep Learning, and NLP.',
      'To foster innovation and entrepreneurship through AI-driven solutions.',
      'To build strong industry connections for internships and placements.',
    ],
    color: 'from-purple-500 to-pink-600',
    icon: '🤖',
    officialUrl: 'https://nnrg.edu.in/artificial-intelligence-and-machine-learning.php',
  },
  {
    slug: 'cse-ds',
    name: 'CSE (Data Science)',
    shortName: 'CSE (DS)',
    school: 'engineering',
    intake: 180,
    established: 2021,
    description:
      'The Department of CSE (Data Science) at NNRG offers a 4-year B.Tech program with an intake of 180 students (126 A-Category, 54 B-Category). The curriculum covers statistics, machine learning, big data analytics, cloud computing, and data visualization using Python, R, Hadoop, and TensorFlow.',
    hodName: 'Dr. V. Indrani',
    hodQualification: 'B.Tech(CSE), M.Tech(CSE), Ph.D(CSE)',
    hodDesignation: 'HOD & Associate Professor',
    hodExperience: '19 Years',
    hodEmail: 'hod.csd@nnrg.edu.in',
    hodPhoto: '/images/nnrg/hod-ds.jpg',
    jntuhId: '23150331-102456',
    aicteId: '1-470793473',
    institutionId: '24F5-1843',
    fdpCount: 10,
    journalCount: 9,
    conferenceCount: 2,
    vision:
      'To be a leading department in Data Science education, empowering students to transform data into actionable insights.',
    mission: [
      'To provide comprehensive education in Data Science with emphasis on real-world applications.',
      'To encourage data-driven research and innovation.',
      'To collaborate with industry partners for practical learning experiences.',
      'To develop data scientists with strong analytical and ethical foundations.',
    ],
    color: 'from-cyan-500 to-blue-600',
    icon: '📊',
    officialUrl: 'https://nnrg.edu.in/data-science.php',
  },
  {
    slug: 'ece',
    name: 'Electronics and Communication Engineering',
    shortName: 'ECE',
    school: 'engineering',
    intake: 180,
    established: 2009,
    description:
      'The Department of Electronics and Communication Engineering offers B.Tech (180 intake: 126 A-Category, 54 B-Category) and M.Tech in Embedded Systems & VLSI (18 intake). The department covers VLSI design, embedded systems, signal processing, communication networks, and IoT with modern laboratories.',
    hodName: 'Dr. Ravi Bolimera',
    hodQualification: 'M.Tech., Ph.D. (NIT Warangal)',
    hodDesignation: 'HOD & Professor',
    hodEmail: 'hod.ece@nnrg.edu.in',
    hodPhoto: '/images/nnrg/hod-ece.jpg',
    vision:
      'To be a nationally recognized department producing competent engineers in Electronics and Communication.',
    mission: [
      'To provide quality education with state-of-the-art laboratory facilities.',
      'To promote research and innovation in electronics and communication technologies.',
      'To establish strong industry partnerships for student development.',
      'To inculcate professional ethics and lifelong learning skills.',
    ],
    color: 'from-green-500 to-emerald-600',
    icon: '📡',
    officialUrl: 'https://nnrg.edu.in/electronics-and-communication-engineering.php',
  },
  {
    slug: 'mechanical',
    name: 'Mechanical Engineering',
    shortName: 'ME',
    school: 'engineering',
    intake: 60,
    established: 2009,
    description:
      'The Mechanical Engineering department provides comprehensive education in design, manufacturing, thermal sciences, and industrial engineering. Students gain practical experience through well-equipped workshops, CAD/CAM labs, industry visits, and project work.',
    hodName: 'Dr. G. Janardhana Raju',
    hodQualification: 'M.Tech, Ph.D. (JNTUH)',
    hodDesignation: 'Dean - School of Engineering & HOD (ME)',
    hodExperience: '27 Years',
    hodEmail: 'deansoe@nnrg.edu.in',
    hodPhoto: '/images/nnrg/hod-mech.jpg',
    vision:
      'To develop globally competitive mechanical engineers with strong design, analysis, and manufacturing capabilities.',
    mission: [
      'To provide quality mechanical engineering education with practical exposure.',
      'To encourage research and development in emerging mechanical technologies.',
      'To promote industry-academia collaboration.',
      'To develop responsible engineers committed to sustainable development.',
    ],
    color: 'from-orange-500 to-red-600',
    icon: '⚙️',
    officialUrl: 'https://nnrg.edu.in/mechanical-engineering.php',
  },
  {
    slug: 'civil',
    name: 'Civil Engineering',
    shortName: 'CE',
    school: 'engineering',
    intake: 30,
    established: 2009,
    description:
      'The Civil Engineering department offers a 4-year B.Tech program with an intake of 30 students (21 A-Category, 9 B-Category), covering structural engineering, geotechnical engineering, transportation, water resources, and materials and concrete technology.',
    hodName: 'Mr. S. Hemanth Sai',
    hodQualification: 'M.Tech, (Ph.D)',
    hodDesignation: 'Head of Department',
    hodExperience: '10 Years',
    hodEmail: 'hod.civil@nnrg.edu.in',
    hodPhoto: '/images/nnrg/hod-civil.jpg',
    vision:
      'To produce competent civil engineers who contribute to sustainable infrastructure development.',
    mission: [
      'To impart quality education in civil engineering with focus on sustainability.',
      'To promote research in infrastructure and environmental engineering.',
      'To develop industry-ready professionals through practical training.',
      'To foster ethical practices in civil engineering.',
    ],
    color: 'from-yellow-500 to-orange-600',
    icon: '🏗️',
    officialUrl: 'https://nnrg.edu.in/civil-engineering.php',
  },
  {
    slug: 'eee',
    name: 'Electrical and Electronics Engineering',
    shortName: 'EEE',
    school: 'engineering',
    intake: 60,
    established: 2009,
    description:
      'The EEE department offers education in power systems, electrical machines, control systems, power electronics, soft computing, and renewable energy. Students are prepared for careers in the power sector, electronics industry, and research.',
    hodName: 'Dr. P. Ramesh',
    hodQualification: 'M.Tech, Ph.D.',
    hodDesignation: 'HOD & Professor',
    hodExperience: '14 Years',
    hodEmail: 'hod.eee@nnrg.edu.in',
    hodPhoto: '/images/nnrg/hod-eee.jpg',
    vision:
      'To be a center of excellence in Electrical and Electronics Engineering, producing competent professionals for the power and electronics sectors.',
    mission: [
      'To provide quality education with modern laboratory facilities.',
      'To encourage research in renewable energy and smart grid technologies.',
      'To promote industry interaction for student development.',
      'To develop ethically responsible electrical engineers.',
    ],
    color: 'from-amber-500 to-yellow-600',
    icon: '⚡',
    officialUrl: 'https://nnrg.edu.in/electrical-and-electronics-engineering.php',
  },
  {
    slug: 'it',
    name: 'Information Technology',
    shortName: 'IT',
    school: 'engineering',
    intake: 60,
    established: 2009,
    description:
      'The IT department focuses on software development, web technologies, networking, cybersecurity, and cloud computing, equipping students with strong foundations in information systems management and modern software engineering.',
    hodName: 'Department of IT',
    hodQualification: 'JNTUH & AICTE Approved',
    vision:
      'To produce IT professionals who are innovative, adaptable, and ready to meet global technological challenges.',
    mission: [
      'To provide quality IT education with emphasis on practical skills.',
      'To promote research in emerging IT domains.',
      'To foster industry partnerships for real-world learning.',
      'To develop ethical IT professionals with leadership skills.',
    ],
    color: 'from-teal-500 to-cyan-600',
    icon: '🌐',
  },
  {
    slug: 'hs',
    name: 'Humanities & Sciences',
    shortName: 'H&S',
    school: 'engineering',
    intake: 0,
    established: 2009,
    description:
      'The Department of Humanities and Sciences provides the foundational courses in Mathematics, Physics, Chemistry, English, and Management for all first-year engineering programs, building strong analytical and communication fundamentals.',
    hodName: 'Dr. E. Chandra Shekar',
    hodQualification: 'M.Sc., Ph.D',
    hodDesignation: 'HOD & Professor',
    hodExperience: '23 Years',
    hodEmail: 'hod.hs@nnrg.edu.in',
    hodPhoto: '/images/nnrg/hod-hs.jpg',
    vision:
      'To provide strong foundational education that supports engineering learning and personal development.',
    mission: [
      'To deliver quality education in basic sciences and humanities.',
      'To support engineering departments with strong foundational courses.',
      'To promote communication skills and professional development.',
      'To encourage scientific temper and analytical thinking.',
    ],
    color: 'from-rose-500 to-pink-600',
    icon: '📚',
    officialUrl: 'https://nnrg.edu.in/humanities-and-sciences.php',
  },
  {
    slug: 'pharmacy',
    name: 'School of Pharmacy (B.Pharm & M.Pharm)',
    shortName: 'Pharmacy',
    school: 'pharmacy',
    intake: 100,
    established: 2009,
    description:
      'The School of Pharmacy at NNRG offers PCI-approved and NBA-accredited B.Pharmacy (100 intake: 70 A-Category, 30 B-Category) and M.Pharmacy in Pharmaceutics (15 intake) and Pharmaceutical Analysis (15 intake), affiliated to JNTUH.',
    hodName: 'Prof. Krishna Mohan Chinnala',
    hodQualification: 'B.Pharm, M.Pharm, Ph.D, M.Sc',
    hodDesignation: 'Dean - School of Pharmacy',
    hodExperience: '25 Years',
    hodPhoto: '/images/nnrg/dean-sop.jpg',
    vision:
      'To be a premier institution in pharmaceutical education, producing competent pharmacists who contribute to healthcare.',
    mission: [
      'To provide quality pharmaceutical education with state-of-the-art facilities.',
      'To promote research in drug discovery and pharmaceutical sciences.',
      'To develop ethically responsible pharmacists.',
      'To foster industry collaboration for practical training.',
    ],
    color: 'from-green-500 to-teal-600',
    icon: '💊',
    officialUrl: 'https://nnrg.edu.in/school-of-pharmacy.php',
  },
  {
    slug: 'mba',
    name: 'School of Management Sciences (MBA)',
    shortName: 'MBA',
    school: 'management',
    intake: 60,
    established: 2009,
    description:
      'The School of Management Sciences offers a 2-year JNTUH-affiliated MBA program with an intake of 60 students (42 A-Category, 18 B-Category), covering Finance, Marketing, Human Resources, Operations, and Business Analytics.',
    hodName: 'Dr. T. Ravindra Reddy',
    hodQualification: 'M.B.A., Ph.D.',
    hodDesignation: 'Dean - School of Management Sciences',
    hodExperience: '27 Years',
    hodEmail: 'rreddymba@rediffmail.com',
    hodPhoto: '/images/nnrg/hod-mba.jpg',
    vision:
      'To develop ethical and socially responsible business leaders who contribute to organizational and national development.',
    mission: [
      'To provide quality management education with global perspective.',
      'To promote research in management and business studies.',
      'To build strong industry-academia linkages.',
      'To develop leadership, entrepreneurship, and communication skills.',
    ],
    color: 'from-indigo-500 to-purple-600',
    icon: '🎯',
    officialUrl: 'https://nnrg.edu.in/school-of-management-sciences.php',
  },
];

export function getDeptBySlug(slug: string): Department | undefined {
  return departments.find((d) => d.slug === slug);
}

export function getDeptsBySchool(school: string): Department[] {
  return departments.filter((d) => d.school === school);
}

export const deptSections = [
  { label: 'About Department', slug: 'about' },
  { label: 'Vision & Mission', slug: 'vision-mission' },
  { label: 'POs & PSOs', slug: 'pos-psos' },
  { label: 'Board of Studies', slug: 'board-of-studies' },
  { label: 'Course Structure', slug: 'course-structure' },
  { label: 'Course Outcomes', slug: 'course-outcomes' },
  { label: 'HOD Profile', slug: 'hod-profile' },
  { label: 'Department Faculty', slug: 'faculty' },
  { label: 'Department Labs', slug: 'labs' },
  { label: 'Department Activities', slug: 'activities' },
  { label: 'Faculty Achievements', slug: 'faculty-achievements' },
  { label: 'Student Achievements', slug: 'student-achievements' },
  { label: 'Feedback', slug: 'feedback' },
];
