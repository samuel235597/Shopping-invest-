# Shopping-invest-

This project contains a Python script to automate the process of finding and organizing contact information for potential leads from a list of user-provided URLs.

## Setup

1.  **Install Dependencies:**

    Install the required Python packages using pip and the `requirements.txt` file:

    ```bash
    pip install -r requirements.txt
    ```

2.  **Create a URL List:**

    Create a text file (e.g., `urls.txt`) and add one URL per line. These are the URLs the script will scrape.

3.  **Run the Script:**

    Execute the `search_leads.py` script with the path to your URL file as a command-line argument:

    ```bash
    python search_leads.py urls.txt
    ```

    The script will visit each URL in the file, extract contact information, and populate the `leads_template.csv` file with the findings. It will also skip any URLs that have already been processed.

4.  **View the Results:**

    Open the `leads_template.csv` file to view the collected leads, which are classified based on the quality of the contact information found.

## Files

*   `search_leads.py`: The main Python script for web scraping and lead generation.
*   `leads_template.csv`: A CSV file for storing the collected leads.
*   `requirements.txt`: A file listing the Python dependencies.
*   `message_templates.md`: A file containing message templates for outreach.
