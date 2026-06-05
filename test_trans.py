import json
import urllib.request
import urllib.parse

def translate(text):
    url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=zh-CN&dt=t&q=" + urllib.parse.quote(text)
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    response = urllib.request.urlopen(req)
    result = json.loads(response.read().decode('utf-8'))
    return "".join([x[0] for x in result[0]])

print(translate("Hello world! Trying out a translation script."))
