# 描述房间与家具 · A Small Room That Works

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-002",
  "revision": 2,
  "categoryId": "home-living",
  "title": "描述房间与家具",
  "titleEnglish": "A Small Room That Works",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "描述房间里有或没有的家具",
    "用简单信息区分房间用途"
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
  "markdown": "阅读Asha为朋友准备的客房说明。任务是准确介绍空间，而不是把没有写出的设施当作已有设施。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## The guest room\n\nOur guest room is small, but it is light. There is a bed, a desk and one chair. There are two shelves for your books. There isn't a television. The desk is for reading or work. There is a lamp on it. The bathroom is next to the room. Please leave your shoes by the door.\n\n我们的客房很小，但很明亮。里面有一张床、一张书桌和一把椅子。有两个架子可以放书，没有电视。书桌可用于阅读或工作，上面有盏灯。浴室在房间旁边。请把鞋放在门边。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "There is用于单数事物，There are用于复数事物，表达某处有什么。否定单数用There isn't；不必把每件家具都用have来表达。a desk是一张书桌，two shelves是两个架子，shelf的复数拼写变化要留意。There is a lamp on it中的it指前句的desk，代词需要结合前文理解。",
  "examples": [
    {
      "english": "There is a chair.",
      "chinese": "有一把椅子。"
    },
    {
      "english": "There are two shelves.",
      "chinese": "有两个架子。"
    },
    {
      "english": "There isn't a television.",
      "chinese": "没有电视。"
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
  "prompt": "客房里没有哪件物品？",
  "choices": [
    {
      "id": "option-1",
      "text": "A desk"
    },
    {
      "id": "option-2",
      "text": "A television"
    },
    {
      "id": "option-3",
      "text": "A lamp"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "原文用否定句There isn't a television直接说明没有电视。书桌和灯都明确存在，不能把small理解成什么家具都没有。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "There is a lamp on it中的it指什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The bathroom"
    },
    {
      "id": "option-2",
      "text": "The door"
    },
    {
      "id": "option-3",
      "text": "The desk"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "前一句介绍书桌用途，后一句接着说它上面有灯，因此it指desk。浴室和门出现在后面的句子里，不能充当前面这个代词的指代对象。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "朋友问客房能不能看书、有没有电视。根据材料写一段答复，至少说两件已有家具、一项没有的设施和可以看书的原因，不擅自增加设备。",
  "successCriteria": [
    "两件已有家具",
    "正确否定电视",
    "灯或书桌支持阅读"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "There is a desk and a chair in the guest room. There is a lamp on the desk. You can read there. There isn't a television.",
  "minimumWords": 20,
  "maximumWords": 45
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用四句话带朋友参观虚构房间，说两件有的物品、一件没有的物品及一个用途。",
  "successCriteria": [
    "正确使用is和are",
    "至少一个否定句",
    "用途与物品对应"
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
  "prompt": "新情境：你的共享工作室有一张大桌子、三把椅子和两盏灯，没有床。给来画画的朋友写空间介绍，不把工作室描述成可以住宿的房间。",
  "successCriteria": [
    "一张桌子用is",
    "三把椅子用are",
    "没有床"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "There is a big table in our studio. There are three chairs and two lamps. We can draw here. There isn't a bed in the studio.",
  "minimumWords": 20,
  "maximumWords": 45
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看原文回答：客房有几把椅子？灯在哪里？答案分别是一把、在书桌上。再用否定句说清没有电视，避免遗漏isn't。为什么two shelves要用There are？请给出数量依据。第二天换成你熟悉或虚构的工作空间，写两项设施和一项缺少的设施，再口头说明空间的用途；不要简单照搬客房里的家具清单。"
}
```
