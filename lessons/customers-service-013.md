# 说明问题进展 · Give a Useful Progress Update on a Problem

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-013",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "说明问题进展",
  "titleEnglish": "Give a Useful Progress Update on a Problem",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "说明已核事实、待外部回复和下一次更新",
    "把顾客最关心的使用时间连接进度沟通"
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
  "markdown": "虚构成人课程纸本目录错页调查，学习服务状态表达，不接触真实顾客资料。"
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
      "id": "c",
      "name": "Customer — Sol"
    },
    {
      "id": "s",
      "name": "Staff — Tara"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "Do you have an update about the catalogue with the missing middle pages? I need it for a group session tomorrow afternoon, and I haven't heard since yesterday.",
      "chinese": "缺中页目录有更新吗？明午后小组用，昨天后没消息。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "I'm sorry we didn't update you sooner. We've checked the batch record and confirmed that your copy came from the affected print run. The replacement request has been sent to the print team.",
      "chinese": "抱歉未早更新，核批次证属受影响印批，已发替换请求给印组。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "Does that mean the replacement is ready to collect?",
      "chinese": "是可以取了吗？"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "Not yet. We are waiting for the print team to confirm when a complete copy will be ready. I don't have a collection time to give you at this point.",
      "chinese": "还不是，等印组确认完整本何时好，目前无可给取件时间。"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "Then what can I plan for tomorrow? I don't want to keep calling without new information.",
      "chinese": "那明天怎么安排，不想反复打却没新信息。"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "I'll contact the print lead now, mentioning your afternoon session, and update you by four today even if the time is still unresolved. I'll also check whether an already verified digital copy is available as an option, without treating that as your chosen solution.",
      "chinese": "现在告印负责人明午后用途，今天四点前更新即使仍未定；也查有无已核电子本可选，不替你决定接受。"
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
  "explanation": "confirmed batch/ request sent/ waiting for time分开三个状态，不把已请求替换等同可领取。even if unresolved承诺按时给真实更新，不必等问题完才联系。mentioning your session把顾客用途带进跟进，check whether digital…可探索替代但尚未承诺存在或顾客接受。进度有具体事实而非只重复being processed。",
  "examples": [
    {
      "english": "The replacement has been requested, but isn't ready to collect yet.",
      "chinese": "已请求替换但还未可取。"
    },
    {
      "english": "I'll update you by four even if the time remains unresolved.",
      "chinese": "即使时间未定也四点前更新。"
    },
    {
      "english": "I'll check a digital option without assuming you will choose it.",
      "chinese": "查电子选项但不假定你接受。"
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
  "prompt": "目前替换处于什么阶段？",
  "choices": [
    {
      "id": "option-1",
      "text": "Requested, awaiting a ready-time confirmation"
    },
    {
      "id": "option-2",
      "text": "Already collected by the customer"
    },
    {
      "id": "option-3",
      "text": "Guaranteed complete before the call ends"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "请求已发印组，但完成可取时间仍等回复。员工明确not yet，不能把内部提交动作写成顾客已领取或即时保证交付，状态之间有实质差别。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "今天四点前即使未解决也应做什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Remain silent until a perfect answer exists"
    },
    {
      "id": "option-2",
      "text": "Give a truthful update including unresolved timing"
    },
    {
      "id": "option-3",
      "text": "Claim a digital copy is already accepted"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Tara承诺四点前更新包括时间未决，顾客不必无期限追问。电子本只查是否可用且由顾客决定，不能以替代名义虚构接受或取代该更新。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Tara的进度消息，含印批已核、替换请求已发但可取时间未定，说明会告印组明午后用途、今天四点前更新含未决，另查电子本是否可用供选择。",
  "successCriteria": [
    "三状态准确",
    "用途与更新时间",
    "替代只探索不代选"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We've confirmed the affected print run and sent a replacement request, but the print team hasn't confirmed a collection time. I'll contact the lead now and explain that you need it for tomorrow afternoon's session. I'll update you by four today even if timing remains open. I'll also check whether a verified digital copy is available as an option, without assuming it suits you or has already been accepted.",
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
  "prompt": "伙伴问是不是处理中了就等同可取，你用三阶段回应，再给不需顾客反复追问的更新时间。",
  "successCriteria": [
    "状态不模糊",
    "时间承诺具体",
    "未知不躲藏"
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
  "prompt": "新情境：成人活动名牌拼写错误，记录已核、重印请求已发，完成时未定；顾客周六早需。写进度，今天六点前即使未定也回，另查空白卡可否临时用，不假定对方接受。",
  "successCriteria": [
    "核记录请求待时",
    "周六用途六点更新",
    "空白卡探索非代选"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We've checked the spelling record and requested a reprint, but the team hasn't confirmed when it will be ready. I'll explain that you need the badges for Saturday morning and update you by six today, including any timing still open. I'll also check whether blank cards are available as a temporary option. That doesn't assume they meet your need or that you have agreed to use them.",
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
  "markdown": "闭书回答：请求已发是否等于可取？无最终时间可否按承诺主动更新？核对不等，可以且应真实说未决。明天用名牌重印三状态加顾客用途写跟进，不用处理中三个字代替全部事实。临时选项要查可用并问适合性，不能为显示进展就把探索写成顾客已接受的解决。"
}
```
