# from copyreg import constructor
# import string
from itemFix import genDuplateName, FIX
from tradeItems import loadTemplateItems, mergeItems
from utils import *

def createItemsFile(filePathName:str):
    template = loadTemplateItems()
    transDict = mergeItems()
    count = 0
    not_translated_items = []  # 新增：记录未翻译的物品
    gen = None
    
    for item in template:
        refName = item['refName']
        if refName in FIX['duplicate'].keys():
            if gen == None:
                gen = genDuplateName(refName)
            try:
                item["name"] = next(gen)
                count += 1
                continue
            except(StopIteration):
                gen = None
        else:
            gen = None

        text = transDict.get(refName)
        if text:
            item["name"] = text
            count += 1
        else:
            # 记录未翻译的物品
            not_translated_items.append(item)

    # 写入已翻译的物品文件
    ndJsonString = jsonToNdJson(template)
    with open("./locales/zh_CN/Items.ndjson", "w", encoding='utf8') as load_f:
        load_f.write(ndJsonString)
        print("./locales/zh_CN/items.ndjson, 找到", count, "条","未找到", len(template)-count,"条")
    
    # 如果有未翻译的物品，单独保存到另一个文件
    if not_translated_items:
        not_translated_ndjson = jsonToNdJson(not_translated_items)
        with open("./locales/zh_CN/untranslated_items.ndjson", "w", encoding='utf8') as untranslated_file:
            untranslated_file.write(not_translated_ndjson)
            print(f"未翻译的 {len(not_translated_items)} 个物品已保存到 ./locales/zh_CN/untranslated_items.ndjson")

createItemsFile("./locales/zh_CN/itemsDict.ndjson")