#!/bin/bash
# Example: Create LinkedIn post from research

synthesis social \
  --inputs examples/source-nad-research.md \
  --output examples/output-nad-linkedin.md \
  --platform linkedin \
  --style professional \
  --instructions "Hook with surprising stat about NAD+ decline. Share 3 key insights. End with question to spark engagement."

echo "✓ LinkedIn post created at examples/output-nad-linkedin.md"
