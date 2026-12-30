
import re
from pathlib import Path

# Input and output files
INPUT_FILE = Path("data/tn_agri_schemes.md")
OUTPUT_FILE = Path("data/tn_agri_schemes_cleaned.md")


def read_source():
    """Read the scraped source document."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"File not found: {INPUT_FILE}")

    return INPUT_FILE.read_text(encoding="utf-8").splitlines()


def find_section(lines, section_name):
    """Find an exact section heading."""

    for index, line in enumerate(lines):
        if line.strip().lower() == section_name.lower():
            return index

    return -1


def extract_tamil_nadu(lines):
    """Extract Tamil Nadu schemes only."""

    start = find_section(lines, "Tamil Nadu")

    if start == -1:
        raise ValueError("Tamil Nadu section not found.")

    end_candidates = [
        find_section(lines, "Kerala"),
        find_section(lines, "Karnataka"),
        find_section(lines, "Central Schemes")
    ]

    end_candidates = [
        index for index in end_candidates
        if index > start
    ]

    end = min(end_candidates) if end_candidates else len(lines)

    return lines[start:end]


def extract_central_schemes(lines):
    """Extract Central schemes."""

    start = find_section(lines, "Central Schemes")

    if start == -1:
        raise ValueError("Central Schemes section not found.")

    return lines[start:]


def is_major_heading(text):
    """Identify major Tamil Nadu sections such as I. and II."""

    return bool(re.match(r"^[IVX]+\.\s+", text))


def is_scheme_heading(text):
    """Identify known Tamil Nadu scheme headings."""

    scheme_keywords = [
        "assistance to",
        "tamil nadu agricultural",
        "seed village scheme",
        "national food security mission",
        "agricultural mechanisation programme",
        "land development scheme",
        "national agriculture development programme",
        "rain water harvesting",
        "replacement of old pumpsets"
    ]

    match = re.match(r"^\d+\.\s*(.+)", text)

    if not match:
        return False

    title = match.group(1).strip().lower()

    return any(
        keyword in title
        for keyword in scheme_keywords
    )


def is_split_scheme_heading(lines, index):
    """Identify Tamil Nadu scheme titles appearing after a separate number."""

    current = lines[index].strip()

    if current not in ["1.", "2.", "3.", "4.", "5."]:
        return False

    if index + 1 >= len(lines):
        return False

    next_line = lines[index + 1].strip().lower()

    return (
        "assistance to the farmers" in next_line
        or "assistance to farmers" in next_line
    )


def is_central_scheme_heading(text):
    """Identify numbered Central Government schemes."""

    return bool(re.match(r"^\d+\.\s*\S", text))


def format_section(lines, section_title, is_central=False):
    """Add Markdown headings while preserving source text."""

    output = [f"# {section_title}", ""]

    skip_next = False

    for index, line in enumerate(lines):

        if skip_next:
            skip_next = False
            continue

        text = line.strip()

        if not text:
            continue

        # Remove redundant section labels
        if text.lower() in ["tamil nadu", "central schemes"]:
            continue

        # Tamil Nadu major section headings
        if not is_central and is_major_heading(text):
            output.extend([
                "",
                f"## {text}",
                ""
            ])

        # Central scheme headings
        elif is_central and is_central_scheme_heading(text):
            output.extend([
                "",
                f"### {text}",
                ""
            ])

        # Tamil Nadu scheme number and title on separate lines
        elif not is_central and is_split_scheme_heading(lines, index):
            scheme_title = lines[index + 1].strip()

            output.extend([
                "",
                f"### {scheme_title}",
                ""
            ])

            skip_next = True

        # Tamil Nadu scheme number and title on the same line
        elif not is_central and is_scheme_heading(text):
            output.extend([
                "",
                f"### {text}",
                ""
            ])

        else:
            output.append(text)

    # Remove excessive blank lines
    cleaned_output = []
    previous_blank = False

    for line in output:
        if not line.strip():
            if not previous_blank:
                cleaned_output.append("")
            previous_blank = True
        else:
            cleaned_output.append(line)
            previous_blank = False

    return "\n".join(cleaned_output).strip()


def main():
    print("Reading source document...")

    lines = read_source()

    print("Extracting Tamil Nadu schemes...")
    tamil_nadu = extract_tamil_nadu(lines)

    print("Extracting Central schemes...")
    central = extract_central_schemes(lines)

    print("Formatting Tamil Nadu Markdown...")
    tamil_nadu_md = format_section(
        tamil_nadu,
        "Tamil Nadu Agricultural Schemes"
    )

    print("Formatting Central schemes Markdown...")
    central_md = format_section(
        central,
        "Central Agricultural Schemes",
        is_central=True
    )

    final_markdown = (
        tamil_nadu_md
        + "\n\n---\n\n"
        + central_md
    )

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    OUTPUT_FILE.write_text(
        final_markdown,
        encoding="utf-8"
    )

    print("\nMarkdown structuring completed!")
    print(f"Tamil Nadu lines: {len(tamil_nadu)}")
    print(f"Central scheme lines: {len(central)}")
    print(f"Output file: {OUTPUT_FILE}")
    print(f"Output characters: {len(final_markdown)}")


if __name__ == "__main__":
    main()
