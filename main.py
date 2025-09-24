import requests

# Thay bằng Page Access Token lấy trong app
PAGE_ACCESS_TOKEN = "EAALjJQUJeaUBPjIsl2cVZBe45vlYDHFoibttkp8mcblmcPISF94jxgaAtHVSZBBOanBCTJo68TaVQkR6CExRzN1byfV39bFAuRublQsyIZAIhPaD8R0O3B6ZAc4YVoiYymsYVpMUEflZAYZAKsKEvtFoFKcZA0JU6hBH9RmtQYqkIZCvXXmY9BKuSJZCJiZC8364kzgZCW9LMUZA"

# ID của người nhận (PSID - người chat với page)
RECIPIENT_ID = "24590436663949891"

url = f"https://graph.facebook.com/v20.0/me/messages?access_token={PAGE_ACCESS_TOKEN}"

payload = {
    "recipient": {"id": RECIPIENT_ID},
    "message": {"text": "Xin chào! Đây là tin nhắn test từ Python 🚀"}
}

resp = requests.post(url, json=payload)

print("Status:", resp.status_code)
print("Response:", resp.json())
