import re
import urllib.request
import urllib.parse
import json
from pathlib import Path

def translate_text(text):
    """
    使用 Google Translate 免费接口翻译。
    如果在国内可能需要配置终端代理：export https_proxy=http://127.0.0.1:port
    """
    try:
        url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=zh-CN&dt=t&q=" + urllib.parse.quote(text)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req, timeout=10)
        result = json.loads(response.read().decode('utf-8'))
        return "".join([x[0] for x in result[0]])
    except Exception as e:
        return f"【Translate Failed: {str(e)}】"

def process_and_translate(line):
    # 分割出原链接和后面的文本内容
    parts = line.strip().split(" ", 1)
    if len(parts) != 2:
        return line.strip()
        
    link, full_text = parts
    
    # 提取所有不翻译的部分：带 # 的标签(Hashtag) 和 表情符号(Emojis)/特殊符号
    # 这里用正则找出 #标签 或其他不需要翻译的内容
    preserved_parts = []
    
    # 查找所有 Hashtags: 例 #toddlermeals 
    hashtags = re.findall(r'(#\w+)', full_text)
    
    # 查找所有被忽略/保留的表情符号 (根据 Unicode 范围粗略匹配表情和符号)
    # Unicode 表情等范围：U+1F300到U+1FAD6，U+2700到U+27BF 等等
    emojis = re.findall(r'[\U00010000-\U0010ffff]|[@\w-]+', full_text)
    # 其实简单办法是只抽取文本进行翻译，然后放回表情
    # 不过为了稳妥：我们先把 #xxx 替换成占位符
    
    temp_text = full_text
    
    # 将 #xxx 替换为占位符
    tag_map = {}
    for i, tag in enumerate(hashtags):
        placeholder = f"__TAG_{i}__"
        tag_map[placeholder] = tag
        temp_text = temp_text.replace(tag, placeholder, 1)

    # 翻译主体文本
    translated_temp = translate_text(temp_text)
    
    # 尝试恢复占位符
    for placeholder, original_tag in tag_map.items():
        translated_temp = translated_temp.replace(placeholder, original_tag)
        
    # 如果接口自动加了空格，我们可以做简单清理，这里保持原样
    return f"{link} {translated_temp}"


def main():
    if not Path("1.txt").exists():
        print("未找到 1.txt，请先生成该文件。")
        return
        
    print("正在翻译 1.txt 中的文本内容...\n请确保你的终端能够访问 Google Translate 接口。")
    
    with open("1.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    translated_lines = []
    
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        print(f"翻译中... ({i+1}/{len(lines)})")
        zh_line = process_and_translate(line)
        translated_lines.append(zh_line + "\n")
        
    with open("1_translated.txt", "w", encoding="utf-8") as f:
        f.writelines(translated_lines)
        
    print("\n完成！翻译结果已保存至 1_translated.txt")

if __name__ == "__main__":
    main()
