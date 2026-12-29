import Link from "next/link"
import Image from "next/image"
import { BookOpen, FileAudio, FileImage, FileVideo } from "lucide-react"
import { Button } from "@/components/ui/button"
import { SiteFooter } from "@/components/site-footer"
import { SiteHeader } from "@/components/site-header"
import { TemplatePath } from "@/components/template-path"
import { siteLinks } from "@/lib/site"

const mediaTypes = [
  {
    icon: FileAudio,
    title: "Audio Files",
    description: "Organize music and audio files by artist, album, genre, and more.",
  },
  {
    icon: FileVideo,
    title: "Video Files",
    description: "Sort videos by title, director, year, resolution, and other metadata.",
  },
  {
    icon: FileImage,
    title: "Image Files",
    description: "Categorize images by date, camera model, location, and more.",
  },
  {
    icon: BookOpen,
    title: "Ebooks",
    description: "Organize ebooks by author, title, genre, publisher, and more.",
  },
]

const steps = [
  {
    title: "Select Directories",
    description: "Choose your source and destination directories for media files.",
  },
  {
    title: "Configure Templates",
    description: "Set up organization templates for each media type.",
  },
  {
    title: "Select File Types",
    description: "Choose which media types to process (audio, video, images, ebooks).",
  },
  {
    title: "Organize",
    description: "Let Archimedius extract metadata and organize your files.",
  },
]

const exampleTemplates = [
  { label: "Audio Template:", template: "Music/{artist}/{album}/{track_number:02d} - {title}" },
  { label: "Video Template:", template: "Videos/{year}/{title}" },
  { label: "Image Template:", template: "Photos/{year}/{month}/{day}/{filename}" },
  { label: "Ebook Template:", template: "Books/{author}/{title}" },
]

const sectionHeadingClass = "font-display text-3xl font-bold tracking-[-0.02em] md:text-4xl"

