import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";
export const metadata:Metadata={title:"Wonde | Workspace",description:"A school operations portal for learner records, enrollments, attendance coordination, guardians, and announcements."};
export default function RootLayout({children}:Readonly<{children:ReactNode}>){return <html lang="en"><body>{children}</body></html>}
