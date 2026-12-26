"""
sangaylikha/locales/en.py
English strings for sangaylikha.
"""

STRINGS = {
    "app.tagline": "Generates a Markdown tree structure for a project.",
    "default.title": "Directory Structure",
    # Help headers (ALL CAPS — GNU convention)
    "help.quick.usage_header": "BASIC USAGE",
    "help.quick.flags_header": "COMMON FLAGS",
    "help.quick.more_header": "MORE HELP",
    "help.full.description": "Generates a Markdown tree structure for a project.",
    "help.full.options_header": "OPTIONS",
    "help.full.examples_header": "EXAMPLES",
    # Option descriptions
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
    # Context help
    "ctx.flags_used": "Current configuration:",
    # Success and errors
    "success.created": "Created: {path}",
    "error.path_not_found": "Error: path not found: {path}",
    "error.path_not_dir": "Error: not a directory: {path}",
    "error.unknown_option": "Error: unknown option: {option}",
    # Value labels
    "label.enabled": "enabled",
    "label.disabled": "disabled",
    "label.yes": "yes",
    "label.no": "no",
    "label.none": "(none)",
    # Usage line and syntax
    "help.usage_label": "Usage",
    "syntax.options": "OPTIONS",
    "syntax.topic": "TOPIC",
}
