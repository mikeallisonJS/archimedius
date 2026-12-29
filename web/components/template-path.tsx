const PLACEHOLDER_PATTERN = /(\{[^}]*\})/

export function TemplatePath({ template }: { template: string }) {
  return (
    <code className="font-mono">
      {template.split(PLACEHOLDER_PATTERN).map((part, index) =>
        PLACEHOLDER_PATTERN.test(part) ? (
          <span key={index} className="text-blue-300">
            {part}
          </span>
        ) : (
          part
        ),
      )}
    </code>
  )
}
