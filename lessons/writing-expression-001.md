# 写个人基本资料 · Write a Short Personal Profile

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "writing-expression-001",
  "revision": 2,
  "categoryId": "writing-expression",
  "title": "写个人基本资料",
  "titleEnglish": "Write a Short Personal Profile",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "按目的选择简短个人资料",
    "用完整句连接姓名角色和兴趣"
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
  "markdown": "虚构成人读书会公开简介。练习可全部用虚构资料，不需要填写真实电话、住址或账号。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A Profile for a New Club\n\nMy name is Leila. I am a shop assistant, and I live near the town library. I enjoy short stories and quiet walks. I am new to this book club. On Sundays, I read with my friend Tom. He likes stories too. I want to meet other readers and talk about one book each month. This public profile does not include my home address or phone number.\n\nLeila是店员，住镇图书馆附近，喜欢短篇与安静散步，新入读书会，周日与Tom阅读，想结识读者每月谈一本。公开简介不含住址电话。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/writing-expression-001.png",
  "alt": "公开读书会简介可写虚构姓名角色、阅读兴趣、每月谈书目标；不用私人电话住址或账号。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "短简介先按读者需要选事实，再用My name is/I am/I enjoy/I want to组成完整句。职业单数常a/an，兴趣可enjoy加名词或-ing。and连接相关信息，但不要把所有字段无标点串成一句。public profile只需有助互动的适当资料，具体电话住址非完成语言任务必要条件，可用虚构人物安全练习。",
  "examples": [
    {
      "english": "I am a shop assistant.",
      "chinese": "我是一名店员。"
    },
    {
      "english": "I enjoy short stories.",
      "chinese": "我喜欢短篇故事。"
    },
    {
      "english": "I want to meet other readers.",
      "chinese": "我想认识其他读者。"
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
  "prompt": "哪句是完整自然的职业介绍？",
  "choices": [
    {
      "id": "option-1",
      "text": "I shop assistant."
    },
    {
      "id": "option-2",
      "text": "I am a shop assistant."
    },
    {
      "id": "option-3",
      "text": "I am shop assistants one."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "I am提供主谓连接，a shop assistant为单数职业。缺be会成为不完整介绍，职业单复数与冠词也要配合，不是把资料字段直接并排。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项最适合本公开读书会简介？",
  "choices": [
    {
      "id": "option-1",
      "text": "A private account password"
    },
    {
      "id": "option-2",
      "text": "An exact home address required by no one"
    },
    {
      "id": "option-3",
      "text": "A reading interest and a club goal"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "兴趣与目标帮助同伴认识参与目的，真实住址密码不是本任务必需。写作需按读者场景选内容，不为显得完整而加入无关敏感字段。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用虚构Leila资料写公开简介，含角色、阅读兴趣和每月谈书目标，至少四完整句。无需电话或住址，先让读者了解你为何加入，再检查be与冠词。",
  "successCriteria": [
    "目的相关资料",
    "句子完整",
    "不需敏感信息"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "My name is Leila. I am a shop assistant and I enjoy short stories. I am new to the club. I want to meet other readers and discuss one book each month. I often read with a friend on Sundays.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "按姓名角色、兴趣、目标三个提示录公开介绍，可用虚构身份，回听是否漏am。",
  "successCriteria": [
    "信息适量",
    "句子完整",
    "目标可理解"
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
  "prompt": "新情境：为社区园艺组写虚构简介，你是司机、喜欢花、周末种植物、想学照顾小花园。用不同人物与目标，不沿用读书会短篇或私密联系方式。",
  "successCriteria": [
    "园艺新目的",
    "a driver等结构",
    "至少四完整句"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "My name is Daniel. I am a driver and I enjoy flowers. I grow plants at weekends. I am new to the gardening group, and I want to learn how to care for a small garden. I hope to meet other beginners.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "关图回答：职业介绍能否少am？公开简介必须写真实电话吗？核对不能与不必。明天换一个虚构小组，先列读者需要的三信息，再写四句并核主语谓语。也问兴趣与目标是否重复；一条说喜欢什么，一条说来做什么。简介完成靠清楚相关的语言，不靠堆字段或透露更多私人信息。"
}
```
