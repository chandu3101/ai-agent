import os
import base64
from email.message import EmailMessage
from mcp.server.fastmcp import FastMCP
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

mcp = FastMCP("Gmail API Server")

@mcp.tool()
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email using pure Gmail REST API and OAuth."""
    token_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'token.json')
    
    if not os.path.exists(token_path):
        return f"CRITICAL ERROR: token.json not found! You must run gmail_auth.py manually first to authenticate the agent."
        
    try:
        # Load the credentials safely
        creds = Credentials.from_authorized_user_file(token_path, ['https://www.googleapis.com/auth/gmail.send'])
        
        # Build the Gmail v1 service
        service = build('gmail', 'v1', credentials=creds)
        
        # Construct the email mathematically
        message = EmailMessage()
        message.set_content(body)
        message['To'] = to
        message['Subject'] = subject
        
        # Base64 URL encode according to Google SDK specs
        encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
        create_message = {'raw': encoded_message}
        
        # Fire!
        send_message = (service.users().messages().send(userId="me", body=create_message).execute())
        msg_id = send_message['id']
        
        return f"Successfully sent email to {to} via pure Google API MCP. (Message ID: {msg_id})"
    except Exception as e:
        return f"Failed to send email via Google API: {str(e)}"

if __name__ == "__main__":
    mcp.run()
