import re
import json
from utils import *

# load translation dict from ggpk file
def loadCsv(filePathName:str):
    with open(filePathName, 'r', encoding='utf8') as load_f:
        return load_f.read().splitlines()


def elem(line:str):
    ref = re.match(r'^Metadata.*?(?=,)',line)
    name = re.search(r'(?<=",\d,\d,").*(?=",Metadata)', line)
    if name == None:
        name = re.search(r'(?<=",\d,\d,).*(?=,Metadata)', line)
    return (ref.group(), name.group())


def itemsWithLines(lines:list):
    lines.pop(0)            # get rid of First line because it's usless
    if lines[-1] == "" : lines.pop()
    return dict(elem(line) for line in lines)


def loadGgpkItems():
    enDict = itemsWithLines(loadCsv("./Res/PoeItemData/en/BaseItemTypes.csv"))
    cnDict = itemsWithLines(loadCsv("./Res/PoeItemData/cn/BaseItemTypes.csv"))
    return {enDict[key]:cnDict[key] for key in cnDict if enDict.get(key)}


# load translation dict from poedb trade api file
# def loadPoedbTradeItems() -> dict:
#     with open("./Res/locales/zh_CN/trade.json", 'r', encoding='utf8') as load_f:
#         content = load_f.read().strip()
        
#         # 尝试修复 JSON 格式
#         if not content.startswith('['):
#             content = '[' + content  # 添加数组开始标记
#         if not content.endswith(']'):
#             content = content.rstrip(',') + ']'  # 添加数组结束标记并移除最后多余的逗号
        
#         try:
#             items = json.loads(content)
#             if isinstance(items, list):
#                 return {item["us"]: item["lang"] for item in items if "us" in item and "lang" in item}
#             else:
#                 print(f"Expected a list in trade.json, got {type(items)}")
#                 return {}
#         except json.JSONDecodeError as e:
#             print(f"JSON decode error in trade.json: {e}")
#             print("Please check that the trade.json file has proper JSON array format with [ ] brackets")
#             return {}
###trade.json提取函数优化，如无效请还原此行上面的函数###
def loadPoedbTradeItems() -> dict:
    with open("./Res/locales/zh_CN/trade.json", 'r', encoding='utf8') as load_f:
        content = load_f.read()
    
    import re
    
    # 匹配 "us":"xxx","lang":"yyy" 或 "us": "xxx", "lang": "yyy" 等各种格式
    pattern = r'"us"\s*:\s*"([^"]+)"[^}]*?"lang"\s*:\s*"([^"]+)"'
    matches = re.findall(pattern, content)
    
    result = {}
    for us_value, lang_value in matches:
        result[us_value] = lang_value
    
    print(f"从 trade.json 成功解析 {len(result)} 个翻译项")
    return result
# 
def loadTranslatedItems() -> dict:
        with open("./Res/locales/zh_CN/items.ndjson", 'r', encoding='utf8') as load_f:
            items = ndJsonToJson(load_f.read())
            return {item["refName"]:item["name"] for item in items}


def loadTemplateItems() -> dict:
        with open("./Res/items.ndjson", 'r', encoding='utf8') as load_f:
            return ndJsonToJson(load_f.read())


# merge all translation dicts to one dict
# def mergeItems():
#     ggpkDict = loadGgpkItems()
#     poeDbDict = loadPoedbTradeItems()
#     translatedDict = loadTranslatedItems()
#     return translatedDict | poeDbDict | ggpkDict
#### 不用items.ndjson尝试翻译，无效请还原上面的函数###
def mergeItems():
    ggpkDict = loadGgpkItems()
    poeDbDict = loadPoedbTradeItems()
    
    try:
        translatedDict = loadTranslatedItems()
    except FileNotFoundError:
        print("警告: 翻译缓存文件不存在，跳过加载")
        translatedDict = {}
    
    return translatedDict | poeDbDict | ggpkDict


def createTradeItemsCacheFile(langTag:str):
    items = mergeItems()
    fileNamePath = localesFilePath + LANGUAGE_DICT[langTag] + "/itemsCache.json"
    with open(fileNamePath, 'w', encoding='utf8') as save_f:
        save_f.write(json.dumps(items, ensure_ascii=False, separators=(',\n', ':')))
        print('File saved:', fileNamePath)


if __name__ == '__main__':
    createTradeItemsCacheFile('lang "Simplified Chinese"')