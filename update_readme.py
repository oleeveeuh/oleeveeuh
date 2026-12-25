#!/usr/bin/env python3
"""Generate Olivia Liau's profile README, preserving the ASCII portrait.

Run from the profile repository root: python update_readme.py
The daily GitHub Actions job can keep invoking this script unchanged.
Edit PROFILE, CARD_SECTIONS, and BODY here; README.md is generated output.
No network requests, tokens, or third-party Python packages are required.
"""

from pathlib import Path

YOUR_ASCII_PHOTO = r"""
___________________________________________
            ,,,_,,,___                     
       _,╔▓██████████████▄;,,_             
      _██████████████████████▄,            
     :██████▌╙╙▀████████████████_          
    _█████`       ``▓████████████_         
    ╔████            ╙████████████▄_       
   ┌████▌             ╙█████████████,_     
   ▓████▄,_       _,,╔▄██████████████ⁿ_    
  ▐████▓`"╙²⌐    ^"` _  ▓█████████████ `   
 ┌███████▐█▄     -╓'██████████████████     
_▓█████╙`         ``ⁿ¬` `▀████████████H    
`█████                   '▓████████████    
┌█████       ____ _       ╙▓███████████    
▐██████,_   ``'` `         ╚▓██████████    
 ███████_ ╓╓▄@xxx*x╔▄_     |▓██████████_   
  ███████╓ `Γ` ¬¬ `,╙`   _╔▓████████████   
   ███████Ü `Dφ╗@▒╩H` ,_╓▄██████████████   
    █████  █_         ,█████████████████   
     ████   ███▄▄▄▓   ██████████████████   
     █████  ██████   ╫▓██▓██████████████   
     █████   ████   ┌╠╠▓▓██████████████    
_   ╓█████   `██   ,╣╬╬▓████████████████   
▒╓,:██████H       [█▓▓╣▓█████████████████╦ 
   j██████         '"╙█▓███████████████████
___________________________________________

"""

PROFILE = [
    ("Name", "OLIVIA LIAU"),
    ("Model type", "AI/ML engineer + data scientist"),
    ("Base model", "USC B.S. Computer Science, 2027"),
    ("Fine-tuning", "USC M.S. Applied Data Science"),
    ("", "Expected May 2027"),
    ("Deployment", "SF Bay Area | full-time from May 2027"),
    ("Stack", "Python, PyTorch, SQL, TypeScript"),
]

# Explicit line breaks keep the terminal card readable without clipping text.
CARD_SECTIONS = [
    ("INTENDED USE", [
        "Build ML systems; evaluate where they fail.",
    ]),
    ("TRAINING DATA", [
        "Tanium: agentic AI failure detection",
        "WPI: gene expression | BIOINFORMATICS 2026 (BIOSTEC)",
        "BioKind Analytics | Amazon externship",
    ]),
    ("CONTACT", [
        "email       oliau@usc.edu",
        "linkedin    linkedin.com/in/olivialiau",
        "portfolio   oleeveeuh.github.io",
    ]),
]

# Store the three resume PDFs in resumes/ at the profile repository root.
# Keep these filenames in sync with the links below; ?raw=true serves the PDF.
BODY = """## hi, i'm olivia

My dad lived with Parkinson's for fourteen years. His symptoms could change by the hour, but his clinical record only captured the moments when someone was measuring. That gap first drew me to data science: what could we learn from those records, and what were we missing between visits?

That curiosity has followed me into forecasting and agentic AI. I've had a forecasting model lose its first-place finish after I fixed the backtest, and an AI agent's impressive score unravel when I checked who was grading it. Both made the projects more interesting.

I like building things, but I tend to get absorbed in the questions behind the results: what information was available at prediction time? Who supplied the labels? What would make us trust this enough to use it?

You can find my work below, or visit my [portfolio](https://oleeveeuh.github.io).

**Currently fine-tuning on:** agentic AI evaluation, causal inference, and forecasting with revised ground truth.

## résumés

Choose a PDF for the role you're hiring for:

[Agentic AI](resumes/olivia_liau_agentic_ai_resume.pdf?raw=true) · [Data Science](resumes/olivia_liau_data_science_resume.pdf?raw=true) · [AI/ML Engineering](resumes/olivia_liau_ai_ml_engineering_resume.pdf?raw=true)

## selected work

- **[ReviewInsightAI](https://github.com/oleeveeuh/ReviewInsightAI)** -- ReAct agent and LoRA-DPO tuning for review analytics; traced an inflated evaluation score to a model grading its own output.
- **[retailPRED](https://github.com/oleeveeuh/retailPRED)** -- Demand forecasting with point-in-time backtesting; correcting the evaluation changed which model won.
- **[Prebreak](https://github.com/oleeveeuh/csci401-prebreak)** -- Capstone for a startup client: agents propose research findings; deterministic validation decides what passes.
- **[Gene expression → time of death](https://github.com/oleeveeuh/gr-WPI-UMASS-TOD-Prediction)** -- Gene-expression modeling and leakage-free re-evaluation; BIOINFORMATICS 2026 (BIOSTEC).

[Email](mailto:oliau@usc.edu) · [LinkedIn](https://www.linkedin.com/in/olivialiau) · [Portfolio](https://oleeveeuh.github.io)
"""


def build_card():
    """Lay out the original portrait beside the model-card text."""
    info_lines = ["olivia@github:~$ model-card", ""]
    for label, value in PROFILE:
        info_lines.append(f"{label:.<15} {value}" if label else f"{'':15} {value}")

    card_width = max(
        60,
        *(len(line) for line in info_lines),
        *(len(line) + 2 for _, lines in CARD_SECTIONS for line in lines),
    )
    for title, lines in CARD_SECTIONS:
        info_lines.extend(["", f"{title}_".ljust(card_width, "_")])
        info_lines.extend(f"  {line}" for line in lines)

    photo_lines = YOUR_ASCII_PHOTO.strip("\n").splitlines()
    photo_width = max(len(line) for line in photo_lines)
    combined = []
    for index in range(max(len(photo_lines), len(info_lines))):
        photo = photo_lines[index] if index < len(photo_lines) else ""
        info = info_lines[index] if index < len(info_lines) else ""
        combined.append(f"{photo:<{photo_width}}    {info}".rstrip())
    return "\n".join(combined)


def generate_readme():
    """Return deterministic Markdown so daily runs produce no date-only diffs."""
    return (
        "<!-- Generated by update_readme.py. Edit the generator, not this file. -->\n\n"
        f"```text\n{build_card()}\n```\n\n"
        + BODY
    )


def main():
    Path("README.md").write_text(generate_readme(), encoding="utf-8")
    print("README.md updated successfully!")


if __name__ == "__main__":
    main()
