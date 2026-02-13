#!/bin/bash
# Example: Create marketing copy for NAD+ protocol offering

synthesis marketing \
  --inputs examples/source-nad-research.md \
  --inputs examples/source-nad-clinical.md \
  --output examples/output-nad-marketing.md \
  --tone premium \
  --length 600 \
  --instructions "Position as premium longevity protocol. Emphasize clinical expertise, evidence-based approach, and personalization. Target affluent 40-60 year olds. Include headline options."

echo "✓ Marketing copy created at examples/output-nad-marketing.md"
