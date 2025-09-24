import requests

PAGE_ACCESS_TOKEN = "EAALjJQUJeaUBPjIsl2cVZBe45vlYDHFoibttkp8mcblmcPISF94jxgaAtHVSZBBOanBCTJo68TaVQkR6CExRzN1byfV39bFAuRublQsyIZAIhPaD8R0O3B6ZAc4YVoiYymsYVpMUEflZAYZAKsKEvtFoFKcZA0JU6hBH9RmtQYqkIZCvXXmY9BKuSJZCJiZC8364kzgZCW9LMUZA"
GRAPH_VER = "v16.0"   # hoặc version hiện hành

# 1) Lấy danh sách conversations
url = f"https://graph.facebook.com/{GRAPH_VER}/me/conversations"
params = {
    "access_token": PAGE_ACCESS_TOKEN,
    "fields": "id,participants,snippet,updated_time"
}
r = requests.get(url, params=params)
data = r.json()
print("Conversations status:", r.status_code)
for conv in data.get("data", []):
    conv_id = conv.get("id")
    parts = conv.get("participants", {}).get("data", [])
    print("Conv:", conv_id, "Participants:")
    for p in parts:
        print("  -", p.get("id"), p.get("name"))

# Thường participants sẽ có Page và user; lọc id khác Page để tìm PSID
