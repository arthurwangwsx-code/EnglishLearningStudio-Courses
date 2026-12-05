# 确认收到消息 · Acknowledge Receipt Without Claiming Completion

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-003",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "确认收到消息",
  "titleEnglish": "Acknowledge Receipt Without Claiming Completion",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "确认收到消息但不冒充已核对完成",
    "说明下一次回复的具体时间"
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
  "markdown": "虚构办公室文字聊天读作短对话；收到文件与检查文件是两件事。"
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
      "id": "r",
      "name": "Ravi"
    },
    {
      "id": "n",
      "name": "Nora"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "r",
      "english": "Hi Nora, I've sent you the draft visitor list. Can you check the names?",
      "chinese": "Nora，访客名单草稿发你了，能核姓名吗？"
    },
    {
      "id": "turn-02",
      "roleId": "n",
      "english": "Thanks, Ravi. I've received it, but I haven't checked it yet.",
      "chinese": "谢谢，收到但还未核。"
    },
    {
      "id": "turn-03",
      "roleId": "r",
      "english": "That's fine. When can you send your comments?",
      "chinese": "没问题，何时给意见？"
    },
    {
      "id": "turn-04",
      "roleId": "n",
      "english": "I can check it after lunch and reply by three today.",
      "chinese": "午后核，今天三点前回复。"
    },
    {
      "id": "turn-05",
      "roleId": "r",
      "english": "Thank you. Please tell me if a name needs changing.",
      "chinese": "谢谢，要改名字请告诉我。"
    },
    {
      "id": "turn-06",
      "roleId": "n",
      "english": "I will. This message just confirms that I have the draft.",
      "chinese": "会的，这条只确认收到草稿。"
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
  "explanation": "I've received it是已收到，I haven't checked it yet保留未完成状态。by three表示最晚三点，不是必须三点整才开始。I can check after lunch说安排，不能回写成已经检查。确认收到可简短，但需要时应补上明确下一次回复时间，让对方不把沉默或收到理解为批准。",
  "examples": [
    {
      "english": "I've received the draft, but I haven't checked it yet.",
      "chinese": "收到草稿但还未核。"
    },
    {
      "english": "I'll reply by three today.",
      "chinese": "今天三点前回复。"
    },
    {
      "english": "This confirms receipt, not approval.",
      "chinese": "这确认收到，不是批准。"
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
  "prompt": "Nora目前确认了什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "She has received the draft"
    },
    {
      "id": "option-2",
      "text": "Every name is correct"
    },
    {
      "id": "option-3",
      "text": "The final list has been approved"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Nora明确尚未核对，只确认草稿已收到。名单正确与最终批准都需要额外行动或证据，不能从一条收到消息自动推出。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "by three today最接近什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "No later than three today"
    },
    {
      "id": "option-2",
      "text": "Not before tomorrow"
    },
    {
      "id": "option-3",
      "text": "Only start reading at three"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "by给回复最晚界限，Nora计划午后核查。它既不把回复推到明天，也不是说只能三点才开始读，读者应区分行动开始与回复截止。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Nora写一条确认消息给Ravi，说明草稿已收到、还未检查，午后核姓名，今天三点前回意见。不要为了显得积极就写全部正确。",
  "successCriteria": [
    "收到与核完分开",
    "午后与三点前",
    "不作虚假批准"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Ravi, thanks for the draft visitor list. I've received it, but I haven't checked the names yet. I'll look after lunch and send my comments by three today.",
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
  "prompt": "同伴问是不是全部没问题，你口头回答已收到但未核，并说下一次回复时间。",
  "successCriteria": [
    "状态诚实",
    "时间具体",
    "礼貌直接"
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
  "prompt": "新情境：Tia给你课程海报草稿，你已收到但晚上才看，明早九点前给意见。以你的名字Alex写确认，不声称已同意海报文字。",
  "successCriteria": [
    "收到未审海报",
    "晚上看九点前回",
    "不虚报同意"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Tia, thank you for the course poster draft. I've received it, but I haven't reviewed the wording yet. I'll read it this evening and reply by nine tomorrow morning. Alex.",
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
  "markdown": "离开对话回答：收到是否等于核完？by three与at three有什么区别？核对前者不是完成，by是不迟于而at可指具体时点。明天有人问是否同意时，先真实报告进展，再给可兑现的回复时间；练习消息不是训练用好听的完成语气掩盖未做的检查。"
}
```
