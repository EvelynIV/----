import jieba
import re
import requests as rq
import numpy as np
from PIL import Image
from wordcloud import WordCloud
from collections import Counter

headers = {
    "User-Agent": "Mozilla/5.0"
}

resp = rq.get(
    "https://www.chinanews.com.cn/",
    headers=headers,
    timeout=10
)

resp.encoding = "utf-8"

pattern = re.compile(r'[\u4e00-\u9fa5]+')
txt = "".join(pattern.findall(resp.text))

words = jieba.lcut(txt)

rwords = []

for word in words:
    if len(word) > 1:
        rwords.append(word)

word_counts = Counter(rwords)

top_words = dict(word_counts.most_common(30))

wordcloudImg = WordCloud(
    background_color="white",
    width=1000,
    height=800,
    font_path=r"C:\Windows\Fonts\simhei.ttf",
    max_words=30,
    max_font_size=250,
    min_font_size=40
).generate_from_frequencies(top_words)

wordcloudImg.to_file("news.png")

imObj = Image.open("news.png")
imObj.show()