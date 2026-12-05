# 完成工作信息听辨 · Confirm a Work Update with Contrasts and Limits

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-015",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "完成工作信息听辨",
  "titleEnglish": "Confirm a Work Update with Contrasts and Limits",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "听出工作说明中的变更与保持项",
    "复述任务、期限及未授权动作"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "pronunciation",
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
  "markdown": "虚构客户说明会更新。先播放不看稿，写变了什么、没变什么、你要做什么；再核对，不能用旧熟悉情境猜新消息。"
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
      "id": "l",
      "name": "Lead — Maya"
    },
    {
      "id": "a",
      "name": "Assistant — Alex"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "l",
      "english": "For Thursday's customer briefing, the room has changed from B to D. The start time is still ten thirty, and the budget hasn't changed. Please update only the room on the internal note.",
      "chinese": "周四客户会B改D，仍十点半预算不变，只改内注房。"
    },
    {
      "id": "turn-02",
      "roleId": "a",
      "english": "So I should keep the time and budget, change the room to D and send a new public invitation now?",
      "chinese": "保时预算改D现在发新公众邀请？"
    },
    {
      "id": "turn-03",
      "roleId": "l",
      "english": "Not yet. The organiser must check the public wording. Send your revised internal note to me by three today, not directly to customers.",
      "chinese": "还不，组织者核公众文；今天三点前改内注发我非客。"
    },
    {
      "id": "turn-04",
      "roleId": "a",
      "english": "I see. I heard the change, but needed to keep the approval and recipient conditions. What if the old room appears in the attachment too?",
      "chinese": "须保批准接收条件；附件也旧房呢？"
    },
    {
      "id": "turn-05",
      "roleId": "l",
      "english": "Flag that mismatch in your message and identify the current attachment. Don't silently edit a separate copy and leave us with two different versions.",
      "chinese": "标不符及当前附件，不静改另版造成两版本。"
    },
    {
      "id": "turn-06",
      "roleId": "a",
      "english": "I'll update B to D on the internal note, preserve ten thirty and the budget, and send it to you by three with any attachment mismatch flagged. No direct customer release yet.",
      "chinese": "内注B改D保时预算三点前发你标附件不符，暂不直发客。"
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
  "explanation": "has changed from…to…与is still/hasn't changed对照，听到change不能把所有字段重做。not directly to customers限定接收者，by three给内部任务截止，flag attachment mismatch保版本问题。完整工作听辨既抓主变更也保否定、权限和相同项，语气流畅不代表已经可以对外发。",
  "examples": [
    {
      "english": "The room changed from B to D; the time is still ten thirty.",
      "chinese": "房B改D时间仍十点半。"
    },
    {
      "english": "Send the internal note to me by three, not to customers.",
      "chinese": "三点前内注发我非客。"
    },
    {
      "english": "Flag the attachment mismatch rather than silently create another version.",
      "chinese": "标附件不符不静造另版。"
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
  "prompt": "哪个字段确实变化？",
  "choices": [
    {
      "id": "option-1",
      "text": "Room B becomes D"
    },
    {
      "id": "option-2",
      "text": "The start time becomes three"
    },
    {
      "id": "option-3",
      "text": "The whole budget doubles"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Maya明确只房B到D，十点半和预算不变。三点是给负责人内注截止非活动开始，不能听到一个新时点就替换所有原字段。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "当前获要求的交付是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A direct public invitation to every customer"
    },
    {
      "id": "option-2",
      "text": "A revised internal note to Maya by three, with mismatches flagged"
    },
    {
      "id": "option-3",
      "text": "A separate silent copy unrelated to the current attachment"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "她说三点前内注给自己，公众措辞仍需组织者核，附件错要标而非静建副本。任务摘要应包含接收方条件，不能把更新信息自动升级对外授权。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写听后确认，周四房B改D、十点半预算不变，今天三点前内注发Maya而非客，附件不符标当前版不静造新副本。按信息关系自然组织，不列散词。",
  "successCriteria": [
    "变化保持项准确",
    "内部接收截止",
    "版本问题及暂不外发"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For Thursday's briefing, I'll change the room from B to D and keep the ten thirty start and existing budget. I'll send the revised internal note to Maya by three today, not directly to customers. If the attachment still shows B, I'll flag the mismatch and identify the current file rather than silently create a second version. Public wording still needs the organiser's check.",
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
  "prompt": "先听后作一分钟工作交接，伙伴故意说三点开会或已能发客，你用完整关系纠正并请读回。",
  "successCriteria": [
    "数字作用不混",
    "变更范围清楚",
    "条件和版本保留"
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
  "prompt": "新情境：周一客户会A改C、仍下午两点价格不变，今天午前内说明发Jo不直发客，附件旧房要标。写确认，不沿用周四三点Maya。",
  "successCriteria": [
    "周一A C与两点",
    "午前Jo内部接收",
    "价不变附件标错"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For Monday's customer meeting, I'll change Room A to C while keeping the two o'clock start and the existing price. I'll send the internal explanation to Jo by noon today, not straight to customers. Any attachment with the old room will be identified in the message instead of silently copied and edited. The summary should keep the changed field, unchanged details, recipient and deadline distinct.",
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
  "markdown": "闭书回答：三点是会议时还是交内注截止？改房是否等于能直接对客发布？核对内注截止，不等。明天用周一A到C新消息先听记变不变和动作，再完整复述。工作听辨要能导致正确接续，不是只记几个重词数字后用旧情境补全；听到否定和接收方同样关键。"
}
```