export default function LandingPage() {
  return (
    <div className="flex min-h-screen flex-col">
      <SiteHeader current="home" />

      <main className="flex-1">
        <section className="w-full overflow-hidden bg-gradient-to-b from-blue-950 to-background pb-8 pt-14 md:pt-20 lg:pb-16">
          <div className="shell grid items-center gap-10 lg:grid-cols-12 lg:gap-8">
            <div className="flex flex-col gap-7 lg:col-span-5">
              <div className="space-y-5">
                <h1 className="font-display text-4xl font-bold tracking-[-0.02em] sm:text-5xl xl:text-6xl xl:leading-[1.05]">
                  Organize Your Media Files <span className="text-blue-400">Intelligently</span>
                </h1>
                <p className="max-w-[34rem] text-lg text-blue-100/75 md:text-xl">
                  Archimedius extracts metadata from your audio, video, images, and ebooks to organize them into a
                  structured directory hierarchy.
                </p>
              </div>
              <div className="flex flex-col gap-3 min-[400px]:flex-row">
                <Button asChild size="lg">
                  <Link href="#download">Download Now</Link>
                </Button>
                <Button asChild variant="outline" size="lg">
                  <Link href="/documentation">View Documentation</Link>
                </Button>
              </div>
            </div>
            <div className="lg:col-span-7">
              <Image
                src="/screenshot.png"
                width={1824}
                height={1880}
                sizes="(min-width: 1024px) 660px, 100vw"
                alt="Archimedius Application Screenshot"
                className="mx-auto h-auto w-full max-w-[40rem] scale-[1.08] lg:max-w-none"
                priority
              />
            </div>
          </div>
        </section>

        <section id="features" className="w-full py-20 md:py-28">
          <div className="shell grid gap-12 lg:grid-cols-12 lg:gap-8">
            <div className="space-y-4 lg:col-span-5">
              <h2 className={sectionHeadingClass}>Powerful Media Organization</h2>
              <p className="max-w-[30rem] text-lg text-muted-foreground">
                Archimedius helps you organize your media files based on their metadata, creating a structured and
                logical file system.
              </p>
            </div>
            <ul className="grid gap-x-10 gap-y-10 sm:grid-cols-2 lg:col-span-7">
              {mediaTypes.map(({ icon: Icon, title, description }) => (
                <li key={title} className="flex gap-4">
                  <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-lg bg-blue-900">
                    <Icon className="h-5 w-5 text-blue-300" aria-hidden="true" />
                  </div>
                  <div className="space-y-1.5">
                    <h3 className="font-display text-lg font-bold">{title}</h3>
                    <p className="text-muted-foreground">{description}</p>
                  </div>
                </li>
              ))}
            </ul>
          </div>
        </section>

        <section id="how-it-works" className="w-full bg-blue-950 py-20 md:py-28">
          <div className="shell">
            <div className="max-w-2xl space-y-4">
              <h2 className={sectionHeadingClass}>Simple Yet Powerful</h2>
              <p className="text-lg text-blue-100/75">
                Archimedius makes organizing your media files straightforward with a few simple steps.
              </p>
            </div>

            <ol className="mt-14 grid gap-y-8 md:grid-cols-2 md:gap-x-8 md:gap-y-12 lg:grid-cols-4 lg:gap-x-0">
              {steps.map((step, index) => (
                <li key={step.title} className="grid grid-cols-[2.5rem_1fr] gap-x-4 lg:block lg:pr-8">
                  <div className="flex flex-col items-center lg:flex-row">
                    <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-full bg-blue-800 font-display text-lg font-bold text-blue-100">
                      {index + 1}
                    </span>
                    {index < steps.length - 1 && (
                      <span
                        aria-hidden="true"
                        className="mt-2 w-px flex-1 bg-blue-700 md:hidden lg:-mr-8 lg:ml-4 lg:mt-0 lg:block lg:h-px lg:w-auto"
                      />
                    )}
                  </div>
                  <div className="space-y-1.5 pb-2 lg:mt-5 lg:pb-0">
                    <h3 className="font-display text-lg font-bold">{step.title}</h3>
                    <p className="text-blue-100/75">{step.description}</p>
                  </div>
                </li>
              ))}
            </ol>

            <div className="mt-16 rounded-xl border border-blue-800/70 bg-background/60 p-6 md:p-8">
              <h3 className="font-display text-lg font-bold">Example Template</h3>
              <dl className="mt-5 grid gap-x-8 gap-y-4 text-sm sm:grid-cols-[max-content_minmax(0,1fr)] sm:gap-y-3">
                {exampleTemplates.map(({ label, template }) => (
                  <div key={label} className="min-w-0 sm:contents">
                    <dt className="mb-1 text-blue-100/75 sm:mb-0">{label}</dt>
                    <dd className="min-w-0 [overflow-wrap:anywhere]">
                      <TemplatePath template={template} />
                    </dd>
                  </div>
                ))}
              </dl>
            </div>
          </div>
        </section>

        <section id="download" className="w-full py-20 md:py-28">
          <div className="shell flex flex-col items-center gap-8 text-center">
            <div className="space-y-4">
              <h2 className={sectionHeadingClass}>Ready to Organize Your Media Collection?</h2>
              <p className="mx-auto max-w-[36rem] text-lg text-muted-foreground">
                Download Archimedius today and start organizing your media files with intelligent metadata extraction.
              </p>
            </div>
            <div className="grid w-full gap-3 sm:w-auto sm:grid-cols-3">
              <Button asChild size="lg">
                <Link href={siteLinks.latestRelease}>Download for Windows</Link>
              </Button>
              <Button asChild variant="outline" size="lg">
                <Link href={siteLinks.latestRelease}>Download for macOS</Link>
              </Button>
              <Button asChild variant="outline" size="lg">
                <Link href={siteLinks.runFromSource}>Download for Linux</Link>
              </Button>
            </div>
            <p className="text-sm text-muted-foreground">
              Installers for Windows and macOS. On Linux, run from source with Python 3.6+.
            </p>
          </div>
        </section>
      </main>

      <SiteFooter />
    </div>
  )
}
