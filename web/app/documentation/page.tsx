import type { ReactNode } from "react"
import {
  BookOpen,
  FileAudio,
  FileImage,
  FileVideo,
  HelpCircle,
  Info,
  LayoutTemplate,
  Lightbulb,
  type LucideIcon,
  Wrench,
} from "lucide-react"
import { SiteFooter } from "@/components/site-footer"
import { SiteHeader } from "@/components/site-header"
import { TemplatePath } from "@/components/template-path"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { cn } from "@/lib/utils"

type Entry = { title: string; body: ReactNode }
type Placeholder = { name: string; description: string }

const tabs: { value: string; label: string; icon: LucideIcon }[] = [
  { value: "getting-started", label: "Getting Started", icon: Info },
  { value: "templates", label: "Templates", icon: LayoutTemplate },
  { value: "file-types", label: "File Types", icon: FileAudio },
  { value: "tips", label: "Tips & Tricks", icon: Lightbulb },
  { value: "troubleshooting", label: "Troubleshooting", icon: Wrench },
]

const basicSteps: Entry[] = [
  {
    title: "Select Source Directory",
    body: "Click the 'Browse...' button next to 'Source Directory' to select the folder containing your media files.",
  },
  {
    title: "Select Output Directory",
    body: "Click the 'Browse...' button next to 'Output Directory' to select where you want your organized files to be placed.",
  },
  {
    title: "Choose File Types",
    body: "Select which types of media files you want to organize by checking the appropriate boxes in the 'File Type Filters' section.",
  },
  {
    title: "Configure Templates",
    body: "Set up organization templates for each media type using the tabs in the 'Organization Templates' section.",
  },
  {
    title: "Generate Preview",
    body: "Click the 'Analyze' button to see a preview of how your files will be organized.",
  },
  {
    title: "Start Organization",
    body: "Click 'Copy All' to copy files to the new structure, or 'Move All' to move them.",
  },
]

const interfaceOverview: Entry[] = [
  {
    title: "Source and Output Directories",
    body: "At the top of the window, you can select the source directory (where your files are located) and the output directory (where organized files will be placed).",
  },
  {
    title: "File Type Filters",
    body: "This section allows you to select which types of files to include in the organization process. You can select all files of a type or individual extensions.",
  },
  {
    title: "Organization Templates",
    body: "This section lets you define how files should be organized using placeholders for metadata. Different tabs allow you to set templates for each media type.",
  },
  {
    title: "Preview",
    body: "The central area shows a preview of how your files will be organized, with source and destination paths.",
  },
  {
    title: "Progress",
    body: "The bottom section shows progress information during the organization process.",
  },
]

const commonPlaceholders: Placeholder[] = [
  { name: "{filename}", description: "Original filename without extension" },
  { name: "{extension}", description: "File extension (e.g., mp3, jpg)" },
  { name: "{file_type}", description: "Type of file (audio, video, image, ebook)" },
  { name: "{size}", description: "File size in bytes" },
  { name: "{creation_date}", description: "File creation date (YYYY-MM-DD)" },
  { name: "{creation_year}", description: "Year of file creation (YYYY)" },
  { name: "{creation_month}", description: "Month of file creation (01-12)" },
  { name: "{creation_month_name}", description: "Month name of file creation" },
]

const placeholderGroups: {
  title: string
  description: string
  icon: LucideIcon
  iconClass: string
  placeholders: Placeholder[]
}[] = [
  {
    title: "Audio Placeholders",
    description: "For music and audio files",
    icon: FileAudio,
    iconClass: "text-blue-500",
    placeholders: [
      { name: "{title}", description: "Song title" },
      { name: "{artist}", description: "Artist name" },
      { name: "{album}", description: "Album name" },
      { name: "{year}", description: "Release year" },
      { name: "{genre}", description: "Music genre" },
      { name: "{track}", description: "Track number" },
      { name: "{duration}", description: "Song duration" },
      { name: "{bitrate}", description: "Audio bitrate" },
    ],
  },
  {
    title: "Image Placeholders",
    description: "For photos and images",
    icon: FileImage,
    iconClass: "text-green-500",
    placeholders: [
      { name: "{width}", description: "Image width in pixels" },
      { name: "{height}", description: "Image height in pixels" },
      { name: "{format}", description: "Image format (e.g., JPEG, PNG)" },
      { name: "{camera_make}", description: "Camera manufacturer" },
      { name: "{camera_model}", description: "Camera model" },
      { name: "{date_taken}", description: "Date when the photo was taken" },
    ],
  },
  {
    title: "eBook Placeholders",
    description: "For digital books",
    icon: BookOpen,
    iconClass: "text-amber-500",
    placeholders: [
      { name: "{title}", description: "Book title" },
      { name: "{author}", description: "Author name" },
      { name: "{year}", description: "Publication year" },
      { name: "{genre}", description: "Book genre" },
    ],
  },
]

