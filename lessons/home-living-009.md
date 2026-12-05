# 报告日常维修问题 · Reporting a Dripping Tap

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-009",
  "revision": 2,
  "categoryId": "home-living",
  "title": "报告日常维修问题",
  "titleEnglish": "Reporting a Dripping Tap",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "描述维修现象而不猜测原因",
    "提供位置、开始时间与联络方式"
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
  "markdown": "阅读给维修联系人的消息。本课练习日常报修语言；不要求学习者自行维修或判断设备安全。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A clear maintenance message\n\nHello Morgan, the cold-water tap in my kitchen has been dripping since yesterday evening. It still drips when I turn it off. There is no water on the floor at the moment. I have put a bowl under the tap. Could someone come to check it? I am home after four on Thursday, but please confirm a time before sending anyone. You can reply to this message. I have attached a photo of the tap, not of the rest of my home. Thank you, Elena.\n\nMorgan你好，厨房冷水龙头从昨天晚上开始滴水，关上后仍滴。目前地上没有积水，我在龙头下放了碗。可以请人检查吗？我周四四点后在家，但派人前请先确认时间。可以回复本条消息。附的是龙头照片，不是家中其他区域。谢谢，Elena。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "报修先说具体物品和位置，再描述可观察现象。has been dripping since yesterday evening表示从昨晚持续滴水；不确定原因时无需编造pipe is broken。at the moment限定当前情况，不能推断之后也不会变化。Could someone come to check it?提出请求；please confirm a time说明联系边界，可用时间不等于允许任何人随时进入。",
  "examples": [
    {
      "english": "The kitchen tap is dripping.",
      "chinese": "厨房龙头在滴水。"
    },
    {
      "english": "It started yesterday evening.",
      "chinese": "昨天晚上开始的。"
    },
    {
      "english": "Please confirm a time before coming.",
      "chinese": "来之前请确认时间。"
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
  "prompt": "哪项是Elena确实观察到的现象？",
  "choices": [
    {
      "id": "option-1",
      "text": "A broken underground pipe"
    },
    {
      "id": "option-2",
      "text": "Water covering the floor"
    },
    {
      "id": "option-3",
      "text": "The tap dripping when turned off"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "消息直接描述关上龙头仍滴水，且目前地面无积水。地下管道破裂不是她确认的事实，不能为了显得专业而把猜测写成原因。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "周四四点后在家意味着什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A possible visit window needing confirmation"
    },
    {
      "id": "option-2",
      "text": "Permission to enter at any time"
    },
    {
      "id": "option-3",
      "text": "A confirmed appointment at four"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "她给出可用时段，同时明确要求派人前确认。四点后不是四点整的已定预约，也没有授权无需联络即可进入住所。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Elena压缩成一条报修短信，保留厨房冷水龙头、昨晚开始、关上仍滴、周四四点后可约及先确认的要求；不要加入未确认的故障原因。",
  "successCriteria": [
    "位置现象时间完整",
    "不推断损坏原因",
    "可用时段需确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello Morgan, the kitchen cold-water tap has been dripping since yesterday evening, even when it is turned off. Could someone check it? I'm home after four on Thursday. Please confirm the visit time with me first. Thank you.",
  "minimumWords": 30,
  "maximumWords": 65
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用五句话报告一项虚构日常维修需求，描述现象而非给出技术诊断。",
  "successCriteria": [
    "物品和位置明确",
    "说明开始时间",
    "提出检查请求和预约窗口"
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
  "prompt": "新情境：办公室会议室的窗帘从周一开始无法拉开，你不清楚原因。周五上午九至十一点有人可带维修人员进会议室。写报修消息，请对方先确认时间。",
  "successCriteria": [
    "会议室窗帘无法打开",
    "周一开始不猜原因",
    "周五九至十一需确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello, the blinds in our meeting room have not opened since Monday. I don't know what is causing the problem. Could someone check them? A colleague can meet you between nine and eleven on Friday morning. Please confirm a time before visiting.",
  "minimumWords": 30,
  "maximumWords": 65
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看消息回答：滴水何时开始？四点后是否已经是确认的预约？核对昨晚开始，以及仍需确认。请用一句话区分“看到的现象”与“猜测的原因”。次日为另一个普通设备写报修说明，包含物品、位置、时间和联系安排，再删除不必要的私人信息。遇到真实危险应使用适当的现实求助渠道，本课的日常报修短信不能代替紧急处理。"
}
```
