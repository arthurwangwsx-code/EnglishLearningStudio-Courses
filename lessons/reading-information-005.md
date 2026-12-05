# 完成生活信息查找 · Find the Details for a Real-Life Visit

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-005",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "完成生活信息查找",
  "titleEnglish": "Find the Details for a Real-Life Visit",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "从短文整合日期地点与所需物品",
    "辨别预约条件和未给信息"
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
  "markdown": "虚构社区自行车检查站公告，练实用阅读，不构成维修或道路安全认证。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A Community Bike Check\n\nThe community bike check is on Sunday, 21 June, from ten to one in the North Yard. Bring your bicycle and a small lock. Volunteers can check basic parts, but this is not a full repair service. New visitors should book a time at the centre desk by Friday. The notice does not give an online booking link. If it rains, the check moves to the covered entrance.\n\n六月二十一日周日十到一点北院自行车检查，带车和小锁。志愿者查基本部件，非全面修理。新人周五前在中心总台约时，公告无在线链接。下雨移有顶入口。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "实用查找先按when/where/what/how列需求，再定位日期、地点、物品与预约步骤。by Friday是最晚周五前或周五截止的界限，活动周日并不表示能周日才预约。if it rains给备用地点条件，not a full repair service限定服务范围。未提供线上链接不能凭常见网址自补，需沿公告已给总台途径。",
  "examples": [
    {
      "english": "Book a time at the desk by Friday.",
      "chinese": "最晚周五在总台预约时间。"
    },
    {
      "english": "Bring your bicycle and a small lock.",
      "chinese": "带自行车与小锁。"
    },
    {
      "english": "If it rains, use the covered entrance.",
      "chinese": "下雨改有顶入口。"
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
  "prompt": "新访客应如何预约？",
  "choices": [
    {
      "id": "option-1",
      "text": "At the centre desk by Friday"
    },
    {
      "id": "option-2",
      "text": "Using a link not shown in the notice"
    },
    {
      "id": "option-3",
      "text": "Only after the Sunday activity ends"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "公告明确总台与周五截止，线上链接未给。不能把活动日当预约截止，也不能凭常识添加看似方便但没有文本支持的网址。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "下雨时在哪？",
  "choices": [
    {
      "id": "option-1",
      "text": "Still in the open yard with no change"
    },
    {
      "id": "option-2",
      "text": "At the covered entrance"
    },
    {
      "id": "option-3",
      "text": "At every visitor's home"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "if it rains后明确covered entrance，是有条件备用地点。它不取消公告其他要求，也不表示上门服务；地点事实需连触发条件一起复述。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给首次参加的朋友写行动清单式小段，含周五前总台预约、周日日期时段、北院或雨天入口、带物和服务限制。不要虚构预约链接或维修保证。",
  "successCriteria": [
    "行动时间有顺序",
    "条件地点准确",
    "范围不夸大"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Book at the centre desk by Friday for the bike check on Sunday, 21 June, from ten to one. Bring your bicycle and a small lock to the North Yard. If it rains, use the covered entrance. This is a basic check, not a full repair.",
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
  "prompt": "不看原文向朋友报预约、到场、雨天变化三件事，再回看核遗漏。",
  "successCriteria": [
    "截止与活动日不混",
    "地点条件齐全",
    "服务范围准确"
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
  "prompt": "新情境：周六八月八日九至十一点图书交换在东院，周四前总台登记，带两本书，下雨改大厅，无邮寄服务。写首次参加说明，不复用自行车日期物品。",
  "successCriteria": [
    "新日期截止正确",
    "雨天地点明确",
    "服务限制保留"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Register at the desk by Thursday for the book exchange on Saturday, 8 August, from nine to eleven. Bring two books to the East Yard. If it rains, meet in the hall instead. The notice offers an in-person exchange, not a postal service.",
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
  "markdown": "不看公告回答：预约截止与活动日相同吗？雨天地点在哪？核对周五与周日不同、有顶入口。明天阅读一则新虚构公告按when、where、what、how四问记事实，再圈条件和限制。也问没有链接时如何办；用已给总台途径，不自己编。能把信息变成准确到场行动，才完成本次生活阅读任务。"
}
```