const exampleTemplates = [
  {
    template: "{file_type}/{artist}/{album}/{filename}",
    description: "Organizes by file type, then artist, then album",
  },
  {
    template: "Music/{year}/{artist} - {title}.{extension}",
    description: "Organizes music by year, then artist-title",
  },
  {
    template: "{file_type}/{creation_year}/{creation_month_name}/{filename}",
    description: "Organizes by file type, year, and month",
  },
  {
    template: "Photos/{creation_year}/{creation_month}/{filename}",
    description: "Organizes photos by year and month number",
  },
  {
    template: "{author}/{title}/{filename}",
    description: "Organizes eBooks by author and title",
  },
]

const fileTypes: {
  title: string
  description: string
  icon: LucideIcon
  iconClass: string
  body: string
  formats: string
}[] = [
  {
    title: "Audio Files",
    description: "Music and sound recordings",
    icon: FileAudio,
    iconClass: "text-blue-500",
    body: "Audio files contain music or other sound recordings. The application can extract metadata such as artist, album, title, and genre.",
    formats: "MP3, FLAC, M4A, AAC, OGG, WAV",
  },
  {
    title: "Video Files",
    description: "Movies and video recordings",
    icon: FileVideo,
    iconClass: "text-red-500",
    body: "Video files contain moving images and usually audio. The application can extract metadata such as title, duration, and creation date.",
    formats: "MP4, MKV, AVI, MOV, WMV",
  },
  {
    title: "Image Files",
    description: "Photos and pictures",
    icon: FileImage,
    iconClass: "text-green-500",
    body: "Image files contain still pictures. The application can extract metadata such as dimensions, camera information, and date taken.",
    formats: "JPG/JPEG, PNG, GIF, BMP, TIFF",
  },
  {
    title: "eBook Files",
    description: "Digital books",
    icon: BookOpen,
    iconClass: "text-amber-500",
    body: "eBook files contain digital books. The application can extract metadata such as title, author, and publication date.",
    formats: "PDF, EPUB, MOBI, AZW",
  },
]

const tips: Entry[] = [
  {
    title: "Preview Before Organizing",
    body: "Always use the 'Analyze' button to preview how your files will be organized before starting the actual organization process.",
  },
  {
    title: "Backup Your Files",
    body: "When first using the application, use the 'Copy All' option instead of 'Move All' to ensure your original files remain intact until you're confident with the results.",
  },
  {
    title: "Customize Templates",
    body: "Different media types have different metadata. Use the tabs in the 'Organization Templates' section to set appropriate templates for each type.",
  },
  {
    title: "Use the Placeholders Help",
    body: "Click the 'Placeholders Help' button in the templates section to see all available placeholders and examples.",
  },
  {
    title: "Save Your Settings",
    body: "Your settings are automatically saved, but you can manually save them using Settings > Save Settings if you've made changes you want to keep.",
  },
  {
    title: "Check the Logs",
    body: "If something doesn't work as expected, check the logs (View > Show Logs) for more detailed information about what happened.",
  },
  {
    title: "Organize by Date",
    body: (
      <>
        For photos and videos, organizing by creation date (e.g.,{" "}
        <TemplatePath template="{creation_year}/{creation_month_name}" />) is often a good approach.
      </>
    ),
  },
  {
    title: "Organize Music by Metadata",
    body: (
      <>
        For music files, organizing by artist and album (e.g., <TemplatePath template="{artist}/{album}" />) helps keep
        your collection well-structured.
      </>
    ),
  },
]

const troubleshooting: Entry[] = [
  {
    title: "No Files Found",
    body: "If no files are found in the source directory, check that you've selected the correct directory and that you've enabled the appropriate file types in the 'File Type Filters' section.",
  },
  {
    title: "Missing Metadata",
    body: "If metadata is missing (shown as 'Unknown' in the organized path), the file may not contain that metadata. Try using different placeholders in your template.",
  },
  {
    title: "Organization Process is Slow",
    body: "Processing large numbers of files, especially video files, can take time. Be patient, and check the progress indicator at the bottom of the window.",
  },
  {
    title: "Application Freezes",
    body: "If the application appears to freeze during organization, it may be processing a large file. Check the logs (View > Show Logs) for more information.",
  },
  {
    title: "Destination Path Already Exists",
    body: "If a file with the same name already exists at the destination, the application will append a number to the filename to avoid overwriting.",
  },
  {
    title: "Permission Errors",
    body: "If you encounter permission errors, make sure you have the necessary permissions to read from the source directory and write to the output directory.",
  },
  {
    title: "Metadata Not Extracted Correctly",
    body: "Some files may have incomplete or incorrect metadata. You can use tools like MP3Tag (for audio) or ExifTool (for images) to fix the metadata before organizing.",
  },
  {
    title: "Templates Not Working",
    body: "Make sure your templates use valid placeholders enclosed in curly braces {}. Check the 'Templates' tab in this help dialog for a list of valid placeholders.",
  },
]

