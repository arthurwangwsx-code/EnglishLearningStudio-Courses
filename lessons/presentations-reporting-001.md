# 介绍演示主题 · Introduce What Your Talk Is About

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "presentations-reporting-001",
  "revision": 2,
  "categoryId": "presentations-reporting",
  "title": "介绍演示主题",
  "titleEnglish": "Introduce What Your Talk Is About",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用简单句介绍汇报主题和目的",
    "开场给听众明确的内容预期"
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
  "markdown": "虚构成人工作场景，Nia练习介绍新接待台，不要求背诵长开场。"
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
      "id": "n",
      "name": "Nia"
    },
    {
      "id": "c",
      "name": "Coach"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "n",
      "english": "Good morning. Today I'm going to talk about our new welcome desk.",
      "chinese": "早上好，今天讲新接待台。"
    },
    {
      "id": "turn-02",
      "roleId": "c",
      "english": "That's a clear topic. Why are you giving this short talk?",
      "chinese": "主题清楚，为什么做短讲？"
    },
    {
      "id": "turn-03",
      "roleId": "n",
      "english": "I want to show the team where the desk is and how visitors can find help.",
      "chinese": "想让团队知道台在哪及访客如何求助。"
    },
    {
      "id": "turn-04",
      "roleId": "c",
      "english": "Good. What will you talk about first?",
      "chinese": "好，先说什么？"
    },
    {
      "id": "turn-05",
      "roleId": "n",
      "english": "First, I'll show the location. Then I'll explain the opening times.",
      "chinese": "先位置，再开放时间。"
    },
    {
      "id": "turn-06",
      "roleId": "c",
      "english": "Now your listeners know the topic, purpose and order. You can start with the location.",
      "chinese": "现在听众知主题目的顺序，可讲位置了。"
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
  "explanation": "Today I'm going to talk about…引出主题，I want to show…给目的，First…Then…给听众路线。开场不必把所有细节都说完，主题也不要只有welcome desk两个词而没有完整句。本课用I'll介绍即将讲的顺序，不表示接待台未来才存在；时态须看句中实际动作。",
  "examples": [
    {
      "english": "Today I'm going to talk about our welcome desk.",
      "chinese": "今天讲接待台。"
    },
    {
      "english": "I want to show you where visitors can get help.",
      "chinese": "想展示访客在哪里求助。"
    },
    {
      "english": "First, I'll show the location. Then I'll explain the times.",
      "chinese": "先讲位置再时间。"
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
  "prompt": "Nia的短讲目的是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "To ask everyone to leave the building"
    },
    {
      "id": "option-2",
      "text": "To show desk location and how visitors get help"
    },
    {
      "id": "option-3",
      "text": "To announce a new price list"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Nia明确要介绍接待台位置及如何求助，后续讲开放时间。材料没有驱离或价格主题，不能因为都是工作通知就任意补出别的目的。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "听众在开场可知道什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Every detailed answer before the talk"
    },
    {
      "id": "option-2",
      "text": "Only the speaker's favourite colour"
    },
    {
      "id": "option-3",
      "text": "Topic, purpose and the first two parts"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "教练总结主题、目的、顺序已经清楚，而不是所有细节都结束。有效开场给方向，接下来还需实际讲位置与时间，不必一开始塞完全部。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Nia写短讲开场，主题新接待台、目的让同事知道位置与访客求助方式，先位置再开放时间。用完整句，不只列三个标题。",
  "successCriteria": [
    "主题明确",
    "目的完整",
    "顺序可跟随"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Good morning. Today I'm going to talk about our new welcome desk. I want to show you where visitors can get help. First, I'll show the location, then explain the opening times.",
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
  "prompt": "面向同伴说三十秒开场，结束让对方复述主题目的和先讲什么。",
  "successCriteria": [
    "自然完整句",
    "不抢讲全部细节",
    "听众能复述"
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
  "prompt": "新情境：你向成人读书会介绍新借书角，目的说明在哪及如何借书，先位置后借阅步骤。写短开场，不复用接待台开放时间作为主体。",
  "successCriteria": [
    "新借书角主题",
    "位置借书目的",
    "两部分顺序"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello everyone. Today I'm going to introduce our new book corner. I want to show you where it is and how to borrow a book. First, I'll explain the location, then the borrowing steps.",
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
  "markdown": "闭书回答：主题与目的有什么不同？开场必须讲完全部细节吗？核对主题是讲什么，目的是希望听众得到什么；不必全部讲完。明天换借书角做开场，让同伴只复述主题目的顺序。如果对方只记住一串标题，你可以加完整句和具体动词，而不是把开场继续加长。"
}
```
