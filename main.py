# main.py
"""
Main menu to run parts of the automation suite.
This keeps a simple CLI so you can choose which tool to run.
"""
import sys
from pathlib import Path
from excel_automation import load_table, clean_dataframe, summarize_dataframe, save_table
from file_organizer import organize_folder
from web_scraper import scrape_quotes, save_quotes_csv
from email_automation import send_email

def menu():
    print("Python Automation Suite")
    print("1. Excel/CSV Automation")
    print("2. File Organizer (dry run)")
    print("3. Web Scraper (quotes)")
    print("4. Email Automation (send test)")
    print("5. Exit")
    choice = input("Choose an option (1-5): ").strip()
    return choice

def run_excel():
    inp = input("Enter path to CSV/XLSX (e.g., data/input.csv): ").strip()
    out = input("Enter output path (e.g., data/cleaned.csv): ").strip()
    fill = input("Fill NA with (leave blank for no fill): ").strip()
    fill_value = None if fill == "" else fill
    df = load_table(inp)
    cleaned = clean_dataframe(df, fill_na_with=fill_value)
    summary = summarize_dataframe(cleaned)
    print("Summary:", summary)
    save_table(cleaned, out)
    print("Saved cleaned file to", out)

def run_organizer():
    folder = input("Enter folder path to organize (e.g., Downloads): ").strip()
    dry = input("Dry run? (y/n): ").strip().lower() != "n"
    actions = organize_folder(folder, dry_run=dry)
    for src, dst in actions:
        print(f"{src} -> {dst}")
    if dry:
        print("Dry run complete. Run with --run in CLI or set Dry run to n to actually move files.")

def run_scraper():
    pages = input("How many pages to scrape (1-5 recommended): ").strip()
    try:
        pages = int(pages)
    except:
        pages = 2
    quotes = scrape_quotes(max_pages=pages)
    out = input("Output CSV path (e.g., data/quotes.csv): ").strip()
    save_quotes_csv(quotes, out)
    print(f"Scraped {len(quotes)} quotes. Saved to {out}")

def run_email():
    to_addr = input("Recipient email (leave blank to send to your address): ").strip()
    subject = input("Subject: ").strip() or "Test email from automation suite"
    body = input("Message body: ").strip() or "Hello — this is a test email."
    attach = input("Attachment path (leave blank for none): ").strip() or None
    if to_addr == "":
        to_addr = None
    try:
        send_email(subject, body, to_addrs=to_addr, attachment_path=attach)
        print("Email sent (or attempted).")
    except Exception as e:
        print("Failed to send email:", e)

def main():
    while True:
        choice = menu()
        if choice == "1":
            run_excel()
        elif choice == "2":
            run_organizer()
        elif choice == "3":
            run_scraper()
        elif choice == "4":
            run_email()
        elif choice == "5":
            print("Goodbye.")
            sys.exit(0)
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
