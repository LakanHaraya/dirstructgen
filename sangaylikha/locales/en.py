"""
sangaylikha/locales/en.py
English strings for sangaylikha.
"""

STRINGS = {
    "app.tagline": "Smart directory structure layout in Markdown",
    "default.title": "Directory Structure",
    "help.quick.title": "Sangaylikha - Quick Help",
    "help.quick.subtitle": "Simple directory tree generator",
    "help.quick.usage_header": "Basic usage:",
    "help.quick.flags_header": "Common flags:",
    "help.quick.more_header": "More help:",
    "help.full.title": "Sangaylikha - Detailed Help",
    "help.full.description": "Generates a Markdown tree structure for a project.",
    "help.full.options_header": "Options:",
    "help.full.examples_header": "Examples:",
    "opt.path": "Target directory to scan (default: current directory)",
    "opt.output": "Output markdown file (default: DIREKTORYO.md)",
    "opt.ignore": "Additional names/patterns to ignore (space-separated)",
    "opt.include": "Force-include patterns (override all ignores)",
    "opt.title": "Markdown title (default: 'Directory Structure')",
    "opt.no_gitignore": "Disable .gitignore loading",
    "opt.include_output": "Include the output file in the tree",
    "opt.lang": "Interface language (en, fil)",
    "opt.verbose": "Show context help before running",
    "opt.version": "Show version information",
    "opt.help": "Show help message",
    "ctx.title": "Sangaylikha - Context Help",
    "ctx.flags_used": "Flags used:",
    "success.created": "Created: {path}",
    "error.path_not_found": "Error: path not found: {path}",
    "error.path_not_dir": "Error: not a directory: {path}",
    "error.unknown_option": "Unknown option: {option}",
    "label.path": "Path",
    "label.output": "Output",
    "label.ignore": "Ignore patterns",
    "label.title": "Title",
    "label.gitignore": ".gitignore",
    "label.include_output": "Include output",
    "label.enabled": "enabled",
    "label.disabled": "disabled",
    "label.yes": "yes",
    "label.no": "no",
    "label.none": "(none)",
    "version.label": "VERSION",
    "version.python": "Python",
    "version.license": "License",
    # Syntax section (bagong v0.5.0)
    "help.syntax.header": "SYNTAX:",
    "help.syntax.notation": (
        "Notation: "
        "   [...] = optional, "
        "   <...> = required, "
        "   | = alternative, "
        "   ... = repeatable"
    ),
    "syntax.options": "OPTIONS",
    "syntax.topic": "TOPIC",
}
