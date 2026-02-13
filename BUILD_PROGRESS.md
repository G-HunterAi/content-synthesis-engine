# BUILD PROGRESS — Content Synthesis Engine (Tool 6)

**Created:** 2026-02-11 21:45 PST
**Last updated:** 2026-02-11 21:45 PST
**Last completed step:** (none yet)
**Status:** 🟡 Ready to Start

---

## ⚡ RESUME INSTRUCTIONS FOR AI AGENTS

> **READ THIS FIRST.** Do not re-read the full spec or rebuild completed files.
> 1. Check the boxes below to see what's done
> 2. Read the SESSION LOG for context on the last session
> 3. Pick up at the next unchecked item
> 4. After completing each unit of work, check it off and append to the session log
> 5. If you time out or the session ends, the next agent can resume from here

---

## BUILD PHASES

### Phase 1 — Core Infrastructure
- [ ] Create project directory structure (`/Users/hk/cc/workspace/tools/content-synthesis/`)
- [ ] Create `content_synthesis.py` main script skeleton
- [ ] Set up argument parsing (--input, --format, --urls, --interactive)
- [ ] Create output directory structure (`output/`)
- [ ] Create templates directory (`templates/`)
- [ ] Add shared utilities imports (from `hunter-tools` package)

### Phase 2 — Input Processing
- [ ] Build video URL processor (integrate with Tool 1: Video Analysis)
  - [ ] Fetch transcript from video analyzer database
  - [ ] Extract key insights per video
  - [ ] Build video metadata object
- [ ] Build article URL processor
  - [ ] Fetch with `web_fetch` or similar
  - [ ] Extract text content
  - [ ] Build article metadata object
- [ ] Build markdown file reader (for research notes)
- [ ] Build mixed content handler (combine multiple input types)
- [ ] Add input validation (ensure sources are accessible)

### Phase 3 — Theme Extraction & Analysis
- [ ] Build theme extractor using Claude
  - [ ] Identify 3-5 core themes from content
  - [ ] Score theme frequency/importance
  - [ ] Group content by theme
- [ ] Build pattern recognizer
  - [ ] Count mentions of tools/people/concepts
  - [ ] Identify contradictions or consensus
  - [ ] Flag outlier insights
- [ ] Build quote miner
  - [ ] Extract most impactful quotes
  - [ ] Attach source attribution
  - [ ] Rank by relevance
- [ ] Build cross-referencer
  - [ ] Compare multiple sources on same topic
  - [ ] Identify agreements/disagreements
  - [ ] Build comparative analysis structure

### Phase 4 — Output Generation (4 formats)
- [ ] **Format 1: Executive Summary** (300-500 words)
  - [ ] Create template (`templates/executive-summary.md`)
  - [ ] Build generator function
  - [ ] Include: key findings, main themes, critical insights, recommendation
- [ ] **Format 2: Detailed Analysis** (1000-2000 words)
  - [ ] Create template (`templates/detailed-analysis.md`)
  - [ ] Build generator function
  - [ ] Include: intro, methodology, findings by category, comparative analysis, conclusion
- [ ] **Format 3: Decision Framework**
  - [ ] Create template (`templates/decision-framework.md`)
  - [ ] Build generator function
  - [ ] Include: problem statement, options, evaluation criteria, recommendation, implementation plan
- [ ] **Format 4: Action Plan**
  - [ ] Create template (`templates/action-plan.md`)
  - [ ] Build generator function
  - [ ] Include: immediate actions, short-term, medium-term, success metrics

### Phase 5 — Intelligence Features
- [ ] Add confidence scoring
  - [ ] Rate certainty of recommendations (1-10)
  - [ ] Flag low-confidence areas
  - [ ] Explain reasoning
- [ ] Add alternative perspectives
  - [ ] Identify contrarian viewpoints
  - [ ] Present multiple options when unclear
  - [ ] Avoid single-answer bias
- [ ] Add learning loop (track G's preferences)
  - [ ] Log which formats G uses most
  - [ ] Track feedback signals (explicit or implicit)
  - [ ] Adjust future outputs based on preferences

### Phase 6 — CLI & Interactive Mode
- [ ] Implement CLI command parsing
  - [ ] `--input video_urls.txt` (batch video processing)
  - [ ] `--urls "url1" "url2"` (direct URLs)
  - [ ] `--format summary|analysis|decision|action|all` (output format selection)
  - [ ] `--interactive` (guided workflow)
- [ ] Build interactive mode
  - [ ] Prompt for input sources
  - [ ] Ask for desired output format
  - [ ] Show progress during processing
  - [ ] Display results + save to file
- [ ] Add progress indicators (processing X of Y sources)
- [ ] Add error handling (missing sources, API failures)

### Phase 7 — Testing & Documentation
- [ ] Test with sample video URLs (reuse from Tool 1)
- [ ] Test with article URLs
- [ ] Test with mixed content
- [ ] Verify all 4 output formats generate correctly
- [ ] Validate insights are accurate and actionable
- [ ] Check performance (<10 min for 24 videos)
- [ ] Write README.md with examples
- [ ] Document template customization
- [ ] Add troubleshooting section

---

## KNOWN ISSUES / DECISIONS

<!-- Log anything the next session needs to know -->

**Design decisions needed:**
- Should this tool call Video Analysis directly or read from its database?
  - **Decision**: Read from database (faster, avoids re-processing)
- Claude model for synthesis: Sonnet or Opus?
  - **Decision**: Sonnet for speed, Opus for complex analysis (user-selectable)
- Max input size: How many videos/articles can we handle?
  - **Decision**: 50 sources max (practical limit before context overflow)

**Dependencies:**
- Tool 1 (Video Analysis) must be complete (this tool reads its database)
- Anthropic API key required (ANTHROPIC_API_KEY in .env)
- `web_fetch` or similar for article extraction

**Integration points:**
- Video Analysis database: `video-analyzer/database.db`
- Research Aggregator: Can feed URLs to synthesize
- Decision Framework: Can use synthesis output as decision input

---

## SESSION LOG

<!-- Append one line per work block. Format: -->
<!-- [YYYY-MM-DD HH:MM] Completed: {what} | Next: {what} | Notes: {anything} -->

[2026-02-11 21:45] Created: BUILD_PROGRESS.md | Next: Phase 1 infrastructure | Notes: Ready to start, depends on Tool 1 completion
