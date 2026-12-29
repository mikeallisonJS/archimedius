import Image from "next/image"
import Link from "next/link"
import { Button } from "@/components/ui/button"
import { cn } from "@/lib/utils"

type SitePage = "home" | "documentation"

const navLinkClass =
  "rounded-sm text-sm font-medium text-foreground/80 transition-colors hover:text-foreground aria-[current=page]:text-blue-300"

export function SiteHeader({ current }: { current: SitePage }) {
  return (
    <header className="sticky top-0 z-40 w-full border-b bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/70">
      <div className="shell flex h-16 items-center justify-between gap-4">
        <Link href="/" className="flex items-center gap-2.5 rounded-sm">
          <Image src="/logo.png" alt="" width={32} height={32} className="rounded" />
          <span className="font-display text-xl font-bold">Archimedius</span>
        </Link>
        <nav aria-label="Main" className="flex items-center gap-4 sm:gap-7">
          <Link href="/#features" className={cn(navLinkClass, "hidden md:inline")}>
            Features
          </Link>
          <Link href="/#how-it-works" className={cn(navLinkClass, "hidden md:inline")}>
            How It Works
          </Link>
          <Link
            href="/documentation"
            aria-current={current === "documentation" ? "page" : undefined}
            aria-label="Documentation"
            className={navLinkClass}
          >
            <span className="sm:hidden">Docs</span>
            <span className="hidden sm:inline">Documentation</span>
          </Link>
          <Button asChild size="sm">
            <Link href="/#download">Download</Link>
          </Button>
        </nav>
      </div>
    </header>
  )
}
