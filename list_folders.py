"""
list_folders.py
===============
Lists all folders in your Google Drive with their IDs.
Run this once to find source_folder_id and dest_folder_id for config.yaml
(used by organize_drive_photos.py).

Usage:
    python list_folders.py
    python list_folders.py vacation          # filter by name (case-insensitive)
"""

import sys
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]


def get_service():
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as f:
            f.write(creds.to_json())
    return build("drive", "v3", credentials=creds)


def list_folders(service, name_filter=None):
    query = "mimeType='application/vnd.google-apps.folder' and trashed=false"
    folders = []
    page_token = None

    while True:
        resp = service.files().list(
            q=query,
            pageSize=500,
            fields="nextPageToken, files(id, name, parents)",
            pageToken=page_token
        ).execute()
        folders.extend(resp.get("files", []))
        page_token = resp.get("nextPageToken")
        if not page_token:
            break

    if name_filter:
        folders = [f for f in folders if name_filter.lower() in f["name"].lower()]

    folders.sort(key=lambda f: f["name"].lower())
    return folders


def main():
    name_filter = sys.argv[1] if len(sys.argv) > 1 else None
    service = get_service()
    folders = list_folders(service, name_filter)

    if not folders:
        print("No folders found." + (f" (filter: '{name_filter}')" if name_filter else ""))
        return

    print(f"\n{'Folder Name':<50} {'ID'}")
    print("-" * 85)
    for f in folders:
        print(f"{f['name']:<50} {f['id']}")
    print(f"\nTotal: {len(folders)} folder(s)")


if __name__ == "__main__":
    main()
