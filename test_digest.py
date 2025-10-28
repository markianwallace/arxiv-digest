#!/usr/bin/env python3
"""
Test script to preview the digest without sending email.
"""

import feedparser
from datetime import datetime, timedelta


def fetch_arxiv_feed(feed_url: str) -> list[dict[str, str]]:
    """
    Fetch and parse an arXiv RSS feed.

    Args:
        feed_url: The URL of the arXiv RSS feed

    Returns:
        List of dictionaries containing paper information
    """
    feed = feedparser.parse(feed_url)
    papers = []
    
    cutoff_date = datetime.now() - timedelta(days=7)
    
    for entry in feed.entries:
        published = datetime(*entry.published_parsed[:6])
        
        if published >= cutoff_date:
            papers.append({
                'title': entry.title,
                'id': entry.id.split('/')[-1],
                'link': entry.link,
                'published': published.strftime('%Y-%m-%d')
            })
    
    return papers


def format_digest(bio_physics_papers: list[dict[str, str]], 
                  quant_bio_papers: list[dict[str, str]]) -> str:
    """
    Format papers into a readable email digest.

    Args:
        bio_physics_papers: List of Biological Physics papers
        quant_bio_papers: List of Quantitative Biology papers

    Returns:
        Formatted string for email body
    """
    digest = f"arXiv Weekly Digest - {datetime.now().strftime('%Y-%m-%d')}\n"
    digest += "=" * 70 + "\n\n"
    
    digest += f"BIOLOGICAL PHYSICS ({len(bio_physics_papers)} papers)\n"
    digest += "-" * 70 + "\n"
    for paper in bio_physics_papers:
        digest += f"[{paper['id']}] {paper['title']}\n"
        digest += f"    {paper['link']}\n\n"
    
    digest += "\n"
    digest += f"QUANTITATIVE BIOLOGY ({len(quant_bio_papers)} papers)\n"
    digest += "-" * 70 + "\n"
    for paper in quant_bio_papers:
        digest += f"[{paper['id']}] {paper['title']}\n"
        digest += f"    {paper['link']}\n\n"
    
    digest += "\n" + "=" * 70 + "\n"
    digest += f"Total papers: {len(bio_physics_papers) + len(quant_bio_papers)}\n"
    
    return digest


def main() -> None:
    """
    Test the digest generation without sending email.
    """
    BIO_PHYSICS_FEED = "https://rss.arxiv.org/rss/physics.bio-ph"
    QUANT_BIO_FEED = "https://rss.arxiv.org/rss/q-bio"
    
    print("Fetching Biological Physics feed...")
    bio_physics_papers = fetch_arxiv_feed(BIO_PHYSICS_FEED)
    print(f"Found {len(bio_physics_papers)} papers from last 7 days\n")
    
    print("Fetching Quantitative Biology feed...")
    quant_bio_papers = fetch_arxiv_feed(QUANT_BIO_FEED)
    print(f"Found {len(quant_bio_papers)} papers from last 7 days\n")
    
    digest = format_digest(bio_physics_papers, quant_bio_papers)
    
    print("=" * 70)
    print("PREVIEW OF EMAIL DIGEST:")
    print("=" * 70)
    print(digest)


if __name__ == "__main__":
    main()
