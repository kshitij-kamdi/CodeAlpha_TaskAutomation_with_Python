"""
Task Automation Script: Webpage Title Scraper
Automates scraping and saving webpage titles from a fixed URL.

Key Concepts Used:
- os: Directory and file path operations
- shutil: File operations (backup, copy)
- re: Regular expressions for title extraction
- requests: HTTP requests to fetch webpages
- File handling: Reading, writing, and managing files
"""

import os
import shutil
import re
import requests
from datetime import datetime


class WebpageScraperAutomation:
    """Automates the task of scraping and saving webpage titles."""
    
    def __init__(self, output_dir="scraped_data"):
        """Initialize the scraper with configuration."""
        self.output_dir = output_dir
        self.titles_file = os.path.join(output_dir, "titles.txt")
        self.log_file = os.path.join(output_dir, "scraper_log.txt")
        self.backup_dir = os.path.join(output_dir, "backups")
        
        # Create necessary directories
        self._setup_directories()
    
    def _setup_directories(self):
        """Create output and backup directories if they don't exist."""
        os.makedirs(self.output_dir, exist_ok=True)
        os.makedirs(self.backup_dir, exist_ok=True)
        print(f"[OK] Directories initialized: {self.output_dir}")
    
    def _log_action(self, message):
        """Log actions to both console and log file."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] {message}"
        print(log_message)
        
        with open(self.log_file, "a") as log:
            log.write(log_message + "\n")
    
    def scrape_title(self, url):
        """
        Fetch a webpage and extract its title using regex.
        
        Args:
            url (str): The webpage URL to scrape
            
        Returns:
            str: The extracted title, or None if extraction fails
        """
        try:
            # Fetch the webpage
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            }
            response = requests.get(url, timeout=10, headers=headers)
            response.raise_for_status()
            
            # Extract title using regex
            # Matches <title>...content...</title>
            title_match = re.search(r'<title[^>]*>([^<]+)</title>', response.text, re.IGNORECASE)
            
            if title_match:
                title = title_match.group(1).strip()
                self._log_action(f"[OK] Title extracted from {url}: '{title}'")
                return title
            else:
                self._log_action(f"[ERROR] No title tag found in {url}")
                return None
                
        except requests.exceptions.RequestException as e:
            self._log_action(f"[ERROR] Error fetching {url}: {str(e)}")
            return None
        except Exception as e:
            self._log_action(f"[ERROR] Unexpected error while scraping {url}: {str(e)}")
            return None
    
    def _backup_existing_file(self):
        """Create a backup of the existing titles file."""
        if os.path.exists(self.titles_file):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = os.path.join(
                self.backup_dir, 
                f"titles_backup_{timestamp}.txt"
            )
            shutil.copy2(self.titles_file, backup_file)
            self._log_action(f"[OK] Backup created: {backup_file}")
    
    def save_title(self, title, url):
        """
        Save the scraped title to a file with metadata.
        
        Args:
            title (str): The title to save
            url (str): The source URL
        """
        if not title:
            return
        
        # Create backup before writing
        self._backup_existing_file()
        
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            entry = f"[{timestamp}] {url}\n Title: {title}\n" + "-" * 50 + "\n"
            
            # Append to file
            with open(self.titles_file, "a", encoding="utf-8") as file:
                file.write(entry)
            
            self._log_action(f"[OK] Title saved to {self.titles_file}")
            
        except IOError as e:
            self._log_action(f"[ERROR] Error saving title: {str(e)}")
    
    def get_saved_titles(self):
        """Read and display all saved titles."""
        if not os.path.exists(self.titles_file):
            self._log_action("[ERROR] No saved titles found")
            return []
        
        try:
            with open(self.titles_file, "r", encoding="utf-8") as file:
                content = file.read()
            
            self._log_action(f"[OK] Retrieved titles from {self.titles_file}")
            return content
            
        except IOError as e:
            self._log_action(f"[ERROR] Error reading titles: {str(e)}")
            return []
    
    def cleanup_old_backups(self, keep_count=5):
        """
        Remove old backup files, keeping only the most recent ones.
        
        Args:
            keep_count (int): Number of backups to keep
        """
        if not os.path.exists(self.backup_dir):
            return
        
        backups = sorted(
            os.listdir(self.backup_dir),
            reverse=True
        )
        
        for old_backup in backups[keep_count:]:
            old_backup_path = os.path.join(self.backup_dir, old_backup)
            try:
                os.remove(old_backup_path)
                self._log_action(f"[OK] Removed old backup: {old_backup}")
            except OSError as e:
                self._log_action(f"[ERROR] Error removing backup: {str(e)}")
    
    def run_automation(self, urls):
        """
        Execute the complete automation workflow.
        
        Args:
            urls (list): List of URLs to scrape
        """
        self._log_action(f"Starting automation task for {len(urls)} URL(s)...")
        
        for url in urls:
            title = self.scrape_title(url)
            if title:
                self.save_title(title, url)
        
        # Cleanup old backups
        self.cleanup_old_backups(keep_count=5)
        
        self._log_action("Automation task completed!")
        
        # Display saved titles
        print("\n" + "=" * 50)
        print("SAVED TITLES:")
        print("=" * 50)
        print(self.get_saved_titles())


def main():
    """Main entry point for the task automation script."""
    
    # Initialize the scraper
    scraper = WebpageScraperAutomation(output_dir="scraped_data")
    
    # List of URLs to scrape (fixed URLs for automation)
    urls_to_scrape = [
        "https://www.python.org",
        "https://www.github.com",
        "https://www.wikipedia.org",
    ]
    
    # Run the automation
    scraper.run_automation(urls_to_scrape)


if __name__ == "__main__":
    main()
