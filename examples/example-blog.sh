#!/bin/bash
# Example: Create blog post from research + clinical notes

synthesis blog \
  --inputs examples/source-nad-research.md \
  --inputs examples/source-nad-clinical.md \
  --output examples/output-nad-blog.md \
  --style conversational \
  --length 1200 \
  --audience "health-conscious professionals" \
  --tone accessible \
  --instructions "Include practical takeaways. Avoid overpromising. Emphasize evidence-based approach."

echo "✓ Blog post created at examples/output-nad-blog.md"
