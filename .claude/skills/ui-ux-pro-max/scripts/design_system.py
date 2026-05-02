#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Design System Generator - Aggregates search results and applies reasoning
to generate comprehensive design system recommendations.

Usage:
    from design_system import generate_design_system
    result = generate_design_system("SaaS dashboard", "My Project")
    
    # With persistence (Master + Overrides pattern)
    result = generate_design_system("SaaS dashboard", "My Project", persist=True)
    result = generate_design_system("SaaS dashboard", "My Project", persist=True, page="dashboard")
"""

import csv
import json
import os
from datetime import datetime
from pathlib import Path
from core import search, DATA_DIR


# ============ CONFIGURATION ============
REASONING_FILE = "ui-reasoning.csv"

SEARCH_CONFIG = {
    "product": {"max_results": 1},
    "style": {"max_results": 3},
    "color": {"max_results": 2},
    "landing": {"max_results": 2},
    "typography": {"max_results": 2}
}


# ============ DESIGN SYSTEM GENERATOR ============
class DesignSystemGenerator:
    """Generates design system recommendations from aggregated searches."""

    def __init__(self):
        self.reasoning_data = self._load_reasoning()

    def _load_reasoning(self) -> list:
        """Load reasoning rules from CSV."""
        filepath = DATA_DIR / REASONING_FILE
        if not filepath.exists():
            return []
        with open(filepath, 'r', encoding='utf-8') as f:
            return list(csv.DictReader(f))

    def _multi_domain_search(self, query: str, style_priority: list = None) -> dict:
        """Execute searches across multiple domains."""
        results = {}
        for domain, config in SEARCH_CONFIG.items():
            if domain == "style" and style_priority:
                # For style, also search with priority keywords
                priority_query = " ".join(style_priority[:2]) if style_priority else query
                combined_query = f"{query} {priority_query}"
                results[domain] = search(combined_query, domain, config["max_results"])
            else:
                results[domain] = search(query, domain, config["max_results"])
        return results

    def _find_reasoning_rule(self, category: str) -> dict:
        """Find matching reasoning rule for a category."""
        category_lower = category.lower()

        # Try exact match first
        for rule in self.reasoning_data:
            if rule.get("UI_Category", "").lower() == category_lower:
                return rule

        # Try partial match
        for rule in self.reasoning_data:
            ui_cat = rule.get("UI_Category", "").lower()
            if ui_cat in category_lower or category_lower in ui_cat:
                return rule

        # Try keyword match
        for rule in self.reasoning_data:
            ui_cat = rule.get("UI_Category", "").lower()
            keywords = ui_cat.replace("/", " ").replace("-", " ").split()
            if any(kw in category_lower for kw in keywords):
                return rule

        return {}

    def _apply_reasoning(self, category: str, search_results: dict) -> dict:
        """Apply reasoning rules to search results."""
        rule = self._find_reasoning_rule(category)

        if not rule:
            return {
                "pattern": "Hero + Features + CTA",
                "style_priority": ["Minimalism", "Flat Design"],
                "color_mood": "Professional",
                "typography_mood": "Clean",
                "key_effects": "Subtle hover transitions",
                "anti_patterns": "",
                "decision_rules": {},
                "severity": "MEDIUM"
            }

        # Parse decision rules JSON
        decision_rules = {}
        try:
            decision_rules = json.loads(rule.get("Decision_Rules", "{}"))
        except json.JSONDecodeError:
            pass

        return {
            "pattern": rule.get("Recommended_Pattern", ""),
            "style_priority": [s.strip() for s in rule.get("Style_Priority", "").split("+")],
            "color_mood": rule.get("Color_Mood", ""),
            "typography_mood": rule.get("Typography_Mood", ""),
            "key_effects": rule.get("Key_Effects", ""),
            "anti_patterns": rule.get("Anti_Patterns", ""),
            "decision_rules": decision_rules,
            "severity": rule.get("Severity", "MEDIUM")
        }

    def _select_best_match(self, results: list, priority_keywords: list) -> dict:
        """Select best matching result based on priority keywords."""
        if not results:
            return {}

        if not priority_keywords:
            return results[0]

        # First: try exact style name match
        for priority in priority_keywords:
            priority_lower = priority.lower().strip()
            for result in results:
                style_name = result.get("Style Category", "").lower()
                if priority_lower in style_name or style_name in priority_lower:
                    return result

        # Second: score by keyword match in all fields
        scored = []
        for result in results:
            result_str = str(result).lower()
            score = 0
            for kw in priority_keywords:
                kw_lower = kw.lower().strip()
                # Higher score for style name match
                if kw_lower in result.get("Style Category", "").lower():
                    score += 10
                # Lower score for keyword field match
                elif kw_lower in result.get("Keywords", "").lower():
                    score += 3
                # Even lower for other field matches
                elif kw_lower in result_str:
                    score += 1
            scored.append((score, result))

        scored.sort(key=lambda x: x[0], reverse=True)
        return scored[0][1] if scored and scored[0][0] > 0 else results[0]

    def _extract_results(self, search_result: dict) -> list:
        """Extract results list from search result dict."""
        return search_result.get("results", [])

    def generate(self, query: str, project_name: str = None) -> dict:
        """Generate complete design system recommendation."""
        # Step 1: First search product to get category
        product_result = search(query, "product", 1)
        product_results = product_result.get("results", [])
        category = "General"
        if product_results:
            category = product_results[0].get("Product Type", "General")

        # Step 2: Get reasoning rules for this category
        reasoning = self._apply_reasoning(category, {})
        style_priority = reasoning.get("style_priority", [])

        # Step 3: Multi-domain search with style priority hints
        search_results = self._multi_domain_search(query, style_priority)
        search_results["product"] = product_result  # Reuse product search

        # Step 4: Select best matches from each domain using priority
        style_results = self._extract_results(search_results.get("style", {}))
        color_results = self._extract_results(search_results.get("color", {}))
        typography_results = self._extract_results(search_results.get("typography", {}))
        landing_results = self._extract_results(search_results.get("landing", {}))

        best_style = self._select_best_match(style_results, reasoning.get("style_priority", []))
        best_color = color_results[0] if color_results else {}
        best_typography = typography_results[0] if typography_results else {}
        best_landing = landing_results[0] if landing_results else {}

        # Step 5: Build final recommendation
        # Combine effects from both reasoning and style search
        style_effects = best_style.get("Effects & Animation", "")
        reasoning_effects = reasoning.get("key_effects", "")
        combined_effects = style_effects if style_effects else reasoning_effects

        return {
            "project_name": project_name or query.upper(),
            "category": category,
            "pattern": {
                "name": best_landing.get("Pattern Name", reasoning.get("pattern", "Hero + Features + CTA")),
                "sections": best_landing.get("Section Order", "Hero > Features > CTA"),
                "cta_placement": best_landing.get("Primary CTA Placement", "Above fold"),
                "color_strategy": best_landing.get("Color Strategy", ""),
                "conversion": best_landing.get("Conversion Optimization", "")
            },
            "style": {
                "name": best_style.get("Style Category", "Minimalism"),
                "type": best_style.get("Type", "General"),
                "effects": style_effects,
                "keywords": best_style.get("Keywords", ""),
                "best_for": best_style.get("Best For", ""),
                "performance": best_style.get("Performance", ""),
                "accessibility": best_style.get("Accessibility", "")
            },
            "colors": {
                "primary": best_color.get("Primary (Hex)", "#2563EB"),
                "secondary": best_color.get("Secondary (Hex)", "#3B82F6"),
                "cta": best_color.get("CTA (Hex)", "#F97316"),
                "background": best_color.get("Background (Hex)", "#F8FAFC"),
                "text": best_color.get("Text (Hex)", "#1E293B"),
                "notes": best_color.get("Notes", "")
            },
            "typography": {
                "heading": best_typography.get("Heading Font", "Inter"),
                "body": best_typography.get("Body Font", "Inter"),
                "mood": best_typography.get("Mood/Style Keywords", reasoning.get("typography_mood", "")),
                "best_for": best_typography.get("Best For", ""),
                "google_fonts_url": best_typography.get("Google Fonts URL", ""),
                "css_import": best_typography.get("CSS Import", "")
            },
            "key_effects": combined_effects,
            "anti_patterns": reasoning.get("anti_patterns", ""),
            "decision_rules": reasoning.get("decision_rules", {}),
            "severity": reasoning.get("severity", "MEDIUM")
        }

    def generate_multiple(self, query: str, project_name: str = None, n: int = 3) -> list:
        """Generate N alternative design systems, each using a different style."""
        # Shared: category + reasoning
        product_result = search(query, "product", 1)
        product_results = product_result.get("results", [])
        category = product_results[0].get("Product Type", "General") if product_results else "General"
        reasoning = self._apply_reasoning(category, {})

        # Get top-N style matches
        style_query = query + " " + " ".join(reasoning.get("style_priority", [])[:2])
        style_result = search(style_query, "style", max(n + 2, 5))
        style_results = self._extract_results(style_result)

        # Shared: color, typography, landing (same across alternatives)
        color_results   = self._extract_results(search(query, "color", 2))
        typo_results    = self._extract_results(search(query, "typography", 2))
        landing_results = self._extract_results(search(query, "landing", 2))

        best_color    = color_results[0]   if color_results   else {}
        best_typo     = typo_results[0]    if typo_results    else {}
        best_landing  = landing_results[0] if landing_results else {}

        alternatives = []
        for style in style_results[:n]:
            effects = style.get("Effects & Animation", "") or reasoning.get("key_effects", "")
            ds = {
                "project_name": project_name or query.upper(),
                "category": category,
                "rank": len(alternatives) + 1,
                "pattern": {
                    "name":           best_landing.get("Pattern Name", reasoning.get("pattern", "Hero + Features + CTA")),
                    "sections":       best_landing.get("Section Order", "Hero > Features > CTA"),
                    "cta_placement":  best_landing.get("Primary CTA Placement", "Above fold"),
                    "color_strategy": best_landing.get("Color Strategy", ""),
                    "conversion":     best_landing.get("Conversion Optimization", ""),
                },
                "style": {
                    "name":          style.get("Style Category", "Minimalism"),
                    "type":          style.get("Type", "General"),
                    "effects":       style.get("Effects & Animation", ""),
                    "keywords":      style.get("Keywords", ""),
                    "best_for":      style.get("Best For", ""),
                    "performance":   style.get("Performance", ""),
                    "accessibility": style.get("Accessibility", ""),
                },
                "colors": {
                    "primary":    best_color.get("Primary (Hex)", "#2563EB"),
                    "secondary":  best_color.get("Secondary (Hex)", "#3B82F6"),
                    "cta":        best_color.get("CTA (Hex)", "#F97316"),
                    "background": best_color.get("Background (Hex)", "#F8FAFC"),
                    "text":       best_color.get("Text (Hex)", "#1E293B"),
                    "notes":      best_color.get("Notes", ""),
                },
                "typography": {
                    "heading":         best_typo.get("Heading Font", "Inter"),
                    "body":            best_typo.get("Body Font", "Inter"),
                    "mood":            best_typo.get("Mood/Style Keywords", reasoning.get("typography_mood", "")),
                    "best_for":        best_typo.get("Best For", ""),
                    "google_fonts_url":best_typo.get("Google Fonts URL", ""),
                    "css_import":      best_typo.get("CSS Import", ""),
                },
                "key_effects":   effects,
                "anti_patterns": style.get("Do Not Use For", reasoning.get("anti_patterns", "")),
                "decision_rules":reasoning.get("decision_rules", {}),
                "severity":      reasoning.get("severity", "MEDIUM"),
            }
            alternatives.append(ds)

        return alternatives if alternatives else [self.generate(query, project_name)]


# ============ OUTPUT FORMATTERS ============
BOX_WIDTH = 90  # Wider box for more content

def format_ascii_box(design_system: dict) -> str:
    """Format design system as ASCII box with emojis (MCP-style)."""
    project = design_system.get("project_name", "PROJECT")
    pattern = design_system.get("pattern", {})
    style = design_system.get("style", {})
    colors = design_system.get("colors", {})
    typography = design_system.get("typography", {})
    effects = design_system.get("key_effects", "")
    anti_patterns = design_system.get("anti_patterns", "")

    def wrap_text(text: str, prefix: str, width: int) -> list:
        """Wrap long text into multiple lines."""
        if not text:
            return []
        words = text.split()
        lines = []
        current_line = prefix
        for word in words:
            if len(current_line) + len(word) + 1 <= width - 2:
                current_line += (" " if current_line != prefix else "") + word
            else:
                if current_line != prefix:
                    lines.append(current_line)
                current_line = prefix + word
        if current_line != prefix:
            lines.append(current_line)
        return lines

    # Build sections from pattern
    sections = pattern.get("sections", "").split(">")
    sections = [s.strip() for s in sections if s.strip()]

    # Build output lines
    lines = []
    w = BOX_WIDTH - 1

    lines.append("+" + "-" * w + "+")
    lines.append(f"|  TARGET: {project} - RECOMMENDED DESIGN SYSTEM".ljust(BOX_WIDTH) + "|")
    lines.append("+" + "-" * w + "+")
    lines.append("|" + " " * BOX_WIDTH + "|")

    # Pattern section
    lines.append(f"|  PATTERN: {pattern.get('name', '')}".ljust(BOX_WIDTH) + "|")
    if pattern.get('conversion'):
        lines.append(f"|     Conversion: {pattern.get('conversion', '')}".ljust(BOX_WIDTH) + "|")
    if pattern.get('cta_placement'):
        lines.append(f"|     CTA: {pattern.get('cta_placement', '')}".ljust(BOX_WIDTH) + "|")
    lines.append("|     Sections:".ljust(BOX_WIDTH) + "|")
    for i, section in enumerate(sections, 1):
        lines.append(f"|       {i}. {section}".ljust(BOX_WIDTH) + "|")
    lines.append("|" + " " * BOX_WIDTH + "|")

    # Style section
    lines.append(f"|  STYLE: {style.get('name', '')}".ljust(BOX_WIDTH) + "|")
    if style.get("keywords"):
        for line in wrap_text(f"Keywords: {style.get('keywords', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    if style.get("best_for"):
        for line in wrap_text(f"Best For: {style.get('best_for', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    if style.get("performance") or style.get("accessibility"):
        perf_a11y = f"Performance: {style.get('performance', '')} | Accessibility: {style.get('accessibility', '')}"
        lines.append(f"|     {perf_a11y}".ljust(BOX_WIDTH) + "|")
    lines.append("|" + " " * BOX_WIDTH + "|")

    # Colors section
    lines.append("|  COLORS:".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     Primary:    {colors.get('primary', '')}".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     Secondary:  {colors.get('secondary', '')}".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     CTA:        {colors.get('cta', '')}".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     Background: {colors.get('background', '')}".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     Text:       {colors.get('text', '')}".ljust(BOX_WIDTH) + "|")
    if colors.get("notes"):
        for line in wrap_text(f"Notes: {colors.get('notes', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    lines.append("|" + " " * BOX_WIDTH + "|")

    # Typography section
    lines.append(f"|  TYPOGRAPHY: {typography.get('heading', '')} / {typography.get('body', '')}".ljust(BOX_WIDTH) + "|")
    if typography.get("mood"):
        for line in wrap_text(f"Mood: {typography.get('mood', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    if typography.get("best_for"):
        for line in wrap_text(f"Best For: {typography.get('best_for', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    if typography.get("google_fonts_url"):
        lines.append(f"|     Google Fonts: {typography.get('google_fonts_url', '')}".ljust(BOX_WIDTH) + "|")
    if typography.get("css_import"):
        lines.append(f"|     CSS Import: {typography.get('css_import', '')[:70]}...".ljust(BOX_WIDTH) + "|")
    lines.append("|" + " " * BOX_WIDTH + "|")

    # Key Effects section
    if effects:
        lines.append("|  KEY EFFECTS:".ljust(BOX_WIDTH) + "|")
        for line in wrap_text(effects, "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
        lines.append("|" + " " * BOX_WIDTH + "|")

    # Anti-patterns section
    if anti_patterns:
        lines.append("|  AVOID (Anti-patterns):".ljust(BOX_WIDTH) + "|")
        for line in wrap_text(anti_patterns, "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
        lines.append("|" + " " * BOX_WIDTH + "|")

    # Pre-Delivery Checklist section
    lines.append("|  PRE-DELIVERY CHECKLIST:".ljust(BOX_WIDTH) + "|")
    checklist_items = [
        "[ ] No emojis as icons (use SVG: Heroicons/Lucide)",
        "[ ] cursor-pointer on all clickable elements",
        "[ ] Hover states with smooth transitions (150-300ms)",
        "[ ] Light mode: text contrast 4.5:1 minimum",
        "[ ] Focus states visible for keyboard nav",
        "[ ] prefers-reduced-motion respected",
        "[ ] Responsive: 375px, 768px, 1024px, 1440px"
    ]
    for item in checklist_items:
        lines.append(f"|     {item}".ljust(BOX_WIDTH) + "|")
    lines.append("|" + " " * BOX_WIDTH + "|")

    lines.append("+" + "-" * w + "+")

    return "\n".join(lines)


def format_alternatives_ascii(alternatives: list) -> str:
    """Format multiple design system alternatives sequentially."""
    parts = []
    for ds in alternatives:
        rank = ds.get("rank", 1)
        style_name = ds.get("style", {}).get("style", {}) or ds.get("style", {}).get("name", "")
        w = BOX_WIDTH
        parts.append(f"\n{'═' * w}")
        parts.append(f"  OPTION {rank} — {style_name}")
        parts.append(f"{'═' * w}")
        parts.append(format_ascii_box(ds))
    return "\n".join(parts)


def format_markdown(design_system: dict) -> str:
    """Format design system as markdown."""
    project = design_system.get("project_name", "PROJECT")
    pattern = design_system.get("pattern", {})
    style = design_system.get("style", {})
    colors = design_system.get("colors", {})
    typography = design_system.get("typography", {})
    effects = design_system.get("key_effects", "")
    anti_patterns = design_system.get("anti_patterns", "")

    lines = []
    lines.append(f"## Design System: {project}")
    lines.append("")

    # Pattern section
    lines.append("### Pattern")
    lines.append(f"- **Name:** {pattern.get('name', '')}")
    if pattern.get('conversion'):
        lines.append(f"- **Conversion Focus:** {pattern.get('conversion', '')}")
    if pattern.get('cta_placement'):
        lines.append(f"- **CTA Placement:** {pattern.get('cta_placement', '')}")
    if pattern.get('color_strategy'):
        lines.append(f"- **Color Strategy:** {pattern.get('color_strategy', '')}")
    lines.append(f"- **Sections:** {pattern.get('sections', '')}")
    lines.append("")

    # Style section
    lines.append("### Style")
    lines.append(f"- **Name:** {style.get('name', '')}")
    if style.get('keywords'):
        lines.append(f"- **Keywords:** {style.get('keywords', '')}")
    if style.get('best_for'):
        lines.append(f"- **Best For:** {style.get('best_for', '')}")
    if style.get('performance') or style.get('accessibility'):
        lines.append(f"- **Performance:** {style.get('performance', '')} | **Accessibility:** {style.get('accessibility', '')}")
    lines.append("")

    # Colors section
    lines.append("### Colors")
    lines.append(f"| Role | Hex |")
    lines.append(f"|------|-----|")
    lines.append(f"| Primary | {colors.get('primary', '')} |")
    lines.append(f"| Secondary | {colors.get('secondary', '')} |")
    lines.append(f"| CTA | {colors.get('cta', '')} |")
    lines.append(f"| Background | {colors.get('background', '')} |")
    lines.append(f"| Text | {colors.get('text', '')} |")
    if colors.get("notes"):
        lines.append(f"\n*Notes: {colors.get('notes', '')}*")
    lines.append("")

    # Typography section
    lines.append("### Typography")
    lines.append(f"- **Heading:** {typography.get('heading', '')}")
    lines.append(f"- **Body:** {typography.get('body', '')}")
    if typography.get("mood"):
        lines.append(f"- **Mood:** {typography.get('mood', '')}")
    if typography.get("best_for"):
        lines.append(f"- **Best For:** {typography.get('best_for', '')}")
    if typography.get("google_fonts_url"):
        lines.append(f"- **Google Fonts:** {typography.get('google_fonts_url', '')}")
    if typography.get("css_import"):
        lines.append(f"- **CSS Import:**")
        lines.append(f"```css")
        lines.append(f"{typography.get('css_import', '')}")
        lines.append(f"```")
    lines.append("")

    # Key Effects section
    if effects:
        lines.append("### Key Effects")
        lines.append(f"{effects}")
        lines.append("")

    # Anti-patterns section
    if anti_patterns:
        lines.append("### Avoid (Anti-patterns)")
        newline_bullet = '\n- '
        lines.append(f"- {anti_patterns.replace(' + ', newline_bullet)}")
        lines.append("")

    # Pre-Delivery Checklist section
    lines.append("### Pre-Delivery Checklist")
    lines.append("- [ ] No emojis as icons (use SVG: Heroicons/Lucide)")
    lines.append("- [ ] cursor-pointer on all clickable elements")
    lines.append("- [ ] Hover states with smooth transitions (150-300ms)")
    lines.append("- [ ] Light mode: text contrast 4.5:1 minimum")
    lines.append("- [ ] Focus states visible for keyboard nav")
    lines.append("- [ ] prefers-reduced-motion respected")
    lines.append("- [ ] Responsive: 375px, 768px, 1024px, 1440px")
    lines.append("")

    return "\n".join(lines)


# ============ MAIN ENTRY POINT ============
def generate_design_system(query: str, project_name: str = None, output_format: str = "ascii",
                           persist: bool = False, page: str = None, output_dir: str = None,
                           num_alternatives: int = 1) -> str:
    """
    Main entry point for design system generation.

    Args:
        query: Search query (e.g., "SaaS dashboard", "e-commerce luxury")
        project_name: Optional project name for output header
        output_format: "ascii" (default) or "markdown"
        persist: If True, save design system to DESIGN.md in output_dir (first alternative only)
        page: Optional page name for DESIGN-<page>.md override file
        output_dir: Output directory (defaults to cwd)
        num_alternatives: Number of style alternatives to return (default 1)

    Returns:
        Formatted design system string
    """
    generator = DesignSystemGenerator()

    if num_alternatives > 1:
        systems = generator.generate_multiple(query, project_name, num_alternatives)
        if persist:
            persist_design_system(systems[0], page, output_dir, query)
        if output_format == "markdown":
            return "\n\n---\n\n".join(format_markdown(ds) for ds in systems)
        return format_alternatives_ascii(systems)

    design_system = generator.generate(query, project_name)
    if persist:
        persist_design_system(design_system, page, output_dir, query)
    if output_format == "markdown":
        return format_markdown(design_system)
    return format_ascii_box(design_system)


# ============ PERSISTENCE FUNCTIONS ============
def persist_design_system(design_system: dict, page: str = None, output_dir: str = None, page_query: str = None) -> dict:
    """
    Persist design system as DESIGN.md directly in the project root (output_dir).

    Args:
        design_system: The generated design system dictionary
        page: Optional page name — writes a DESIGN-<page>.md override alongside DESIGN.md
        output_dir: Project root directory (defaults to current working directory)
        page_query: Optional query string for intelligent page override generation

    Returns:
        dict with created file paths and status
    """
    base_dir = Path(output_dir) if output_dir else Path.cwd()
    base_dir.mkdir(parents=True, exist_ok=True)

    created_files = []

    # Write DESIGN.md to project root
    design_file = base_dir / "DESIGN.md"
    design_content = format_design_md(design_system)
    with open(design_file, "w", encoding="utf-8") as f:
        f.write(design_content)
    created_files.append(str(design_file))

    # If page is specified, write DESIGN-<page>.md alongside DESIGN.md
    if page:
        page_slug = page.lower().replace(" ", "-")
        page_file = base_dir / f"DESIGN-{page_slug}.md"
        page_content = format_page_override_md(design_system, page, page_query)
        with open(page_file, "w", encoding="utf-8") as f:
            f.write(page_content)
        created_files.append(str(page_file))

    return {
        "status": "success",
        "design_file": str(design_file),
        "created_files": created_files,
    }


def format_design_md(design_system: dict) -> str:
    """
    Format design system as DESIGN.md using the 9-section template standard.

    Derived from analysis of 75 real brand design systems (Apple, Stripe, Figma,
    Tesla, Slack, Nike, Linear, Vercel, Supabase, Notion, etc.).
    Place DESIGN.md directly in project root — it's the single source of truth.
    """
    project = design_system.get("project_name", "PROJECT")
    pattern = design_system.get("pattern", {})
    style = design_system.get("style", {})
    colors = design_system.get("colors", {})
    typography = design_system.get("typography", {})
    effects = design_system.get("key_effects", "")
    anti_patterns = design_system.get("anti_patterns", "")
    category = design_system.get("category", "General")

    primary   = colors.get("primary",    "#2563EB")
    secondary = colors.get("secondary",  "#3B82F6")
    cta       = colors.get("cta",        "#F97316")
    bg        = colors.get("background", "#F8FAFC")
    text_col  = colors.get("text",       "#1E293B")
    heading_font = typography.get("heading", "Inter")
    body_font    = typography.get("body",    "Inter")

    timestamp = datetime.now().strftime("%Y-%m-%d")
    L = []

    def line(s=""): L.append(s)
    def hr(): L.append("---"); L.append("")

    # ── Frontmatter ──────────────────────────────────────────────────────────
    line("---")
    line(f"version: 1.0")
    line(f"project: {project}")
    line(f"created: {timestamp}")
    line(f"category: {category}")
    line("---")
    line("")
    line(f"# Design System — {project}")
    line("")
    line("> Single source of truth. Read this file before writing any component.")
    line("> Rules here are constraints — interpret user requests within this system.")
    line("")
    hr()

    # ── 1. Visual Theme & Atmosphere ─────────────────────────────────────────
    line("## 1. Visual Theme & Atmosphere")
    line("")
    style_name = style.get("name", "Minimalism")
    style_keywords = style.get("keywords", "")
    line(f"{style_name} aesthetic with {style_keywords.lower() if style_keywords else 'clean, purposeful design'}. "
         f"Visual weight concentrated on content — interface elements recede. "
         f"Spacing is generous; whitespace is a first-class design element. "
         f"Motion is functional only — no decorative animation.")
    line("")
    line("**Key Characteristics:**")
    line(f"- **Typography:** {heading_font} for display, {body_font} for body — weight hierarchy drives rhythm")
    line(f"- **Color signal:** {primary} primary on near-white surfaces; color reserved for CTAs and semantic feedback")
    line(f"- **Elevation:** Shadows communicate interaction state, not decoration — flat at rest, lifted on hover/focus")
    line(f"- **Layout:** {pattern.get('name', 'Content-first')} pattern — {pattern.get('sections', 'structured content flow')}")
    line(f"- **Spacing:** 8px base grid; section margins 64–96px; never compress below 16px padding")
    if effects:
        line(f"- **Key effects:** {effects}")
    line("")
    hr()

    # ── 2. Color Palette & Roles ──────────────────────────────────────────────
    line("## 2. Color Palette & Roles")
    line("")
    line("### Primary")
    line(f"- **Brand Primary** (`{primary}`): CTAs, active states, brand signal")
    line(f"- **Brand Secondary** (`{secondary}`): Hover states, secondary actions, links")
    line("")
    line("### Surface")
    line(f"- **Page Background** (`{bg}`): Body background — never pure white")
    line(f"- **Card Surface** (`#FFFFFF`): Elevated panels, modals, inputs")
    line(f"- **Subtle Fill** (`#F1F5F9`): Input backgrounds, subtle section backgrounds")
    line("")
    line("### Text")
    line(f"- **Primary Text** (`{text_col}`): Headings, body copy — near-black, never pure black")
    line(f"- **Secondary Text** (`#64748B`): Labels, captions, metadata")
    line(f"- **Muted Text** (`#94A3B8`): Placeholders, disabled — minimum for readability")
    line("")
    line("### Accent / CTA")
    line(f"- **CTA Accent** (`{cta}`): Primary call-to-action only — used sparingly")
    line("")
    line("### Borders & Dividers")
    line(f"- **Default Border** (`#E2E8F0`): Whisper border — barely-there separation")
    line(f"- **Focus Ring** (`{primary}`): Focus indicator on interactive elements")
    line("")
    line("### Shadows")
    line(f"| Level | Value | Use |")
    line(f"|-------|-------|-----|")
    line(f"| 0 — Flat | No shadow | Base surfaces |")
    line(f"| 1 — Hairline | `border: 1px solid #E2E8F0` | Resting cards, inputs |")
    line(f"| 2 — Soft | `0 4px 12px rgba(0,0,0,0.08)` | Hover cards, dropdowns |")
    line(f"| 3 — Floating | `0 8px 24px rgba(0,0,0,0.12)` | Modals, active drawers |")
    line(f"| 4 — Brand | `0 4px 16px {primary}40` | CTA button only |")
    line("")
    line("### Semantic")
    line("- **Success:** `#16A34A` (green-600)")
    line("- **Warning:** `#D97706` (amber-600)")
    line("- **Error:** `#DC2626` (red-600)")
    line("- **Info:** `#2563EB` (blue-600)")
    line("")
    if colors.get("notes"):
        line(f"**Notes:** {colors['notes']}")
        line("")
    hr()

    # ── 3. Typography Rules ───────────────────────────────────────────────────
    line("## 3. Typography Rules")
    line("")
    line("### Font Family")
    line(f"- **Display / Heading:** `{heading_font}` — fallbacks: `system-ui, sans-serif`")
    line(f"- **Body:** `{body_font}` — fallbacks: `system-ui, sans-serif`")
    line(f"- **Mono:** `JetBrains Mono` — for code, data values, timestamps only")
    if typography.get("google_fonts_url"):
        line(f"- **Google Fonts:** {typography['google_fonts_url']}")
    if typography.get("css_import"):
        line("")
        line("```css")
        line(typography["css_import"])
        line("```")
    line("")
    line("### Hierarchy")
    line("")
    line("| Token | Size | Weight | Line Height | Letter Spacing | Use |")
    line("|-------|------|--------|-------------|----------------|-----|")
    line("| `display-xl` | `clamp(48px,6vw,96px)` | 700 | 0.95 | −0.03em | Hero headline |")
    line("| `display-lg` | `clamp(36px,4vw,64px)` | 600 | 1.0  | −0.02em | Section headline |")
    line("| `heading-xl` | `32px` | 600 | 1.15 | −0.01em | Page title |")
    line("| `heading-lg` | `24px` | 600 | 1.25 | 0 | Card title, modal |")
    line("| `heading-md` | `20px` | 500 | 1.3  | 0 | Subheading |")
    line("| `body-lg`    | `18px` | 400 | 1.6  | 0 | Large body |")
    line("| `body-md`    | `16px` | 400 | 1.65 | 0 | Default body |")
    line("| `body-sm`    | `14px` | 400 | 1.5  | 0 | Labels, secondary |")
    line("| `caption`    | `12px` | 400 | 1.4  | +0.01em | Timestamps, metadata |")
    line("| `overline`   | `11px` | 600 | 1.2  | +0.1em  | Section labels (UPPER) |")
    line("")
    line("### Principles")
    mood = typography.get("mood", "")
    line(f"- **Mood:** {mood}" if mood else "- **Weight:** Thin/light for display at large sizes; medium/semibold for UI text")
    line("- **Tracking:** Negative for display; positive only for OVERLINE/LABEL tokens")
    line("- **Color:** Primary text for body; secondary for labels; never weight <400 on colored backgrounds")
    line("")
    hr()

    # ── 4. Component Stylings ─────────────────────────────────────────────────
    line("## 4. Component Stylings")
    line("")
    line("### Buttons")
    line("")
    line(f"**Primary Button** — Background: `{cta}` | Text: white | Padding: `12px 24px` (min 44px height) | Radius: `8px`")
    line(f"- Shadow: `0 4px 16px {cta}40`")
    line(f"- Hover: `opacity 0.9 + translateY(-1px)` — 200ms ease")
    line(f"- Disabled: `opacity-50 cursor-not-allowed`")
    line("")
    line(f"**Secondary Button** — Background: transparent | Text: `{primary}` | Border: `1.5px solid {primary}` | Radius: `8px`")
    line(f"- Hover: `{primary}0D` fill (5% opacity background)")
    line("")
    line(f"**Ghost / Text Button** — Background: transparent | Text: `#64748B`")
    line(f"- Hover: `#0000000D` fill (3% opacity background)")
    line("")
    line("### Cards")
    line("")
    line(f"**Default Card** — Background: `#FFFFFF` | Border: `1px solid #E2E8F0` | Radius: `12px` | Shadow: Level 2 | Padding: `24px`")
    line(f"- Hover: Shadow → Level 3 + `translateY(-2px)` — 200ms ease")
    line("")
    line(f"**Featured Card** — Border: `1.5px solid {primary}4D` | Background: `{primary}08`")
    line("")
    line("### Inputs")
    line("")
    line(f"- Background: `#FFFFFF` | Border: `1px solid #E2E8F0` | Radius: `8px` | Font: `body-md` (16px min)")
    line(f"- Focus: border → `{primary}` + ring `0 0 0 3px {primary}33`")
    line(f"- Error: border → `#DC2626` + message in red-600 below input")
    line(f"- Label: above input, `body-sm`, `#64748B` — never placeholder-only")
    line("")
    line("### Navigation")
    line("")
    line(f"- Background: `{bg}/90%` + `backdrop-blur-md` (frosted glass) | Height: 64px")
    line(f"- Logo: left | Links: center or right | CTA: right-aligned primary button")
    line(f"- Sticky: yes | Hover: links → `{primary}`")
    line(f"- Mobile: hamburger → full-screen overlay drawer")
    line("")
    hr()

    # ── 5. Layout Principles ──────────────────────────────────────────────────
    line("## 5. Layout Principles")
    line("")
    line("### Spacing System (8px base grid)")
    line("")
    line("| Token | Value | Tailwind | Use |")
    line("|-------|-------|----------|-----|")
    line("| `space-1` | `4px`  | `p-1`  | Tight inline gaps |")
    line("| `space-2` | `8px`  | `p-2`  | Icon gaps |")
    line("| `space-3` | `12px` | `p-3`  | Icon button padding |")
    line("| `space-4` | `16px` | `p-4`  | Standard padding |")
    line("| `space-6` | `24px` | `p-6`  | Card padding |")
    line("| `space-8` | `32px` | `p-8`  | Section padding (mobile) |")
    line("| `space-12`| `48px` | `p-12` | Section margin |")
    line("| `space-16`| `64px` | `p-16` | Hero padding (mobile) |")
    line("| `space-24`| `96px` | `p-24` | Hero padding (desktop) |")
    line("")
    line("### Grid & Container")
    line("")
    line("- **Max content width:** `1280px` (`max-w-7xl`)")
    line("- **Columns:** 12-col desktop → 4-col mobile")
    line("- **Gutters:** `24px`")
    line(f"- **Section rhythm:** 96px desktop / 64px tablet / 48px mobile")
    line(f"- **Pattern:** {pattern.get('name', 'Content-first')} — CTA placement: {pattern.get('cta_placement', 'above fold')}")
    line("")
    line("### Whitespace Philosophy")
    line("")
    line("Content never crowds. Every section breathes — tighten only for data-dense views (tables, dashboards).")
    line("Whitespace is a design element. Restraint is intentional.")
    line("")
    hr()

    # ── 6. Depth & Elevation ──────────────────────────────────────────────────
    line("## 6. Depth & Elevation")
    line("")
    line("| Level | Name | Treatment | Use |")
    line("|-------|------|-----------|-----|")
    line("| 0 | Flat | No shadow | Body background, base surfaces |")
    line("| 1 | Hairline | `border: 1px solid #E2E8F0` | Resting cards, inputs |")
    line("| 2 | Soft | `0 4px 12px rgba(0,0,0,0.08)` | Hover cards, dropdowns |")
    line("| 3 | Floating | `0 8px 24px rgba(0,0,0,0.12)` | Modals, active drawers |")
    line(f"| 4 | Brand | `0 4px 16px {cta}40` | CTA button only |")
    line("")
    line("**Shadow Philosophy:** Shadows communicate elevation, not decoration. Interactive elements lift on hover/focus. "
         "Never stack multiple shadow levels. Flat surfaces stay flat.")
    line("")
    hr()

    # ── 7. Do's and Don'ts ────────────────────────────────────────────────────
    line("## 7. Do's and Don'ts")
    line("")
    line("### Do")
    line("- Use the 8px spacing scale — no arbitrary pixel values")
    line(f"- Keep the CTA (`{cta}`) visually distinct from all surrounding elements")
    line("- Label all form inputs above the field — never placeholder-only")
    line("- Wrap all animations in `@media (prefers-reduced-motion: reduce)`")
    line("- Use `cursor-pointer` on every interactive element")
    line("- Provide hover states with `transition` of 150–300ms")
    line("- Use SVG icons from one library (Heroicons, Lucide, or Phosphor — pick one)")
    line("- Test at 375px / 768px / 1024px / 1440px before delivery")
    line("- Minimum 44×44px touch targets on all interactive elements")
    line("- Show skeleton/spinner for any async operation >100ms")
    line("")
    line("### Don't")
    if anti_patterns:
        for anti in [a.strip() for a in anti_patterns.split("+") if a.strip()]:
            line(f"- ❌ {anti}")
    line("- ❌ Use emojis as UI icons — use SVG icons")
    line("- ❌ Use `#000000` pure black — use near-black (`#0F172A`, `#111827`)")
    line("- ❌ Add neon glows or decorative `text-shadow`")
    line("- ❌ Overlap elements (card over card, text over unscrimmed photography)")
    line("- ❌ Use fake placeholder data or fabricated testimonials")
    line("- ❌ Apply 3-equal-column card grids without a visual hierarchy break")
    line("- ❌ Omit error, loading, or empty states")
    line("- ❌ Mix icon libraries in the same project")
    line("- ❌ Use `transition: all` — specify individual properties only")
    line("- ❌ Disable user zoom (`user-scalable=no` in viewport meta)")
    line("")
    hr()

    # ── 8. Responsive Behavior ────────────────────────────────────────────────
    line("## 8. Responsive Behavior")
    line("")
    line("### Breakpoints")
    line("")
    line("| Name | Min Width | Key Changes |")
    line("|------|-----------|-------------|")
    line("| Mobile | 0 | Single column; hamburger nav; stacked sections; large tap targets |")
    line("| Tablet | 768px | 2-column cards; expanded typography scale; larger padding |")
    line("| Desktop | 1024px | Full layout; 3-column grids; sticky sidebar if applicable |")
    line("| Wide | 1440px | Centered max-width container; no further layout change |")
    line("")
    line("### Touch Targets")
    line("- Minimum: **44×44px** (WCAG 2.5.5 AAA / Apple HIG)")
    line("- Icon buttons: `p-3` minimum (`p-2.5` = 40px is acceptable minimum)")
    line("")
    line("### Collapsing Strategy")
    line("- **Navigation:** Horizontal links → Hamburger → Full-screen overlay drawer")
    line("- **Cards:** 3-column → 2-column → 1-column (never 4-column at any breakpoint)")
    line("- **Typography:** Scale via `clamp()` — no separate mobile type sizes needed")
    line("- **Images:** `object-cover` + defined aspect ratios; `srcset` for retina displays")
    line("")
    hr()

    # ── 9. Agent Prompt Guide ─────────────────────────────────────────────────
    line("## 9. Agent Prompt Guide")
    line("")
    line("### Quick Color Reference")
    line("")
    line("| Role | Hex |")
    line("|------|-----|")
    line(f"| Primary CTA | `{cta}` |")
    line(f"| Brand Primary | `{primary}` |")
    line(f"| Page Background | `{bg}` |")
    line(f"| Card Surface | `#FFFFFF` |")
    line(f"| Primary Text | `{text_col}` |")
    line(f"| Secondary Text | `#64748B` |")
    line(f"| Border | `#E2E8F0` |")
    line(f"| Success | `#16A34A` |")
    line(f"| Error | `#DC2626` |")
    line("")
    line("### Example Component Prompts")
    line("")
    line(f'**Hero:** "{project} hero: Full-viewport height. Typography left-aligned. CTA button uses `{cta}`. '
         f'Background `{bg}`. Headline uses {heading_font} display-xl token."')
    line("")
    line(f'**Card:** "{project} feature card: `#FFFFFF` background, 12px radius, `1px solid #E2E8F0` border. '
         f'Headline {heading_font} heading-lg, body {body_font} body-md. Hover: Level 3 shadow + translateY(-2px) 200ms ease."')
    line("")
    line(f'**Nav:** "{project} sticky nav: `{bg}/90% + backdrop-blur-md`. Logo left. Nav links right. '
         f'Primary CTA button (`{cta}`) right-aligned. Mobile: hamburger → full-screen overlay."')
    line("")
    line("### Iteration Guide")
    line("")
    line("1. Read this file before writing any component — treat every decision as a constraint")
    line("2. If user request conflicts with these rules, apply the rules and note the constraint")
    line("3. Use the Quick Color Reference for every color — no new colors without adding them here")
    line("4. Run `python scripts/audit.py <file>` before delivering code")
    line("5. Test the component at all four breakpoints before marking done")
    line('6. If asked to "add personality" or "make it pop" — interpret within this system')
    line("")

    return "\n".join(L)


def format_master_md(design_system: dict) -> str:
    """Format design system as MASTER.md with hierarchical override logic."""
    project = design_system.get("project_name", "PROJECT")
    pattern = design_system.get("pattern", {})
    style = design_system.get("style", {})
    colors = design_system.get("colors", {})
    typography = design_system.get("typography", {})
    effects = design_system.get("key_effects", "")
    anti_patterns = design_system.get("anti_patterns", "")
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    lines = []
    
    # Logic header
    lines.append("# Design System Master File")
    lines.append("")
    lines.append("> **LOGIC:** When building a specific page, first check `design-system/pages/[page-name].md`.")
    lines.append("> If that file exists, its rules **override** this Master file.")
    lines.append("> If not, strictly follow the rules below.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"**Project:** {project}")
    lines.append(f"**Generated:** {timestamp}")
    lines.append(f"**Category:** {design_system.get('category', 'General')}")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Global Rules section
    lines.append("## Global Rules")
    lines.append("")
    
    # Color Palette
    lines.append("### Color Palette")
    lines.append("")
    lines.append("| Role | Hex | CSS Variable |")
    lines.append("|------|-----|--------------|")
    lines.append(f"| Primary | `{colors.get('primary', '#2563EB')}` | `--color-primary` |")
    lines.append(f"| Secondary | `{colors.get('secondary', '#3B82F6')}` | `--color-secondary` |")
    lines.append(f"| CTA/Accent | `{colors.get('cta', '#F97316')}` | `--color-cta` |")
    lines.append(f"| Background | `{colors.get('background', '#F8FAFC')}` | `--color-background` |")
    lines.append(f"| Text | `{colors.get('text', '#1E293B')}` | `--color-text` |")
    lines.append("")
    if colors.get("notes"):
        lines.append(f"**Color Notes:** {colors.get('notes', '')}")
        lines.append("")
    
    # Typography
    lines.append("### Typography")
    lines.append("")
    lines.append(f"- **Heading Font:** {typography.get('heading', 'Inter')}")
    lines.append(f"- **Body Font:** {typography.get('body', 'Inter')}")
    if typography.get("mood"):
        lines.append(f"- **Mood:** {typography.get('mood', '')}")
    if typography.get("google_fonts_url"):
        lines.append(f"- **Google Fonts:** [{typography.get('heading', '')} + {typography.get('body', '')}]({typography.get('google_fonts_url', '')})")
    lines.append("")
    if typography.get("css_import"):
        lines.append("**CSS Import:**")
        lines.append("```css")
        lines.append(typography.get("css_import", ""))
        lines.append("```")
        lines.append("")
    
    # Spacing Variables
    lines.append("### Spacing Variables")
    lines.append("")
    lines.append("| Token | Value | Usage |")
    lines.append("|-------|-------|-------|")
    lines.append("| `--space-xs` | `4px` / `0.25rem` | Tight gaps |")
    lines.append("| `--space-sm` | `8px` / `0.5rem` | Icon gaps, inline spacing |")
    lines.append("| `--space-md` | `16px` / `1rem` | Standard padding |")
    lines.append("| `--space-lg` | `24px` / `1.5rem` | Section padding |")
    lines.append("| `--space-xl` | `32px` / `2rem` | Large gaps |")
    lines.append("| `--space-2xl` | `48px` / `3rem` | Section margins |")
    lines.append("| `--space-3xl` | `64px` / `4rem` | Hero padding |")
    lines.append("")
    
    # Shadow Depths
    lines.append("### Shadow Depths")
    lines.append("")
    lines.append("| Level | Value | Usage |")
    lines.append("|-------|-------|-------|")
    lines.append("| `--shadow-sm` | `0 1px 2px rgba(0,0,0,0.05)` | Subtle lift |")
    lines.append("| `--shadow-md` | `0 4px 6px rgba(0,0,0,0.1)` | Cards, buttons |")
    lines.append("| `--shadow-lg` | `0 10px 15px rgba(0,0,0,0.1)` | Modals, dropdowns |")
    lines.append("| `--shadow-xl` | `0 20px 25px rgba(0,0,0,0.15)` | Hero images, featured cards |")
    lines.append("")
    
    # Component Specs section
    lines.append("---")
    lines.append("")
    lines.append("## Component Specs")
    lines.append("")
    
    # Buttons
    lines.append("### Buttons")
    lines.append("")
    lines.append("```css")
    lines.append("/* Primary Button */")
    lines.append(".btn-primary {")
    lines.append(f"  background: {colors.get('cta', '#F97316')};")
    lines.append("  color: white;")
    lines.append("  padding: 12px 24px;")
    lines.append("  border-radius: 8px;")
    lines.append("  font-weight: 600;")
    lines.append("  transition: all 200ms ease;")
    lines.append("  cursor: pointer;")
    lines.append("}")
    lines.append("")
    lines.append(".btn-primary:hover {")
    lines.append("  opacity: 0.9;")
    lines.append("  transform: translateY(-1px);")
    lines.append("}")
    lines.append("")
    lines.append("/* Secondary Button */")
    lines.append(".btn-secondary {")
    lines.append(f"  background: transparent;")
    lines.append(f"  color: {colors.get('primary', '#2563EB')};")
    lines.append(f"  border: 2px solid {colors.get('primary', '#2563EB')};")
    lines.append("  padding: 12px 24px;")
    lines.append("  border-radius: 8px;")
    lines.append("  font-weight: 600;")
    lines.append("  transition: all 200ms ease;")
    lines.append("  cursor: pointer;")
    lines.append("}")
    lines.append("```")
    lines.append("")
    
    # Cards
    lines.append("### Cards")
    lines.append("")
    lines.append("```css")
    lines.append(".card {")
    lines.append(f"  background: {colors.get('background', '#FFFFFF')};")
    lines.append("  border-radius: 12px;")
    lines.append("  padding: 24px;")
    lines.append("  box-shadow: var(--shadow-md);")
    lines.append("  transition: all 200ms ease;")
    lines.append("  cursor: pointer;")
    lines.append("}")
    lines.append("")
    lines.append(".card:hover {")
    lines.append("  box-shadow: var(--shadow-lg);")
    lines.append("  transform: translateY(-2px);")
    lines.append("}")
    lines.append("```")
    lines.append("")
    
    # Inputs
    lines.append("### Inputs")
    lines.append("")
    lines.append("```css")
    lines.append(".input {")
    lines.append("  padding: 12px 16px;")
    lines.append("  border: 1px solid #E2E8F0;")
    lines.append("  border-radius: 8px;")
    lines.append("  font-size: 16px;")
    lines.append("  transition: border-color 200ms ease;")
    lines.append("}")
    lines.append("")
    lines.append(".input:focus {")
    lines.append(f"  border-color: {colors.get('primary', '#2563EB')};")
    lines.append("  outline: none;")
    lines.append(f"  box-shadow: 0 0 0 3px {colors.get('primary', '#2563EB')}20;")
    lines.append("}")
    lines.append("```")
    lines.append("")
    
    # Modals
    lines.append("### Modals")
    lines.append("")
    lines.append("```css")
    lines.append(".modal-overlay {")
    lines.append("  background: rgba(0, 0, 0, 0.5);")
    lines.append("  backdrop-filter: blur(4px);")
    lines.append("}")
    lines.append("")
    lines.append(".modal {")
    lines.append("  background: white;")
    lines.append("  border-radius: 16px;")
    lines.append("  padding: 32px;")
    lines.append("  box-shadow: var(--shadow-xl);")
    lines.append("  max-width: 500px;")
    lines.append("  width: 90%;")
    lines.append("}")
    lines.append("```")
    lines.append("")
    
    # Style section
    lines.append("---")
    lines.append("")
    lines.append("## Style Guidelines")
    lines.append("")
    lines.append(f"**Style:** {style.get('name', 'Minimalism')}")
    lines.append("")
    if style.get("keywords"):
        lines.append(f"**Keywords:** {style.get('keywords', '')}")
        lines.append("")
    if style.get("best_for"):
        lines.append(f"**Best For:** {style.get('best_for', '')}")
        lines.append("")
    if effects:
        lines.append(f"**Key Effects:** {effects}")
        lines.append("")
    
    # Layout Pattern
    lines.append("### Page Pattern")
    lines.append("")
    lines.append(f"**Pattern Name:** {pattern.get('name', '')}")
    lines.append("")
    if pattern.get('conversion'):
        lines.append(f"- **Conversion Strategy:** {pattern.get('conversion', '')}")
    if pattern.get('cta_placement'):
        lines.append(f"- **CTA Placement:** {pattern.get('cta_placement', '')}")
    lines.append(f"- **Section Order:** {pattern.get('sections', '')}")
    lines.append("")
    
    # Anti-Patterns section
    lines.append("---")
    lines.append("")
    lines.append("## Anti-Patterns (Do NOT Use)")
    lines.append("")
    if anti_patterns:
        anti_list = [a.strip() for a in anti_patterns.split("+")]
        for anti in anti_list:
            if anti:
                lines.append(f"- ❌ {anti}")
    lines.append("")
    lines.append("### Additional Forbidden Patterns")
    lines.append("")
    lines.append("- ❌ **Emojis as icons** — Use SVG icons (Heroicons, Lucide, Simple Icons)")
    lines.append("- ❌ **Missing cursor:pointer** — All clickable elements must have cursor:pointer")
    lines.append("- ❌ **Layout-shifting hovers** — Avoid scale transforms that shift layout")
    lines.append("- ❌ **Low contrast text** — Maintain 4.5:1 minimum contrast ratio")
    lines.append("- ❌ **Instant state changes** — Always use transitions (150-300ms)")
    lines.append("- ❌ **Invisible focus states** — Focus states must be visible for a11y")
    lines.append("")
    
    # Pre-Delivery Checklist
    lines.append("---")
    lines.append("")
    lines.append("## Pre-Delivery Checklist")
    lines.append("")
    lines.append("Before delivering any UI code, verify:")
    lines.append("")
    lines.append("- [ ] No emojis used as icons (use SVG instead)")
    lines.append("- [ ] All icons from consistent icon set (Heroicons/Lucide)")
    lines.append("- [ ] `cursor-pointer` on all clickable elements")
    lines.append("- [ ] Hover states with smooth transitions (150-300ms)")
    lines.append("- [ ] Light mode: text contrast 4.5:1 minimum")
    lines.append("- [ ] Focus states visible for keyboard navigation")
    lines.append("- [ ] `prefers-reduced-motion` respected")
    lines.append("- [ ] Responsive: 375px, 768px, 1024px, 1440px")
    lines.append("- [ ] No content hidden behind fixed navbars")
    lines.append("- [ ] No horizontal scroll on mobile")
    lines.append("")
    
    return "\n".join(lines)


def format_page_override_md(design_system: dict, page_name: str, page_query: str = None) -> str:
    """Format a page-specific override file with intelligent AI-generated content."""
    project = design_system.get("project_name", "PROJECT")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    page_title = page_name.replace("-", " ").replace("_", " ").title()
    
    # Detect page type and generate intelligent overrides
    page_overrides = _generate_intelligent_overrides(page_name, page_query, design_system)
    
    lines = []
    
    lines.append(f"# {page_title} Page Overrides")
    lines.append("")
    lines.append(f"> **PROJECT:** {project}")
    lines.append(f"> **Generated:** {timestamp}")
    lines.append(f"> **Page Type:** {page_overrides.get('page_type', 'General')}")
    lines.append("")
    lines.append("> ⚠️ **IMPORTANT:** Rules in this file **override** the Master file (`design-system/MASTER.md`).")
    lines.append("> Only deviations from the Master are documented here. For all other rules, refer to the Master.")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Page-specific rules with actual content
    lines.append("## Page-Specific Rules")
    lines.append("")
    
    # Layout Overrides
    lines.append("### Layout Overrides")
    lines.append("")
    layout = page_overrides.get("layout", {})
    if layout:
        for key, value in layout.items():
            lines.append(f"- **{key}:** {value}")
    else:
        lines.append("- No overrides — use Master layout")
    lines.append("")
    
    # Spacing Overrides
    lines.append("### Spacing Overrides")
    lines.append("")
    spacing = page_overrides.get("spacing", {})
    if spacing:
        for key, value in spacing.items():
            lines.append(f"- **{key}:** {value}")
    else:
        lines.append("- No overrides — use Master spacing")
    lines.append("")
    
    # Typography Overrides
    lines.append("### Typography Overrides")
    lines.append("")
    typography = page_overrides.get("typography", {})
    if typography:
        for key, value in typography.items():
            lines.append(f"- **{key}:** {value}")
    else:
        lines.append("- No overrides — use Master typography")
    lines.append("")
    
    # Color Overrides
    lines.append("### Color Overrides")
    lines.append("")
    colors = page_overrides.get("colors", {})
    if colors:
        for key, value in colors.items():
            lines.append(f"- **{key}:** {value}")
    else:
        lines.append("- No overrides — use Master colors")
    lines.append("")
    
    # Component Overrides
    lines.append("### Component Overrides")
    lines.append("")
    components = page_overrides.get("components", [])
    if components:
        for comp in components:
            lines.append(f"- {comp}")
    else:
        lines.append("- No overrides — use Master component specs")
    lines.append("")
    
    # Page-Specific Components
    lines.append("---")
    lines.append("")
    lines.append("## Page-Specific Components")
    lines.append("")
    unique_components = page_overrides.get("unique_components", [])
    if unique_components:
        for comp in unique_components:
            lines.append(f"- {comp}")
    else:
        lines.append("- No unique components for this page")
    lines.append("")
    
    # Recommendations
    lines.append("---")
    lines.append("")
    lines.append("## Recommendations")
    lines.append("")
    recommendations = page_overrides.get("recommendations", [])
    if recommendations:
        for rec in recommendations:
            lines.append(f"- {rec}")
    lines.append("")
    
    return "\n".join(lines)


def _generate_intelligent_overrides(page_name: str, page_query: str, design_system: dict) -> dict:
    """
    Generate intelligent overrides based on page type using layered search.
    
    Uses the existing search infrastructure to find relevant style, UX, and layout
    data instead of hardcoded page types.
    """
    from core import search
    
    page_lower = page_name.lower()
    query_lower = (page_query or "").lower()
    combined_context = f"{page_lower} {query_lower}"
    
    # Search across multiple domains for page-specific guidance
    style_search = search(combined_context, "style", max_results=1)
    ux_search = search(combined_context, "ux", max_results=3)
    landing_search = search(combined_context, "landing", max_results=1)
    
    # Extract results from search response
    style_results = style_search.get("results", [])
    ux_results = ux_search.get("results", [])
    landing_results = landing_search.get("results", [])
    
    # Detect page type from search results or context
    page_type = _detect_page_type(combined_context, style_results)
    
    # Build overrides from search results
    layout = {}
    spacing = {}
    typography = {}
    colors = {}
    components = []
    unique_components = []
    recommendations = []
    
    # Extract style-based overrides
    if style_results:
        style = style_results[0]
        style_name = style.get("Style Category", "")
        keywords = style.get("Keywords", "")
        best_for = style.get("Best For", "")
        effects = style.get("Effects & Animation", "")
        
        # Infer layout from style keywords
        if any(kw in keywords.lower() for kw in ["data", "dense", "dashboard", "grid"]):
            layout["Max Width"] = "1400px or full-width"
            layout["Grid"] = "12-column grid for data flexibility"
            spacing["Content Density"] = "High — optimize for information display"
        elif any(kw in keywords.lower() for kw in ["minimal", "simple", "clean", "single"]):
            layout["Max Width"] = "800px (narrow, focused)"
            layout["Layout"] = "Single column, centered"
            spacing["Content Density"] = "Low — focus on clarity"
        else:
            layout["Max Width"] = "1200px (standard)"
            layout["Layout"] = "Full-width sections, centered content"
        
        if effects:
            recommendations.append(f"Effects: {effects}")
    
    # Extract UX guidelines as recommendations
    for ux in ux_results:
        category = ux.get("Category", "")
        do_text = ux.get("Do", "")
        dont_text = ux.get("Don't", "")
        if do_text:
            recommendations.append(f"{category}: {do_text}")
        if dont_text:
            components.append(f"Avoid: {dont_text}")
    
    # Extract landing pattern info for section structure
    if landing_results:
        landing = landing_results[0]
        sections = landing.get("Section Order", "")
        cta_placement = landing.get("Primary CTA Placement", "")
        color_strategy = landing.get("Color Strategy", "")
        
        if sections:
            layout["Sections"] = sections
        if cta_placement:
            recommendations.append(f"CTA Placement: {cta_placement}")
        if color_strategy:
            colors["Strategy"] = color_strategy
    
    # Add page-type specific defaults if no search results
    if not layout:
        layout["Max Width"] = "1200px"
        layout["Layout"] = "Responsive grid"
    
    if not recommendations:
        recommendations = [
            "Refer to MASTER.md for all design rules",
            "Add specific overrides as needed for this page"
        ]
    
    return {
        "page_type": page_type,
        "layout": layout,
        "spacing": spacing,
        "typography": typography,
        "colors": colors,
        "components": components,
        "unique_components": unique_components,
        "recommendations": recommendations
    }


def _detect_page_type(context: str, style_results: list) -> str:
    """Detect page type from context and search results."""
    context_lower = context.lower()
    
    # Check for common page type patterns
    page_patterns = [
        (["dashboard", "admin", "analytics", "data", "metrics", "stats", "monitor", "overview"], "Dashboard / Data View"),
        (["checkout", "payment", "cart", "purchase", "order", "billing"], "Checkout / Payment"),
        (["settings", "profile", "account", "preferences", "config"], "Settings / Profile"),
        (["landing", "marketing", "homepage", "hero", "home", "promo"], "Landing / Marketing"),
        (["login", "signin", "signup", "register", "auth", "password"], "Authentication"),
        (["pricing", "plans", "subscription", "tiers", "packages"], "Pricing / Plans"),
        (["blog", "article", "post", "news", "content", "story"], "Blog / Article"),
        (["product", "item", "detail", "pdp", "shop", "store"], "Product Detail"),
        (["search", "results", "browse", "filter", "catalog", "list"], "Search Results"),
        (["empty", "404", "error", "not found", "zero"], "Empty State"),
    ]
    
    for keywords, page_type in page_patterns:
        if any(kw in context_lower for kw in keywords):
            return page_type
    
    # Fallback: try to infer from style results
    if style_results:
        style_name = style_results[0].get("Style Category", "").lower()
        best_for = style_results[0].get("Best For", "").lower()
        
        if "dashboard" in best_for or "data" in best_for:
            return "Dashboard / Data View"
        elif "landing" in best_for or "marketing" in best_for:
            return "Landing / Marketing"
    
    return "General"


# ============ CLI SUPPORT ============
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Generate Design System")
    parser.add_argument("query", help="Search query (e.g., 'SaaS dashboard')")
    parser.add_argument("--project-name", "-p", type=str, default=None, help="Project name")
    parser.add_argument("--format", "-f", choices=["ascii", "markdown"], default="ascii", help="Output format")

    args = parser.parse_args()

    result = generate_design_system(args.query, args.project_name, args.format)
    print(result)
