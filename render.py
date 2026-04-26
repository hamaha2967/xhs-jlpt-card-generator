from playwright.sync_api import sync_playwright
import os

def render_xhs_image(json_data: dict, output_filename: str):
    # 1. 将 Examples 列表转换为 HTML 块
    examples_html = ""
    for ex in json_data.get("examples", []):
        examples_html += f"<div class='example-box'>{ex}</div>"

    # 2. 读取并替换模板内容
    with open("template.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    
    html_content = html_content.replace("{{TITLE}}", json_data.get("title", ""))
    html_content = html_content.replace("{{MEANING}}", json_data.get("meaning", ""))
    html_content = html_content.replace("{{CONNECTION}}", json_data.get("connection", ""))
    html_content = html_content.replace("{{EXAMPLES}}", examples_html)

    # 3. 将临时 HTML 写入文件
    temp_html_path = os.path.abspath("temp_render.html")
    with open(temp_html_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    # 4. 使用 Playwright 截图
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(
            viewport={"width": 900, "height": 1200}, # 严格控制输出尺寸
            device_scale_factor=2 # 视网膜屏幕倍率，保证文字高清不发虚
        )
        
        # 加载本地 HTML
        page.goto(f"file://{temp_html_path}")
        
        # 截图保存
        page.screenshot(path=output_filename, type="jpeg", quality=90)
        browser.close()
    
    # 清理临时文件
    os.remove(temp_html_path)
    print(f"✅ 图片已生成: {output_filename}")

if __name__ == "__main__":
    # 模拟从第一步拿到的 JSON 数据
    mock_data = {
  "title": "当て嵌まる（あてはまる）",
  "meaning": "符合 / 适用 / 属于某种情况 / 对得上、本质就是：把规则 / 条件 / 定义 / 情况套进去，看能不能成立。",
  "connection": "名词 + に当てはまる",
  "examples": [
    "この条件に当てはまる人は応募できます。符合这个条件的人可以报名。",
    "その説明は事実に当てはまらない。那个说明不符合事实。"
  ]
    }
    render_xhs_image(mock_data, "xhs_post_01.jpg")