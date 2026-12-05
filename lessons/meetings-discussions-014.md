# 把讨论拉回议题 · Bringing the Discussion Back to Its Purpose

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-014",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "把讨论拉回议题",
  "titleEnglish": "Bringing the Discussion Back to Its Purpose",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "承认相关话题价值并标记另议",
    "明确当前问题与返回路径"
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
  "markdown": "虚构团队会议先决定取件流程，不把所有相关想法塞进同一议程。"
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
      "id": "a",
      "name": "Chair"
    },
    {
      "id": "b",
      "name": "Luca"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "b",
      "english": "While we're talking about collection times, perhaps we should redesign the whole booking website and change the name too.",
      "chinese": "谈取件时间时也许全网站重设计再改名。"
    },
    {
      "id": "turn-02",
      "roleId": "a",
      "english": "That may be worth a separate discussion. Could we note it and return to today's question: which collection window can the team actually cover next week?",
      "chinese": "值得另谈，可记下回今天问题：下周能覆盖哪取件窗？"
    },
    {
      "id": "turn-03",
      "roleId": "b",
      "english": "I think the website affects how people understand the window. I don't want that issue to disappear.",
      "chinese": "网站影响理解取件时间，不想问题消失。"
    },
    {
      "id": "turn-04",
      "roleId": "a",
      "english": "Agreed, the wording link is relevant. Let's capture the immediate wording need for this decision, and put the wider redesign with an owner for follow-up.",
      "chinese": "措辞关联相关，本次留立即措辞需要，广重设计交人后续。"
    },
    {
      "id": "turn-05",
      "roleId": "b",
      "english": "So we can discuss the label for next week's window now, but the whole-site proposal won't take over the remaining time?",
      "chinese": "即现在谈下周时窗标签，全站不占余时？"
    },
    {
      "id": "turn-06",
      "roleId": "a",
      "english": "Exactly. After choosing the window and label, we'll confirm who follows up on the broader proposal and when it returns. Parking an item should mean a clear route back, not quietly rejecting it.",
      "chinese": "对，定时窗标签后核谁跟大提议何时再谈；暂存有回路非悄拒绝。"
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
  "explanation": "Could we return to…?拉回当前问题，worth a separate discussion承认价值，capture the immediate need把直接相关部分留本次。park an item是暂列后议，不应等于reject或forget，需owner和when it returns。主持可在范围与关联间作区分，不靠打断贬低观点，也不让宽话题吞掉当前必须决定的事。",
  "examples": [
    {
      "english": "Could we return to the question we need to decide today?",
      "chinese": "可回今天需定问题吗？"
    },
    {
      "english": "Let's capture the immediate wording need and follow up the wider redesign separately.",
      "chinese": "留当前措辞，广重设计另跟。"
    },
    {
      "english": "Who will bring the parked item back, and when?",
      "chinese": "谁何时把暂存项带回？"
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
  "prompt": "当前会议真正要决定什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Next week's covered collection window and its immediate label"
    },
    {
      "id": "option-2",
      "text": "The whole company's new name immediately"
    },
    {
      "id": "option-3",
      "text": "Every future website page"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "主持把议题收回下周可覆盖取件时窗，并保留直接相关标签。全站与改名较广，另列后续；不能因同一话题有关就认为当前必须全做。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "暂列另议怎样才不等于遗忘？",
  "choices": [
    {
      "id": "option-1",
      "text": "Give a follow-up owner and return time"
    },
    {
      "id": "option-2",
      "text": "Never record it anywhere"
    },
    {
      "id": "option-3",
      "text": "Declare the speaker's idea worthless"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "主持承诺明确谁跟何时再谈，建立回路。无记录或贬低都不是暂存的可执行处理，也不能让提议人误以为范围控制就是悄悄拒绝。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替主持写范围总结，承认网站与理解有关，本次定下周时窗和标签，广重设计另议有负责人返回时间。不要把暂存写成已拒绝或用空话“以后再说”结束。",
  "successCriteria": [
    "当前问题明确",
    "保留直接相关部分",
    "后续人时间需确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The website affects how people understand collection, so we'll keep the immediate label question in today's decision. Our current task is to choose a window the team can cover next week and describe it clearly. The broader redesign should have a separate follow-up owner and return time, which we'll confirm before ending. Parking that proposal controls scope; it should not mean rejecting or forgetting it.",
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
  "prompt": "同伴提出宽话题，主持用承认、收当前、记另议、定回路四步回应。",
  "successCriteria": [
    "不贬低提议",
    "关联部分不全排除",
    "另议具体可跟"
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
  "prompt": "新情境：读书会本次定下月一书，有人想重做全年活动品牌；保留书介绍措辞相关点，全年品牌另派人收意见并下次谈。写主持回应，不套网站取件内容。",
  "successCriteria": [
    "当前选一书",
    "直接措辞相关保留",
    "全年品牌另跟下次返回"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The annual identity idea may be worth exploring, but today's decision is next month's book. We can keep any immediate wording issue for the book introduction here, then give the wider branding proposal a follow-up owner to gather comments and bring it to the next meeting. That gives the idea a route back without letting it replace the decision we need today.",
  "minimumWords": 45,
  "maximumWords": 110
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：拉回主题是否必须说新想法没用？暂存是否无须负责人？核对不用、需要回路。练worth separate discussion与return to today's question，再补谁何时跟进。明天换读书品牌话题，区分直接关联与广议题；有效主持不是封住所有新想法，而是保住当前决定并让另议不消失。"
}
```
