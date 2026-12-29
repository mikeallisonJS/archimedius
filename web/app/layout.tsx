import type React from "react"
import { Red_Hat_Display, Red_Hat_Mono, Red_Hat_Text } from "next/font/google"
import "./globals.css"
import { ThemeProvider } from "@/components/theme-provider"

const displayFont = Red_Hat_Display({ subsets: ["latin"], variable: "--font-display" })
const textFont = Red_Hat_Text({ subsets: ["latin"], variable: "--font-text" })
const monoFont = Red_Hat_Mono({ subsets: ["latin"], variable: "--font-mono" })

export const metadata = {
  title: "Archimedius - Intelligent Media File Organizer",
  description: "Organize your media files based on metadata with Archimedius",
}

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode
}>) {
  return (
    <html
      lang="en"
      className={`dark ${displayFont.variable} ${textFont.variable} ${monoFont.variable}`}
      suppressHydrationWarning
    >
      <body className="font-sans antialiased">
        <ThemeProvider attribute="class" defaultTheme="dark" enableSystem={false} disableTransitionOnChange>
          {children}
        </ThemeProvider>
      </body>
    </html>
  )
}
