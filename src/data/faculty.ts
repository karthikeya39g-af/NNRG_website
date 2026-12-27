export interface FacultyMember {
  name: string;
  designation: string;
  qualification: string;
  specialization: string;
  experience: string;
  department: string;
  email?: string;
  phone?: string;
  photo?: string;
}

export const faculty: FacultyMember[] = [
  // CSE
  {
    name: 'Dr. K. Rameshwaraiah',
    designation: 'Professor & Head',
    qualification: 'B.Tech(CSE), M.S(CSE), Ph.D(U.K)',
    specialization: 'Software Engineering',
    experience: '21 Years',
    department: 'cse',
    email: 'hod.cse@nnrg.edu.in',
    photo: '/images/nnrg/hod-cse.jpg',
  },

  // CSE AI&ML
  {
    name: 'Dr. G. Sravan Kumar',
    designation: 'Professor & Head',
    qualification: 'B.Tech(CSE), M.Tech(CSE), Ph.D(CSE)',
    specialization: 'Information Security, AI & Machine Learning',
    experience: '21 Years',
    department: 'cse-aiml',
    email: 'hod.csm@nnrg.edu.in',
    photo: '/images/nnrg/hod-aiml.png',
  },

  // CSE Data Science
  {
    name: 'Dr. V. Indrani',
    designation: 'HOD & Associate Professor',
    qualification: 'B.Tech(CSE), M.Tech(CSE), Ph.D(CSE)',
    specialization: 'Cloud Computing, Data Science',
    experience: '19 Years',
    department: 'cse-ds',
    email: 'hod.csd@nnrg.edu.in',
    photo: '/images/nnrg/hod-ds.jpg',
  },
  {
    name: 'Dr. N. Ravi Shankar',
    designation: 'Professor',
    qualification: 'Ph.D.(C.S.E)',
    specialization: 'Computer Science & Data Science',
    experience: '35 Years',
    department: 'cse-ds',
  },

  // ECE
  {
    name: 'Dr. Ravi Bolimera',
    designation: 'Associate Professor & Head',
    qualification: 'M.Tech., Ph.D. (NIT Warangal)',
    specialization: 'Electronics & Communication Engineering',
    experience: '8+ Years',
    department: 'ece',
    email: 'hod.ece@nnrg.edu.in',
    photo: '/images/nnrg/hod-ece.jpg',
  },

  // Mechanical
  {
    name: 'Dr. G. Janardhana Raju',
    designation: 'Dean - SoE & Head of Department',
    qualification: 'M.Tech, Ph.D. (JNTUH)',
    specialization: 'Industrial Engineering, Mechanical Engineering',
    experience: '27 Years',
    department: 'mechanical',
    email: 'deansoe@nnrg.edu.in',
    photo: '/images/nnrg/hod-mech.jpg',
  },

  // Civil
  {
    name: 'Mr. S. Hemanth Sai',
    designation: 'Assistant Professor & Head',
    qualification: 'B.Tech, M.Tech (Structural Engineering), (Ph.D)',
    specialization: 'Materials and Concrete Technology',
    experience: '10 Years',
    department: 'civil',
    email: 'hod.civil@nnrg.edu.in',
    photo: '/images/nnrg/hod-civil.jpg',
  },

  // EEE
  {
    name: 'Dr. P. Ramesh',
    designation: 'Professor & Head',
    qualification: 'M.Tech, Ph.D.',
    specialization: 'Power Electronics, Soft Computing',
    experience: '14 Years',
    department: 'eee',
    email: 'hod.eee@nnrg.edu.in',
    photo: '/images/nnrg/hod-eee.jpg',
  },

  // H&S
  {
    name: 'Dr. E. Chandra Shekar',
    designation: 'Associate Professor & Head',
    qualification: 'M.Sc., Ph.D.',
    specialization: 'Material Science',
    experience: '23 Years',
    department: 'hs',
    email: 'hod.hs@nnrg.edu.in',
    photo: '/images/nnrg/hod-hs.jpg',
  },

  // Pharmacy
  {
    name: 'Prof. Krishna Mohan Chinnala',
    designation: 'Professor & Dean',
    qualification: 'M.Pharmacy (Pharmacology), Ph.D (Pharmaceutical Sciences)',
    specialization: 'Pharmacology & Pharmaceutical Sciences',
    experience: '25 Years',
    department: 'pharmacy',
    photo: '/images/nnrg/dean-sop.jpg',
  },

  // MBA
  {
    name: 'Dr. T. Ravindra Reddy',
    designation: 'Professor & Dean',
    qualification: 'M.B.A., Ph.D.',
    specialization: 'Marketing & Finance',
    experience: '27 Years',
    department: 'mba',
    email: 'rreddymba@rediffmail.com',
    photo: '/images/nnrg/hod-mba.jpg',
  },
];

export function getFacultyByDepartment(slug: string): FacultyMember[] {
  return faculty.filter((f) => f.department === slug);
}
