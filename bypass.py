import re
import sys

try:
    import pyperclip
    import webbrowser

except ModuleNotFoundError:
    sys.exit("Please install required modules 'pip install -r requirements.txt'")

url = str(input("Scribd URL: "))

link_format = r"^https://www.scribd.com/document/[0-9]{9}/.+$"

if re.match(link_format, url):

    document_id = re.split(r"https://www.scribd.com/document/", url)[1]
    document_id = re.split(r"/", document_id)[0]

    bypass_url = f"https://www.scribd.com/embeds/{document_id}/content?start_page=1&view_mode=scroll"
    
    # Try to copy to clipboard, but continue if it fails (e.g., in Docker)
    try:
        pyperclip.copy(bypass_url)
        pyperclip.paste()
        print(f"Link copied to clipboard: {bypass_url}")
    except (pyperclip.PyperclipException, OSError):
        print(f"Bypass URL: {bypass_url}")
        print("(Clipboard functionality not available)")

    open_consent = str(input("Do you want to open the link in your browser? (Y/N): ")).capitalize()

    if open_consent == "Y":

        print("Opening link in your default browser...")
        try:
            webbrowser.open(bypass_url)
            sys.exit("Link opened in your default browser.")
        except (webbrowser.Error, OSError):
            print("Browser functionality not available in this environment.")
            print(f"Please manually open: {bypass_url}")
            sys.exit()

    else:
        sys.exit("Thank you for trying Scribd-Bypass!")

else:
    sys.exit("Invalid Scribd URL, Please try again.")
