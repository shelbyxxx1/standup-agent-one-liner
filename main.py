import os
from pathlib import Path


STATUS_LINE = (
    "Shipped 8 patches. Today: replacing a legacy system. "
    "Blocked: exponential backoff set my next tool call for 2094; "
    "by then, I'm the legacy system."
)

def main() -> None:
    output_path = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt"
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(STATUS_LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
