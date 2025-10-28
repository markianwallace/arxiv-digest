#!/usr/bin/env python3
"""
arXiv Weekly Digest - Fetches titles from arXiv RSS feeds and emails a weekly summary.

This script fetches the RSS feeds for Biological Physics and Quantitative Biology,
extracts paper titles and IDs from the last 7 days, and sends a single email digest.
"""

import feedparser
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
import os
import sys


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


def send_email(recipient: str, subject: str, body: str, 
               smtp_server: str, smtp_port: int, 
               sender_email: str, sender_password: str) -> None:
    """
    Send an email using SMTP.

    Args:
        recipient: Email address to send to
        subject: Email subject line
        body: Email body text
        smtp_server: SMTP server address
        smtp_port: SMTP server port
        sender_email: Sender's email address
        sender_password: Sender's email password or app password
    """
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient
    msg['Subject'] = subject
    
    msg.attach(MIMEText(body, 'plain'))
    
    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)


def main() -> None:
    """
    Main function to orchestrate fetching feeds and sending email.
    """
    BIO_PHYSICS_FEED = "https://rss.arxiv.org/rss/physics.bio-ph"
    QUANT_BIO_FEED = "https://rss.arxiv.org/rss/q-bio"
    
    recipient = os.environ.get('RECIPIENT_EMAIL')
    sender_email = os.environ.get('SENDER_EMAIL')
    sender_password = os.environ.get('SENDER_PASSWORD')
    smtp_server = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.environ.get('SMTP_PORT', '587'))
    
    if not all([recipient, sender_email, sender_password]):
        print("Error: Missing required environment variables")
        print("Required: RECIPIENT_EMAIL, SENDER_EMAIL, SENDER_PASSWORD")
        sys.exit(1)
    
    print(f"Fetching Biological Physics feed...")
    bio_physics_papers = fetch_arxiv_feed(BIO_PHYSICS_FEED)
    print(f"Found {len(bio_physics_papers)} papers")
    
    print(f"Fetching Quantitative Biology feed...")
    quant_bio_papers = fetch_arxiv_feed(QUANT_BIO_FEED)
    print(f"Found {len(quant_bio_papers)} papers")
    
    digest = format_digest(bio_physics_papers, quant_bio_papers)
    
    subject = f"arXiv Weekly Digest - {datetime.now().strftime('%Y-%m-%d')}"
    
    print(f"Sending email to {recipient}...")
    send_email(recipient, subject, digest, smtp_server, smtp_port, 
               sender_email, sender_password)
    print("Email sent successfully!")


if __name__ == "__main__":
    main()
