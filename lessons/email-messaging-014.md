# 澄清含糊的需求 · Clarify an Ambiguous Request

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-014",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "澄清含糊的需求",
  "titleEnglish": "Clarify an Ambiguous Request",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "列出合理解释并问对方选择确认",
    "用具体样例澄清模糊形容词的含义"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "listening"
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
  "markdown": "虚构团队修改成人课程宣传页。lighter可能指文字短或视觉浅，不能仅靠猜测。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "dialogue",
  "page": 1,
  "required": true,
  "roles": [
    {
      "id": "d",
      "name": "Dev"
    },
    {
      "id": "r",
      "name": "Rosa"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "r",
      "english": "Could you make the course page lighter before we share it? A few people said the first version felt heavy, but I haven't sent you detailed comments yet.",
      "chinese": "分享前能把课程页做轻些吗？几人觉得第一版沉重，尚未给详细意见。"
    },
    {
      "id": "turn-02",
      "roleId": "d",
      "english": "I can help, but I'd like to clarify what lighter means here. Are you asking for less text, a less formal writing style or a paler visual design?",
      "chinese": "能帮，但轻是文字更少、语气没那么正式还是视觉更浅？"
    },
    {
      "id": "turn-03",
      "roleId": "r",
      "english": "Mainly less text in the opening paragraph. The colours are fine. Readers want to see who the course is for before the longer background explanation.",
      "chinese": "主要开头少些字，颜色可以；读者想先知道适合谁再看背景。"
    },
    {
      "id": "turn-04",
      "roleId": "d",
      "english": "Would moving the audience sentence to the top and shortening the history section meet that need? I could send a revised opening first so you can check the direction.",
      "chinese": "把受众句放顶部、缩历史部分能满足吗？先发改开头核方向。"
    },
    {
      "id": "turn-05",
      "roleId": "r",
      "english": "Yes. Keep the course dates and entry requirements unchanged. We don't want a shorter page that loses information people need before joining.",
      "chinese": "对，保留日期与报名条件，不要删掉加入前必要信息。"
    },
    {
      "id": "turn-06",
      "roleId": "d",
      "english": "Understood. I'll revise the opening, keep those facts and send it for a direction check before editing the rest.",
      "chinese": "明白，先改开头保留事实，核方向后再改其他。"
    }
  ]
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "I'd like to clarify…先说明澄清意图，列less text/style/visual design可让模糊词变可选解释。mainly锁定重点而非全面推断，Would X meet that need?用小样验证方向。keep…unchanged保护关键事实，send a revised opening first降低全篇改错成本。澄清不是拒绝任务，也不意味着把每个常规细节无限追问。",
  "examples": [
    {
      "english": "What does lighter mean here: less text or a paler design?",
      "chinese": "此处更轻指少字还是浅色？"
    },
    {
      "english": "Would moving the audience sentence to the top meet that need?",
      "chinese": "受众句前移能满足需求吗？"
    },
    {
      "english": "I'll send a revised opening to check the direction first.",
      "chinese": "先发改开的头核方向。"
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
  "prompt": "Rosa确认主要想改什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "All colours and every course date"
    },
    {
      "id": "option-2",
      "text": "The opening text length and order"
    },
    {
      "id": "option-3",
      "text": "The entry requirements to admit everyone"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "她说主要缩开头、先讲受众，颜色可以，日期与条件不改。lighter单词本身有多种解释，必须按后续澄清而非凭第一印象执行。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Dev为何先发改开头？",
  "choices": [
    {
      "id": "option-1",
      "text": "To avoid doing any work"
    },
    {
      "id": "option-2",
      "text": "To claim the whole page is finished"
    },
    {
      "id": "option-3",
      "text": "To check the direction before changing the rest"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "小范围样例让需求方确认解释是否正确，再改余下能减少返工。它不是拒做，也不是宣告全页完成；交付范围应与实际修改一致。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Dev写澄清后的回复，说明先精简开头、受众句前移，颜色日期条件不改，先发开头确认方向再做全文。不要只回好的更轻而不体现具体解释。",
  "successCriteria": [
    "模糊词转具体动作",
    "重要事实保留",
    "小样核方向"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thanks for clarifying. I'll shorten the opening paragraph and move the sentence about the intended audience to the top. I'll leave the colours, dates and entry requirements unchanged so essential information isn't lost. I'll send the revised opening first for a direction check, then edit the rest once you've confirmed that it meets the need.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "伙伴说把活动通知做friendly，你提出两种可能意思，问具体例子并确认不能改变的信息。",
  "successCriteria": [
    "不只重复模糊词",
    "给可选解释",
    "验证范围"
  ],
  "referenceTurnIds": [
    "turn-05",
    "turn-06"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：同事说把展览说明做more accessible，可能指词汇容易、字号更大或无障碍结构。写澄清邮件，先问主要障碍及例子，提议先改一段示范，不自称已满足全部无障碍标准。",
  "successCriteria": [
    "至少两种合理解释",
    "问障碍例子",
    "小样而非虚报达标"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you clarify what more accessible means for this exhibition note? Is the main concern difficult vocabulary, small text or the way the information is structured? An example of a sentence or section that causes difficulty would help. I can revise one paragraph first so we can check the direction. That sample would not by itself establish that every accessibility requirement has been met.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：lighter为什么不能直接等于浅色？先发开头样例有何作用？核对多义且本题要少字先受众，小样核解释减返工。明天用accessible的不同可能含义先问主要障碍，再提出一段样例。澄清后的回复应能让别人看出你理解的具体动作、保留信息和核对点。"
}
```
