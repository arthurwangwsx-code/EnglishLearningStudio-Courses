# 描述简单议程 · Following a Simple Agenda

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-003",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "描述简单议程",
  "titleEnglish": "Following a Simple Agenda",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "理解议程顺序与各环节目的",
    "按主题把问题放到对应环节"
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
  "markdown": "虚构例会三项议程，顺序与时长只是本题安排。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Three items for today\n\nToday's meeting has three items. First, we check the room list and correct any wrong names. Then we discuss the welcome message for visitors. Finally, we agree on the next steps and who will do them. The meeting lasts twenty minutes. Mia has a question about a sentence in the welcome message, so she plans to ask during the second item, not while the room names are being checked.\n\n今日三项：先核房间名纠错，再谈访客欢迎文，最后定下一步及负责。共二十分钟。Mia问欢迎文一句，放第二项，不在核房名时问。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "agenda是议程，item是一项，first、then、finally说明顺序。during the second item指第二环节，不表示第二分钟；lasts twenty minutes是总时长，不是每项二十。agree on next steps确定后续动作和人，比只结束讨论更具体。问题关联哪个主题，就可在对应环节提出，不必凭位置词猜钟点。",
  "examples": [
    {
      "english": "First we check the room list.",
      "chinese": "先查房间表。"
    },
    {
      "english": "Then we discuss the welcome message.",
      "chinese": "再谈欢迎文。"
    },
    {
      "english": "Finally we agree on the next steps.",
      "chinese": "最后定下一步。"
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
  "prompt": "Mia的措辞问题对应哪项？",
  "choices": [
    {
      "id": "option-1",
      "text": "First, room names"
    },
    {
      "id": "option-2",
      "text": "Second, welcome message"
    },
    {
      "id": "option-3",
      "text": "No topic at all"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "问题关于欢迎文句子，匹配第二项。房名是第一项的核对内容，不能把所有文字问题都混成同一环节；关联主题比只记first更重要。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "二十分钟指什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The whole meeting"
    },
    {
      "id": "option-2",
      "text": "Each item separately"
    },
    {
      "id": "option-3",
      "text": "A confirmed time for Mia alone"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "原文the meeting lasts twenty minutes明确总时长，未给每项等长或Mia单独二十分钟。三个议题不自动意味着每题都占二十。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给同事写三项议程摘要，用first/then/finally说明房间名、欢迎文、下一步负责人，并告诉Mia第二项提句子问题，保留总时长二十分钟。",
  "successCriteria": [
    "三项顺序",
    "问题主题匹配",
    "总时长范围"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Our meeting lasts twenty minutes. First, we'll check the room names. Then we'll discuss the visitor welcome message, so Mia can ask her sentence question there. Finally, we'll agree on the next steps and who will do them.",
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
  "prompt": "用三个顺序词口头介绍一份原创小议程，让同伴判断一个问题该放哪项。",
  "successCriteria": [
    "顺序与主题清楚",
    "总时长不误作单项",
    "结尾含动作负责人"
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
  "prompt": "新情境：读书小组先选下次书，再谈活动地点，最后定谁借房间，共十五分钟。你问房间地址，写议程并说明应在第二项问，不照搬欢迎文。",
  "successCriteria": [
    "选书地点借房顺序",
    "地址第二项",
    "十五总分钟"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The reading-group meeting lasts fifteen minutes. First, we choose the next book. Then we discuss the location, which is the right time for my address question. Finally, we decide who will book the room. The fifteen minutes cover the whole meeting.",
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
  "markdown": "不看议程回答：second item是第二分钟吗？二十分钟是每项时长吗？核对不是、是全会。用三个顺序词复述，再给Mia问题找到对应主题。明天换选书议程，练把问题和环节匹配；议程的作用不只排序，还让参与者知道何时贡献什么及结束后谁做下一步。"
}
```
