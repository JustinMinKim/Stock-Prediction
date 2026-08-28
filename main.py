import argparse
import sys

from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown

from analyzer import synthesize
from exa_client import search_news


def main():
    load_dotenv()
    console = Console()

    parser = argparse.ArgumentParser()
    parser.add_argument("keyword")
    parser.add_argument("--num-results", type=int, default=10)
    parser.add_argument("--days", type=int, default=14)
    args = parser.parse_args()

    console.print(f"[bold]Searching EXA for:[/bold] {args.keyword} (last {args.days} days)")
    try:
        articles = search_news(args.keyword, num_results=args.num_results, days=args.days)
    except RuntimeError as e:
        console.print(f"[red]{e}[/red]")
        sys.exit(1)

    if not articles:
        console.print("[yellow]No articles found for that keyword/time range.[/yellow]")
        sys.exit(0)

    console.print(f"[bold]Found {len(articles)} articles.[/bold] Generating research brief...\n")

    try:
        report = synthesize(args.keyword, articles)
    except RuntimeError as e:
        console.print(f"[red]{e}[/red]")
        sys.exit(1)

    console.print(Markdown(report))


if __name__ == "__main__":
    main()
