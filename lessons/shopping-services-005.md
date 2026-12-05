# 购买日用品任务 · A List for the Shared Room

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-005",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "购买日用品任务",
  "titleEnglish": "A List for the Shared Room",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "按清单和预算购买日用品",
    "区分一包数量与单件需求"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "reading"
  ],
  "status": "published",
  "rights": "original",
  "license": "Owner-authorized original educational content for official EnglishLearningStudio distribution and personal App use; independent teaching review pending.",
  "extensions": {
    "authoring": "individually-authored-owner-release",
    "humanReview": "pending",
    "publicationAuthorization": "owner-20261205",
    "audience": "adult"
  }
}
```

```els-block
{
  "id": "context",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "你为社区共享房间购买虚构日用品，总预算15英镑。图表显示包装与价格，按需求算包数而非只看商品名。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Buy only what is on the list\n\nThe shared room needs four cloths, one bottle of washing-up liquid and two notebooks. Cloths come in packs of two for £3 a pack. Washing-up liquid is £2 a bottle. Notebooks are £2 each. You have £15. There are also large towels for £5, but they are not on the list. Check the pack size before paying so you bring enough cloths.\n\n共享房间需要四块抹布、一瓶洗洁精和两本笔记本。抹布两块一包，每包3；洗洁精每瓶2；本子每本2。预算15。另有大毛巾5，但不在清单。付款前核对包装数量，确保抹布足够。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/shopping-services-005.png",
  "alt": "日用品价格表：抹布每包两块3英镑，洗洁精每瓶2，本子每本2，大毛巾每条5但不需要。需求四抹布一瓶两本，预算15。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "pack是包装单位，four cloths不等于four packs。本题每包两块，所以四块需要two packs。a bottle of用于一瓶液体，each强调单件价格。on the list说明所需项目，not on the list表示未要求，不应只因有余额自动购买。清点时先按需求算数量，再按包装和单价算总额。",
  "examples": [
    {
      "english": "We need two packs of cloths.",
      "chinese": "我们需要两包抹布。"
    },
    {
      "english": "One bottle of washing-up liquid, please.",
      "chinese": "一瓶洗洁精。"
    },
    {
      "english": "The towel is not on our list.",
      "chinese": "毛巾不在清单上。"
    }
  ]
}
```

```els-block
{
  "id": "check-01",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "四块抹布需要买多少包？",
  "choices": [
    {
      "id": "option-1",
      "text": "One pack"
    },
    {
      "id": "option-2",
      "text": "Two packs"
    },
    {
      "id": "option-3",
      "text": "Four packs"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "每包两块，两包得到四块，符合清单。四包会变成八块，一包只有两块；需求中的块数和包装中的包数不能直接混同。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "按清单购买合计多少？",
  "choices": [
    {
      "id": "option-1",
      "text": "£9"
    },
    {
      "id": "option-2",
      "text": "£12"
    },
    {
      "id": "option-3",
      "text": "£15"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "两包抹布6，加一瓶洗洁精2，再加两本本子4，共12。15是预算上限，不是必须花完的金额，清单也没有毛巾。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写一条给同行朋友的购买说明，列明两包抹布共四块、一瓶洗洁精、两本本子及总额，并说明不买毛巾，不把包数与块数混用。",
  "successCriteria": [
    "两包四块",
    "其余数量准确",
    "总额12不买毛巾"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please buy two packs of cloths, which gives us four cloths, one bottle of washing-up liquid and two notebooks. The total should be twelve pounds. We don't need a towel because it isn't on the list.",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "看图向店员说完整采购数量，再向同伴解释为什么四块只需两包。",
  "successCriteria": [
    "单位清楚",
    "计算有依据",
    "不添加清单外项目"
  ],
  "referenceTurnIds": []
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：活动需要六支笔和三本册子，笔三支一包每包4，册子每本1，总预算12。写采购数量与合计，不沿用日用品数量或单位。",
  "successCriteria": [
    "两包六笔",
    "三本册子",
    "总额11预算12"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We need two packs of pens because each pack has three pens. Please also buy three booklets at one pound each. The total is eleven pounds, within our twelve-pound budget. We don't need any extra items.",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上图表回答：四块抹布为什么不是四包？预算15是否代表总价15？核对每包两块、实际总价12。把所需件数、包装数和单价分别写下，再算一次。明天用笔和册子新数据做采购说明，检查每个数字旁是否有明确单位；有剩余预算时也先按任务购买，不擅自添加别人没有要求的物品。"
}
```
