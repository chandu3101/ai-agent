import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

# The scope allows sending emails on behalf of the user
SCOPES = ['https://www.googleapis.com/auth/gmail.send']

def get_auth_credentials():
    """Gets the credentials explicitly required by the Gmail API."""
    creds = None
    token_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'token.json')
    creds_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'credentials.json')
    
    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)
        
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("Token expired. Refreshing...")
            creds.refresh(Request())
        else:
            if not os.path.exists(creds_path):
                print(f"CRITICAL ERROR: File missing: {creds_path}")
                print("You MUST place your downloaded credentials.json file in the mcp_servers directory before continuing!")
                return None
            print("Opening browser for authentication...")
            flow = InstalledAppFlow.from_client_secrets_file(creds_path, SCOPES)
            creds = flow.run_local_server(port=0)
            
        # Save the credentials for the next run
        with open(token_path, 'w') as token:
            token.write(creds.to_json())
            print(f"Token saved to {token_path}")
            
    return creds

if __name__ == '__main__':
    print("--- Gmail MCP Server Headless Authenticator ---")
    get_auth_credentials()
    print("Authentication flow complete.")
