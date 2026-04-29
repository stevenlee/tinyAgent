import smtplib
import imaplib
import email
from email.header import decode_header
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from langchain_core.tools import tool
import os

EMAIL_IMAP_SERVER = os.getenv("EMAIL_IMAP_SERVER", "imap.gmail.com")
EMAIL_SMTP_SERVER = os.getenv("EMAIL_SMTP_SERVER", "smtp.gmail.com")
EMAIL_ACCOUNT = os.getenv("EMAIL_ACCOUNT", "")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "")

@tool
def send_email(inputs: str) -> str:
    """Use this tool to send an email. 
    The input MUST be a single string separated by '|' in the exact format: to_email|subject|body.
    For example: example@gmail.com|Meeting|Let's meet tomorrow.
    """
    parts = inputs.split('|')
    if len(parts) < 3:
        return "Error: input must be exactly to_email|subject|body separated by |"
    
    to_email = parts[0].strip()
    subject = parts[1].strip()
    body = '|'.join(parts[2:]).strip()

    if not EMAIL_ACCOUNT or not EMAIL_PASSWORD:
        return "Error: Email account or password is not configured in .env."

    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_ACCOUNT
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain', 'utf-8'))

        # 連線至 SMTP 伺服器 (以 TLS 為例)
        server = smtplib.SMTP(EMAIL_SMTP_SERVER, 587)
        server.starttls()
        server.login(EMAIL_ACCOUNT, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        return f"Email successfully sent to {to_email}"
    except Exception as e:
        return f"Failed to send email: {str(e)}"

@tool
def check_recent_emails(limit: str = "3") -> str:
    """Use this tool to check/read the most recent emails in the inbox.
    Args:
        limit: Number of recent emails to fetch. Default is "3".
    """
    try:
        limit_val = int(limit)
    except ValueError:
        limit_val = 3

    if not EMAIL_ACCOUNT or not EMAIL_PASSWORD:
        return "Error: Email account or password is not configured in .env."

    try:
        mail = imaplib.IMAP4_SSL(EMAIL_IMAP_SERVER)
        mail.login(EMAIL_ACCOUNT, EMAIL_PASSWORD)
        mail.select("inbox")

        # 搜尋所有信件
        status, messages = mail.search(None, "ALL")
        if status != "OK":
            return "Failed to search emails."

        # 取得最後 limit 封信的 ID
        email_ids = messages[0].split()
        recent_ids = email_ids[-limit_val:]

        results = []
        for e_id in reversed(recent_ids):
            res, msg_data = mail.fetch(e_id, "(RFC822)")
            for response_part in msg_data:
                if isinstance(response_part, tuple):
                    msg = email.message_from_bytes(response_part[1])
                    
                    # 解析標題
                    subject, encoding = decode_header(msg["Subject"])[0]
                    if isinstance(subject, bytes):
                        subject = subject.decode(encoding if encoding else "utf-8")
                    
                    from_ = msg.get("From")
                    
                    # 解析內文
                    body = ""
                    if msg.is_multipart():
                        for part in msg.walk():
                            content_type = part.get_content_type()
                            if content_type == "text/plain":
                                body = part.get_payload(decode=True).decode(errors="ignore")
                                break
                    else:
                        body = msg.get_payload(decode=True).decode(errors="ignore")

                    results.append(f"From: {from_}\nSubject: {subject}\nBody Snippet: {body[:200]}...\n")
        
        mail.logout()
        
        if not results:
            return "Inbox is empty."
        return "\n---\n".join(results)
    except Exception as e:
        return f"Failed to fetch emails: {str(e)}"
