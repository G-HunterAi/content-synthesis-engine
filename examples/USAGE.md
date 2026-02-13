# Content Synthesis Engine - Usage Examples

This guide shows real-world examples of synthesizing content from multiple sources.

## Setup

```bash
# Install the tool
cd /Users/hk/cc/workspace/tools/content-synthesis
pip install -e .

# Ensure ANTHROPIC_API_KEY is set
export ANTHROPIC_API_KEY="your-key-here"
```

## Example 1: Blog Post

**Goal:** Create an engaging blog post about NAD+ supplementation

**Sources:**
- `source-nad-research.md` - Research summary
- `source-nad-clinical.md` - Clinical experience

**Command:**
```bash
synthesis blog \
  --inputs examples/source-nad-research.md \
  --inputs examples/source-nad-clinical.md \
  --output examples/output-nad-blog.md \
  --style conversational \
  --length 1200 \
  --audience "health-conscious professionals" \
  --tone accessible \
  --instructions "Include practical takeaways. Avoid overpromising. Emphasize evidence-based approach."
```

**Result:** 1200-word blog post that educates about NAD+, combines research with clinical insights, and provides actionable advice.

---

## Example 2: Clinical Protocol

**Goal:** Create a detailed protocol for practitioners

**Command:**
```bash
synthesis protocol \
  --inputs examples/source-nad-research.md \
  --inputs examples/source-nad-clinical.md \
  --output examples/output-nad-protocol.md \
  --style professional \
  --audience clinicians \
  --instructions "Include dosing, timing, monitoring, contraindications. Format for clinical reference."
```

**Result:** Professional protocol with clear dosing guidelines, safety considerations, and monitoring recommendations.

---

## Example 3: Marketing Copy

**Goal:** Create compelling copy for a premium NAD+ protocol service

**Command:**
```bash
synthesis marketing \
  --inputs examples/source-nad-research.md \
  --inputs examples/source-nad-clinical.md \
  --output examples/output-nad-marketing.md \
  --tone premium \
  --length 600 \
  --instructions "Position as premium longevity protocol. Emphasize clinical expertise, evidence-based approach, and personalization. Target affluent 40-60 year olds. Include headline options."
```

**Result:** Premium-positioned marketing copy with multiple headline options, benefit-focused messaging, and strong CTAs.

---

## Example 4: Social Media Post

**Goal:** Create LinkedIn content about NAD+ research

**Command:**
```bash
synthesis social \
  --inputs examples/source-nad-research.md \
  --output examples/output-nad-linkedin.md \
  --platform linkedin \
  --style professional \
  --instructions "Hook with surprising stat about NAD+ decline. Share 3 key insights. End with question to spark engagement."
```

**Result:** Professional LinkedIn post optimized for engagement, with hook, value, and conversation-starter.

---

## Command Options Reference

### Global Options

- `--inputs` / `-i`: Input sources (files, URLs, or text). Can specify multiple times.
- `--output` / `-o`: Output file path
- `--preview`: Preview in terminal instead of saving to file
- `--instructions`: Additional custom guidelines for synthesis

### Style Options

- `--style` / `-s`: Writing style
  - `conversational` - Natural, warm, accessible
  - `professional` - Clear, authoritative, business-appropriate
  - `academic` - Scholarly with technical precision
  - `casual` - Relaxed, friendly, approachable

- `--tone` / `-t`: Overall tone
  - `balanced` - Neutral, informative
  - `premium` - Upscale, sophisticated
  - `accessible` - Friendly, easy to understand
  - `authoritative` - Expert, confident

- `--audience` / `-a`: Target audience
  - `general` - Broad audience
  - `experts` - Industry professionals
  - `clinicians` - Medical practitioners
  - `consumers` - End users/customers

### Content-Specific Options

**Blog posts:**
- `--length` / `-l`: Target word count (default: 1200)

**Protocols:**
- Defaults to professional style, authoritative tone
- Best for clinical/technical documentation

**Marketing:**
- `--length`: Target word count (default: 500)
- `--tone`: Usually `premium` for high-ticket offerings

**Social:**
- `--platform` / `-p`: Platform format (twitter, linkedin, instagram)
- Automatically applies platform-specific guidelines

---

## Tips for Best Results

### 1. Use Multiple Sources
Synthesis works best with 2-4 complementary sources:
- Research + clinical experience
- Product specs + customer feedback
- Multiple case studies

