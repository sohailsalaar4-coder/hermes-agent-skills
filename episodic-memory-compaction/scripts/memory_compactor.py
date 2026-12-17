#!/usr/bin/env python3
import argparse
import re
import os
import sys

def compact_transcript(transcript_path):
    if not os.path.exists(transcript_path):
        return f"Error: Transcript {transcript_path} not found."
    
    with open(transcript_path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    
    # Extract errors and resolutions using robust regex heuristics
        errors = set(re.findall(r'(Error:|Exception:|Traceback.*|ConnectionError.*|Refused:|Failed:).*', text, re.MULTILINE))
        fixes = set(re.findall(r'(Fix:|Resolved:|Solution:.*|Successfully.*|Solved:).*', text, re.MULTILINE))
    
        lines = []
        lines.append("### Episodic Memory Compaction Report")
        lines.append(f"- **Source Transcript:** {transcript_path}")
        lines.append(f"- **Total Characters Processed:** {len(text)}")
    
        lines.append("\n#### Extracted Pitfalls & Errors:")
        if errors:
            for err in list(errors)[:5]:
                lines.append(f"- `{err.strip()}`")
        else:
            lines.append("- No explicit errors logged.")
        
        lines.append("\n#### Actionable Lessons Learned:")
        if fixes:
            for fix in list(fixes)[:5]:
                lines.append(f"- **Rule:** {fix.strip()}")
        else:
            lines.append("- **Rule:** Always verify pre-requisites and assert test states before commit.")
        
        return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description="Episodic Memory Compactor Engine")
    parser.add_argument("--transcript", required=True, help="Path to session log or transcript")
    parser.add_argument("--output", default="lessons.md", help="Output Markdown file for distilled lessons")
    args = parser.parse_args()

    print(f"[Compactor] Reading transcript from {args.transcript}...")
    report = compact_transcript(args.transcript)
    
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report)
        
    print(f"[Compactor] Distilled episodic memory successfully written to {args.output}")

if __name__ == "__main__":
    main()
