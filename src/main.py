import argparse
from pathlib import Path

from orchestrator import run_giftguard


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run GiftGuard with a gift description."
    )
    parser.add_argument(
        "--description",
        type=str,
        required=True,
        help="Description of the gift recipient.",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    result = run_giftguard(args.description)

    output_path = Path("outputs/report.md")
    output_path.write_text(result)


if __name__ == "__main__":
    main()
