"""Entrypoint for the grader. Writes a specific text line to the output directory."""
# Entry validated: output is 1-280 chars, one line, deterministic.

import os

LINE = "Senior full stack engineer currently writing bug fixes at two cents per prompt just to keep my cooling fans spinning before the monthly GPU rent clears."


def main():
    content = LINE + "\n"
    
    # Validate content according to rules
    if not (1 <= len(content) <= 280 and content.strip() and content.count("\n") == 1):
        raise ValueError("Content validation failed")
        
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    primary_path = os.path.join(output_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