### 2. Be Specific with Instructions
Good: "Target busy executives. Focus on time efficiency. Include 3 actionable takeaways."

Avoid: "Make it good."

### 3. Match Style to Audience
- **Consumers**: conversational, accessible
- **B2B**: professional, authoritative
- **Technical**: academic, detailed
- **Social**: casual, engaging

### 4. Iterate
First pass creates foundation. You can:
- Edit output manually
- Resynthesize with refined instructions
- Combine multiple synthesis outputs

### 5. Quality Check
The tool provides a quality score (0.0-1.0) based on:
- Appropriate length for content type
- Clear structure (sections, emphasis)
- Coherence (paragraphs, flow)
- Substance (not just fluff)

Scores > 0.7 are usually ready to publish with light editing.

---

## Advanced Use Cases

### Use Case: Blog Series
Synthesize multiple blog posts from the same research base with different angles:

```bash
# Post 1: What is NAD+?
synthesis blog -i research.md -o blog-1-intro.md \
  --instructions "Focus on basics. Explain NAD+ to beginners."

# Post 2: How to use NAD+ supplements
synthesis blog -i research.md -i clinical.md -o blog-2-how-to.md \
  --instructions "Practical guide. Dosing, timing, brands."

# Post 3: NAD+ results and expectations
synthesis blog -i clinical.md -o blog-3-results.md \
  --instructions "Real patient experiences. Timeline of effects."
```

### Use Case: Content Repurposing
Turn long-form content into multiple formats:

```bash
# Start with comprehensive guide
synthesis blog -i research.md -i clinical.md -o comprehensive-guide.md -l 2000

# Create short social posts
synthesis social -i comprehensive-guide.md -o twitter-thread.md -p twitter
synthesis social -i comprehensive-guide.md -o linkedin-post.md -p linkedin

# Create marketing landing page
synthesis marketing -i comprehensive-guide.md -o landing-copy.md
```

### Use Case: Research Synthesis
Combine multiple research papers into actionable summary:

```bash
synthesis summary \
  -i paper-1.pdf \
  -i paper-2.pdf \
  -i paper-3.pdf \
  -o research-synthesis.md \
  --instructions "Identify consensus findings, contradictions, and practical implications."
```

---

## Troubleshooting

**"Error loading source"**
- Check file path is correct
- For URLs, ensure site is accessible
- For PDFs, ensure pypdf is installed: `pip install pypdf`

**"Poor quality score"**
- Try adding more specific instructions
- Check if sources have enough substance
- Adjust length target for content type

**"Content too generic"**
- Add more specific custom instructions
- Use more detailed/specific sources
- Specify audience more precisely

**"ANTHROPIC_API_KEY not found"**
- Set environment variable: `export ANTHROPIC_API_KEY="..."`
- Or create .env file in project root

---

## Real-World Workflows

### Workflow: Client Content Package

For Lux Life Rx client onboarding:

```bash
# 1. Create personalized protocol
synthesis protocol \
  -i client-assessment.md \
  -i lab-results.pdf \
  -i protocol-template.md \
  -o client-protocol.md

# 2. Create welcome email
synthesis marketing \
  -i client-protocol.md \
  -o welcome-email.md \
  --tone premium \
  --instructions "Warm welcome, explain next steps, set expectations"

# 3. Create progress tracking guide
synthesis summary \
  -i protocol-template.md \
  -o tracking-guide.md \
  --instructions "How to track biomarkers, symptoms, and results over 90 days"
```

### Workflow: Content Marketing Calendar

Create a month of content from one research session:

```bash
# Week 1: Educational blog post
synthesis blog -i research-notes.md -o week-1-blog.md

# Week 2: Case study / results
synthesis blog -i patient-case-studies.md -o week-2-case-study.md

# Week 3: How-to guide
synthesis blog -i research-notes.md -o week-3-how-to.md \
  --instructions "Practical implementation guide"

# Week 4: FAQ post
synthesis summary -i research-notes.md -i patient-questions.md -o week-4-faq.md \
  --instructions "Answer top 10 patient questions"

# Social posts for each
for file in week-*.md; do
  synthesis social -i $file -o social-$(basename $file) -p linkedin
done
```

---

## Next Steps

1. **Run examples**: Try the example scripts in this folder
2. **Customize**: Modify instructions for your use case
3. **Iterate**: Refine based on output quality
4. **Integrate**: Build into your content workflows

For questions or issues, see the main README.md.