const stackedOnPhoneClass = "max-md:grid-cols-1 max-md:[&_dd]:pb-2"

function SectionIntro({ title, children }: { title: string; children: ReactNode }) {
  return (
    <div className="max-w-[70ch] space-y-3">
      <h2 className="font-display text-2xl font-bold tracking-[-0.02em] md:text-3xl">{title}</h2>
      <p className="text-muted-foreground">{children}</p>
    </div>
  )
}

function PlaceholderList({ placeholders, className }: { placeholders: Placeholder[]; className?: string }) {
  return (
    <dl
      className={cn("grid grid-cols-[max-content_minmax(0,1fr)] items-baseline gap-x-4 gap-y-2.5 text-sm", className)}
    >
      {placeholders.map(({ name, description }) => (
        <div key={name} className="contents">
          <dt>
            <code className="rounded bg-muted px-2 py-1 font-mono text-[0.8125rem]">{name}</code>
          </dt>
          <dd className="text-muted-foreground">{description}</dd>
        </div>
      ))}
    </dl>
  )
}

function EntryList({ entries, icon: Icon, iconClass }: { entries: Entry[]; icon: LucideIcon; iconClass: string }) {
  return (
    <ul className="grid grid-cols-1 gap-x-12 md:grid-cols-2">
      {entries.map(({ title, body }) => (
        <li key={title} className="grid grid-cols-[1.25rem_minmax(0,1fr)] gap-x-3 border-t py-5">
          <Icon className={`mt-0.5 h-5 w-5 ${iconClass}`} aria-hidden="true" />
          <div className="space-y-1.5">
            <h3 className="font-semibold leading-snug">{title}</h3>
            <p className="text-sm text-muted-foreground">{body}</p>
          </div>
        </li>
      ))}
    </ul>
  )
}

