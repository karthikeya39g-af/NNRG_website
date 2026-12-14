import "./globals.css";
import type { Metadata, Viewport } from "next";
import Navbar from "@/components/Navbar";
import ChatWidget from "@/components/chatbot";

export const viewport: Viewport = {
  themeColor: "#0a0f1d",
  width: "device-width",
  initialScale: 1,
};

export const metadata: Metadata = {
  title: {
    default: "NNRG Campus Navigator | Department of Data Science",
    template: "%s | NNRG Campus Navigator",
  },
  description:
    "Nalla Narasimha Reddy Group of Institutions (NNRG) — Official Department of Data Science portal. Explore academic programs, faculty, AI computing labs, placements & campus guide.",
  keywords: [
    "NNRG",
    "Nalla Narasimha Reddy",
    "Data Science",
    "AI ML",
    "Campus Navigator",
    "Engineering College Hyderabad",
    "Placements",
    "Autonomous Engineering Institution",
  ],
  authors: [{ name: "NNRG Department of Data Science" }],
  openGraph: {
    title: "NNRG Campus Navigator | Department of Data Science",
    description:
      "Your complete campus guide for Engineering, Pharmacy & Management at Nalla Narasimha Reddy Group of Institutions.",
    url: "https://nnrg.edu.in",
    siteName: "NNRG Campus Navigator",
    locale: "en_US",
    type: "website",
  },
};


export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link
          rel="preconnect"
          href="https://fonts.gstatic.com"
          crossOrigin="anonymous"
        />
        <link
          href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Poppins:wght@600;700;800&display=swap"
          rel="stylesheet"
        />
      </head>

      <body className="relative min-h-screen overflow-x-hidden antialiased">
        {/* Navigation */}
        <Navbar />

        <main className="pt-[89px]">{children}</main>

        {/* Global AI Chat Widget */}
        <ChatWidget />
      </body>
    </html>
  );
}