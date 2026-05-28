from playwright.sync_api import sync_playwright
#from playwright import install as playwright_install
import pandas as pd
import time
import json
import os
import subprocess
import sys

def scrape_youtube_comments(folder_path, VIDEO_URL, MAX_COMMENTS, log_output):
    """
    Scrape YouTube comments from a video URL
    
    Args:
        folder_path: Path to save output files
        VIDEO_URL: YouTube video URL
        MAX_COMMENTS: Maximum number of comments to scrape
    """
    
    # Ensure output folder exists
    os.makedirs(folder_path, exist_ok=True)
    
    comments_data = []

    try:
        log_output("Checking for Playwright browsers...")
        # Try to install browsers if needed
        try:
            #playwright_install()
            log_output("Playwright browsers ready")
        except Exception as e:
            log_output(f"Browser check: {e}")
        
        log_output("Launching browser...")
        with sync_playwright() as p:

            browser = p.chromium.launch(
                channel="chrome",
                headless=True
            )

            page = browser.new_page()
            
            log_output(f"Loading URL: {VIDEO_URL}")
            page.goto(
                VIDEO_URL,
                timeout=60000
            )

            # Wait for page load
            log_output("Waiting for page to load...")
            page.wait_for_timeout(5000)

            # Scroll to comments section
            log_output("Scrolling to comments...")
            page.mouse.wheel(0, 500)

            page.wait_for_timeout(5000)

            last_height = 0

            while len(comments_data) < MAX_COMMENTS:

                # Get comments
                comments = page.query_selector_all(
                    "#content-text"
                )

                usernames = page.query_selector_all(
                    "#author-text span"
                )

                likes = page.query_selector_all(
                    "#vote-count-middle"
                )

                times = page.query_selector_all(
                    "yt-formatted-string.published-time-text a"
                )

                current_count = len(comments)

                log_output(f"Loaded comments: {current_count}")

                for i in range(current_count):

                    try:

                        comment_text = comments[i].inner_text()

                        username = (
                            usernames[i].inner_text()
                            if i < len(usernames)
                            else ""
                        )

                        like_count = (
                            likes[i].inner_text()
                            if i < len(likes)
                            else "0"
                        )

                        comment_time = (
                            times[i].inner_text()
                            if i < len(times)
                            else ""
                        )

                        data = {
                            "username": username,
                            "comment": comment_text,
                            "likes": like_count,
                            "time": comment_time
                        }

                        if data not in comments_data:
                            comments_data.append(data)

                    except Exception as e:
                        log_output(f"Error extracting comment {i}: {e}")

                # Stop condition
                if current_count == last_height:
                    log_output("No new comments loaded, stopping.")
                    break

                last_height = current_count

                # Scroll more
                log_output("Scrolling for more comments...")
                page.mouse.wheel(0, 8000)

                page.wait_for_timeout(3000)

            log_output("Closing browser...")
            browser.close()
            
    except Exception as e:
        log_output(f"Error during scraping: {e}")
        raise

    # Save CSV
    log_output(f"Saving {len(comments_data)} comments to CSV...")
    try:
        timestamp = time.strftime("_%Y%m%d-%H%M%S")
        csv_path = os.path.join(folder_path, f"youtube_comments{timestamp}.csv")
        
        df = pd.DataFrame(comments_data)
        df.to_csv(
            csv_path,
            index=False,
            encoding="utf-8-sig"
        )
        log_output(f"CSV saved: {csv_path}")
        
    except Exception as e:
        log_output(f"Error saving CSV: {e}")
        raise

    # Save JSON
    log_output(f"Saving JSON file...")
    try:
        timestamp = time.strftime("_%Y%m%d-%H%M%S")
        json_path = os.path.join(folder_path, f"youtube_comments{timestamp}.json")
        
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(
                comments_data,
                f,
                ensure_ascii=False,
                indent=4
            )
        log_output(f"JSON saved: {json_path}")
        
    except Exception as e:
        log_output(f"Error saving JSON: {e}")
        raise
    
    log_output("✓ Scraping completed successfully!")