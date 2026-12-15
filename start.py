import requests

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

resp = requests.get("https://www.baidu.com", headers=headers, timeout=10, verify=False)
print("状态码：", resp.status_code)
print("页面内容前300字符：")
print(resp.text[:300])