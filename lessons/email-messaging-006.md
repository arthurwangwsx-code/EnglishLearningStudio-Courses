# 请求信息与资料 · Request Specific Information

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-006",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "请求信息与资料",
  "titleEnglish": "Request Specific Information",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "用具体问题请求资料而非只说更多信息",
    "说明用途与希望回复的时间"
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
  "markdown": "虚构成人语言交流活动策划邮件，请求场地方资料。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Ask for information the reader can identify\n\nHello Grace,\nWe are planning a language exchange evening for about eighteen adults. Could you tell me whether the small room has movable chairs and a screen? We would also like to know when we can enter to set up before the event starts at six. A photograph of the room would help us plan the seating, if one is available. Please send the information by Thursday afternoon if possible, so we can prepare the activity plan on Friday. We have not confirmed a booking yet.\nMany thanks,\nYusuf\n\nGrace你好，我们为约十八名成人策划语言交流夜。小房间有可移动椅子与屏幕吗？六点开始前何时可入场布置？如有照片也助安排座位。若方便周四下午前回，周五做活动计划。尚未确认预订。谢谢，Yusuf。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "Could you tell me whether…?可礼貌问是非问题，嵌入部分用陈述语序the room has，不写does the room have。when we can enter问可入场时间。if one is available不假设照片一定有，by Thursday afternoon if possible给希望时间而非擅自强制承诺。说明用途有助对方提供所需材料，同时保留未预订状态。",
  "examples": [
    {
      "english": "Could you tell me whether the chairs can be moved?",
      "chinese": "能告诉我椅子是否可移动吗？"
    },
    {
      "english": "We'd like to know when we can enter.",
      "chinese": "想知道何时可入场。"
    },
    {
      "english": "A room photograph would help, if one is available.",
      "chinese": "如有房间照片会有帮助。"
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
  "prompt": "发件人为何请求周四下午前回复？",
  "choices": [
    {
      "id": "option-1",
      "text": "Because a booking is already final"
    },
    {
      "id": "option-2",
      "text": "To prepare the activity plan on Friday"
    },
    {
      "id": "option-3",
      "text": "To prove the screen is broken"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "邮件明确周五要准备活动计划，所以希望周四先拿资料。它同时说未确认预订，问有无屏幕也不是声称屏幕损坏；用途要从原文寻找。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪句嵌入问题语序正确？",
  "choices": [
    {
      "id": "option-1",
      "text": "Could you tell me whether does the room have a screen?"
    },
    {
      "id": "option-2",
      "text": "Could you tell me whether the room has a screen?"
    },
    {
      "id": "option-3",
      "text": "Could you tell whether screen room does?"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Could you tell me后whether从句采用陈述语序，主语the room后接has。直接疑问的does the room have不能原封放入该从句，第三项也不构成可理解句子。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写给Grace的请求邮件，说明约十八名成人活动、问椅子屏幕和六点前入场时间；照片仅如有，请周四下午前尽量回，明确未订房。",
  "successCriteria": [
    "具体问题齐",
    "照片不假定有",
    "用途时间与预订状态"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello Grace, we're planning a language exchange evening for about eighteen adults. Could you tell me whether the small room has movable chairs and a screen, and when we can enter before the six o'clock start? A photograph would help if available. Could you reply by Thursday afternoon if possible? We prepare the plan on Friday and haven't confirmed a booking yet. Many thanks, Yusuf.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "把邮件变成电话询问，问三项信息，最后复述希望回复时间和未预订状态。",
  "successCriteria": [
    "问题易回答",
    "嵌入语序自然",
    "不假称已订"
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
  "prompt": "新情境：成人绘画小组约十二人，想借社区房间，问桌子大小、洗手池、有无周六上午可用时段。如有照片再发，周二中午前回复便于周三决定；尚未预订。",
  "successCriteria": [
    "三项具体资料",
    "照片可选",
    "周二回复周三决定"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello, we're exploring a room for a drawing group of about twelve adults. Could you tell me how large the tables are, whether there is a sink and which Saturday morning times are available? A photograph would help if you have one. Could you reply by Tuesday noon if possible, so we can decide on Wednesday? We haven't made a booking. Thank you.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：whether后是否保留直接疑问倒装？请求照片是否说明对方一定有照片？核对陈述语序，不说明。明天改绘画小组，先列读者能逐项回答的三个问题，再加用途和希望时间。不要把请求资料写成已确认的预订，也别用please send more information代替所有必要细节。"
}
```
