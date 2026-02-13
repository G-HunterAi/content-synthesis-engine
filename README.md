# Content Synthesis Engine

Transform multiple sources into coherent, high-quality content.

## What It Does

Takes scattered inputs (research, notes, transcripts, articles) and synthesizes them into polished content:

- **Blog posts** from research notes
- **Protocols** from scientific papers + practical experience  
- **Marketing copy** from product specs + customer insights
- **Social posts** from long-form content
- **Summaries** from multiple sources

## Why It Matters

**Time saved:** 2-3 hours per content piece  
**Quality:** Consistent voice + style  
**Leverage:** One research session → multiple content formats

## Quick Start

```bash
# Blog post from research
synthesis blog \
  --inputs research-longevity.md research-nad.md \
  --output blog-nad-guide.md \
  --style conversational \
  --length 1200

# Protocol from papers + notes
synthesis protocol \
  --inputs paper-nad-dosing.pdf clinical-notes.md \
  --output nad-protocol.md \
  --audience clinicians

# Marketing copy
synthesis marketing \
  --inputs product-specs.md customer-interviews.md \
  --output landing-copy.md \
  --tone premium
```

## Features

- **Multi-format inputs**: Markdown, PDF, URLs, plain text
- **Smart extraction**: Finds key themes, insights, quotes
- **Style control**: Match voice/tone/audience
- **Quality checks**: Coherence, factual accuracy, flow
- **Iterative refinement**: Edit + resynthesize

## Installation

```bash
pip install -e .
```

Requires: `ANTHROPIC_API_KEY` in environment

## Examples

See `examples/` for:
- Blog post synthesis
- Protocol creation
- Marketing copy generation
- Social media adaptation

## Architecture

1. **Ingestion**: Parse all input sources
2. **Extraction**: Identify themes, facts, quotes, insights
3. **Synthesis**: Combine into coherent narrative
4. **Refinement**: Apply style, check quality, polish
5. **Output**: Formatted content + metadata

Built with Claude Sonnet 4 for high-quality synthesis.