export default function DocumentationPage() {
  return (
    <div className="flex min-h-screen flex-col">
      <SiteHeader current="documentation" />

      <main className="shell flex-1 py-10 md:py-14">
        <div className="space-y-3">
          <h1 className="font-display text-4xl font-bold tracking-[-0.02em] md:text-5xl">Documentation</h1>
          <p className="text-lg text-muted-foreground">Comprehensive documentation for the Archimedius application.</p>
        </div>

        <Tabs defaultValue="getting-started" className="mt-8 w-full">
          <div className="-mx-5 overflow-x-auto px-5 sm:mx-0 sm:px-0">
            <TabsList className="w-max justify-start">
              {tabs.map(({ value, label, icon: Icon }) => (
                <TabsTrigger key={value} value={value} className="gap-2 px-3 py-1.5 sm:px-4">
                  <Icon className="h-4 w-4" aria-hidden="true" />
                  {label}
                </TabsTrigger>
              ))}
            </TabsList>
          </div>

          <TabsContent value="getting-started" className="mt-10 space-y-8">
            <SectionIntro title="Getting Started with Archimedius">
              Archimedius helps you organize your media files (audio, video, images, and eBooks) based on their
              metadata. This guide will help you get started with the basic features.
            </SectionIntro>

            <div className="grid grid-cols-1 items-start gap-6 lg:grid-cols-2">
              <Card>
                <CardHeader>
                  <CardTitle>
                    <h3>Basic Steps</h3>
                  </CardTitle>
                  <CardDescription>Follow these steps to organize your media files</CardDescription>
                </CardHeader>
                <CardContent>
                  <ol className="space-y-5">
                    {basicSteps.map(({ title, body }, index) => (
                      <li key={title} className="grid grid-cols-[1.5rem_minmax(0,1fr)] gap-x-2">
                        <span className="font-semibold tabular-nums text-blue-300">{index + 1}.</span>
                        <div className="space-y-1.5">
                          <h4 className="font-semibold">{title}</h4>
                          <p className="text-sm text-muted-foreground">{body}</p>
                        </div>
                      </li>
                    ))}
                  </ol>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle>
                    <h3>Interface Overview</h3>
                  </CardTitle>
                  <CardDescription>Understanding the Archimedius interface</CardDescription>
                </CardHeader>
                <CardContent>
                  <dl className="space-y-5">
                    {interfaceOverview.map(({ title, body }) => (
                      <div key={title} className="space-y-1.5">
                        <dt className="font-semibold">{title}</dt>
                        <dd className="text-sm text-muted-foreground">{body}</dd>
                      </div>
                    ))}
                  </dl>
                </CardContent>
              </Card>
            </div>
          </TabsContent>

          <TabsContent value="templates" className="mt-10 space-y-8">
            <SectionIntro title="Organization Templates">
              Templates determine how your files will be organized. They use placeholders (enclosed in curly braces)
              that will be replaced with actual metadata from your files. For example,{" "}
              <TemplatePath template="{artist}/{album}/{filename}" /> would organize music files by artist, then by
              album.
            </SectionIntro>

            <Card>
              <CardHeader>
                <CardTitle>
                  <h3>Common Placeholders</h3>
                </CardTitle>
                <CardDescription>Placeholders available for all file types</CardDescription>
              </CardHeader>
              <CardContent className="grid grid-cols-1 gap-x-10 gap-y-2.5 md:grid-cols-2">
                <PlaceholderList placeholders={commonPlaceholders.slice(0, 4)} className={stackedOnPhoneClass} />
                <PlaceholderList placeholders={commonPlaceholders.slice(4)} className={stackedOnPhoneClass} />
              </CardContent>
            </Card>

            <div className="grid grid-cols-1 items-start gap-6 md:grid-cols-2">
              {placeholderGroups.map(({ title, description, icon: Icon, iconClass, placeholders }) => (
                <Card key={title}>
                  <CardHeader className="flex flex-row items-center gap-3 space-y-0">
                    <Icon className={`h-5 w-5 shrink-0 ${iconClass}`} aria-hidden="true" />
                    <div className="space-y-1.5">
                      <CardTitle>
                        <h3>{title}</h3>
                      </CardTitle>
                      <CardDescription>{description}</CardDescription>
                    </div>
                  </CardHeader>
                  <CardContent>
                    <PlaceholderList placeholders={placeholders} />
                  </CardContent>
                </Card>
              ))}

              <Card>
                <CardHeader>
                  <CardTitle>
                    <h3>Example Templates</h3>
                  </CardTitle>
                  <CardDescription>Common organization patterns</CardDescription>
                </CardHeader>
                <CardContent>
                  <ul className="space-y-4">
                    {exampleTemplates.map(({ template, description }) => (
                      <li key={template} className="space-y-1.5">
                        <div className="overflow-x-auto whitespace-nowrap rounded bg-muted px-2.5 py-1.5 text-[0.8125rem]">
                          <TemplatePath template={template} />
                        </div>
                        <p className="text-sm text-muted-foreground">{description}</p>
                      </li>
                    ))}
                  </ul>
                </CardContent>
              </Card>
            </div>
          </TabsContent>

          <TabsContent value="file-types" className="mt-10 space-y-8">
            <SectionIntro title="Supported File Types">
              Archimedius supports various file types across different media categories. You can select which file
              types to include in the organization process using the checkboxes in the 'File Type Filters' section.
            </SectionIntro>

            <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
              {fileTypes.map(({ title, description, icon: Icon, iconClass, body, formats }) => (
                <Card key={title} className="flex flex-col">
                  <CardHeader className="flex flex-row items-center gap-3 space-y-0">
                    <Icon className={`h-5 w-5 shrink-0 ${iconClass}`} aria-hidden="true" />
                    <div className="space-y-1.5">
                      <CardTitle>
                        <h3>{title}</h3>
                      </CardTitle>
                      <CardDescription>{description}</CardDescription>
                    </div>
                  </CardHeader>
                  <CardContent className="flex flex-1 flex-col gap-4">
                    <p className="text-sm text-muted-foreground">{body}</p>
                    <div className="mt-auto rounded-md bg-muted px-3 py-2.5 text-sm">
                      <p className="font-medium">Supported formats:</p>
                      <p className="mt-0.5">{formats}</p>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </TabsContent>

          <TabsContent value="tips" className="mt-10 space-y-8">
            <SectionIntro title="Tips & Tricks">
              Here are some helpful tips to get the most out of Archimedius.
            </SectionIntro>
            <EntryList entries={tips} icon={Lightbulb} iconClass="text-yellow-500" />
          </TabsContent>

          <TabsContent value="troubleshooting" className="mt-10 space-y-8">
            <SectionIntro title="Troubleshooting">
              If you encounter issues while using Archimedius, here are solutions to some common problems.
            </SectionIntro>
            <EntryList entries={troubleshooting} icon={HelpCircle} iconClass="text-red-500" />
          </TabsContent>
        </Tabs>
      </main>

      <SiteFooter />
    </div>
  )
}
