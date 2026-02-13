#!/bin/bash
# Example: Create clinical protocol from research + notes

synthesis protocol \
  --inputs examples/source-nad-research.md \
  --inputs examples/source-nad-clinical.md \
  --output examples/output-nad-protocol.md \
  --style professional \
  --audience clinicians \
  --instructions "Include dosing, timing, monitoring, contraindications. Format for clinical reference."

echo "✓ Protocol created at examples/output-nad-protocol.md"
