import Image from "next/image"
import Link from "next/link"
import { Github } from "lucide-react"
import { siteLinks } from "@/lib/site"

const footerLinkClass = "rounded-sm text-muted-foreground transition-colors hover:text-foreground"

const footerColumns = [
  {
    title: "Product",
    links: [
      { label: "Features", href: "/#features" },
      { label: "How It Works", href: "/#how-it-works" },
      { label: "Download", href: "/#download" },
      { label: "Changelog", href: siteLinks.releases },
    ],
  },
  {
    title: "Resources",
    links: [
      { label: "Documentation", href: "/documentation" },
      { label: "GitHub Repository", href: siteLinks.repository },
      { label: "Issue Tracker", href: siteLinks.issues },
      { label: "License", href: siteLinks.license },
    ],
  },
]

export function SiteFooter() {
  return (
    <footer className="w-full border-t bg-background py-12 md:py-16">
      <div className="shell">
        <div className="grid gap-10 sm:grid-cols-2 lg:grid-cols-12">
          <div className="space-y-4 sm:col-span-2 lg:col-span-6">
            <Link href="/" className="inline-flex items-center gap-2 rounded-sm">
              <Image src="/logo.png" alt="" width={24} height={24} className="rounded" />
              <span className="font-display text-lg font-bold">Archimedius</span>
            </Link>
            <p className="max-w-sm text-sm text-muted-foreground">
              A cross-platform desktop application for organizing media files based on metadata.
            </p>
            <Link href={siteLinks.repository} className={`inline-flex ${footerLinkClass}`}>
              <Github className="h-5 w-5" aria-hidden="true" />
              <span className="sr-only">GitHub</span>
            </Link>
          </div>
          {footerColumns.map((column) => (
            <nav key={column.title} aria-label={column.title} className="space-y-4 lg:col-span-3">
              <h2 className="text-sm font-semibold">{column.title}</h2>
              <ul className="space-y-3 text-sm">
                {column.links.map((link) => (
                  <li key={link.label}>
                    <Link href={link.href} className={footerLinkClass}>
                      {link.label}
                    </Link>
                  </li>
                ))}
              </ul>
            </nav>
          ))}
        </div>
        <div className="mt-12 flex flex-col gap-2 border-t pt-8 text-xs text-muted-foreground md:flex-row md:items-center md:justify-between">
          <p>&copy; {new Date().getFullYear()} Archimedius. MIT Licensed.</p>
          <p>Built with Python and Tkinter. Logo design by Archimedius Team.</p>
        </div>
      </div>
    </footer>
  )
}
