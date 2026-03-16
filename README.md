# AptTransTool

#### 介绍
将Awakened POE trade中的stats.ndjson及items.ndjson翻译成国服简体中文

#### 软件架构
python


#### 使用方法

1.  运行translateStats.py 生成 ./locales/zh_CN/stats.ndjson
2.  运行translateItems.py 生成 ./locales/zh_CN/items.ndjson



#### 资源文件
1.  Res/locales/zh_CN/StatDescriptions/*
    来自poe Bundles2 文件，包括了大部分游戏内的词缀。

2.  Res\locales\zh_CN/items.json
    来自 poe.game.qq.com/api/trade/data/items.json，包括了所有中文物品名称

3.  Res\locales\zh_CN/items.ndjson
    来自 上个版本的items.ndjson

4.  Res\locales\zh_CN/stats.json
    来自 poe.game.qq.com/api/data/stats.json，包括了所有中文词缀

5.  Res\locales\zh_CN/trade.json
    来自poedb.tw，包括了部分中英文对照翻译

6.  Res\locales\zh_CN/tradeStatsCache.json
    临时文件

7.  Res/PoeItemData/*
    来自 poe Bundles2 文件

8.  Res/testRes/*
    用于测试的文件

9.  Res/items.ndjson
10. Res/stats.ndjson
    来自Awakened PoE Trade，为翻译目标文件
