# 预约看房 · Booking a Flat Viewing

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-006",
  "revision": 2,
  "categoryId": "home-living",
  "title": "预约看房",
  "titleEnglish": "Booking a Flat Viewing",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "预约并确认看房时间",
    "在预约前询问一项实际条件"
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
  "markdown": "Jules联系房源联系人Nadia预约看房。这是虚构语言情境，不提供真实房源推荐或租赁承诺。"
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
      "name": "Jules"
    },
    {
      "id": "b",
      "name": "Nadia"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Hello, I'm calling about the one-bedroom flat on River Street. Is it still available?",
      "chinese": "你好，我想问River街的一居室。还可以租吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes, it is. Would you like to arrange a viewing?",
      "chinese": "可以。你想预约看房吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Yes, please. I can come after work on Tuesday. Is six o'clock possible?",
      "chinese": "想。我周二下班后可以过来，六点可以吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I'm afraid six is too late. I can show you the flat at half past five or on Wednesday morning.",
      "chinese": "六点恐怕太晚。我可以周二五点半或周三早上带你看。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Tuesday at half past five works. Does the building have a lift?",
      "chinese": "周二五点半可以。楼里有电梯吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. Please meet me at the main entrance, not beside the garage.",
      "chinese": "有。请在正门见我，不是在车库旁。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Thanks. I'll see you at the main entrance on Tuesday at five thirty.",
      "chinese": "谢谢。周二五点半正门见。"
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
  "explanation": "电话开头I'm calling about说明来意；Is it still available?询问是否仍可安排，并不等于已经租到。提出时间可用Is six o'clock possible?，接受替代时间用…works。half past five与five thirty都是五点半。复述日期、时间、会面位置可减少误会；联系人说“有电梯”也不能替代实际确认你的全部使用需求。",
  "examples": [
    {
      "english": "I'm calling about the flat.",
      "chinese": "我来电咨询这套公寓。"
    },
    {
      "english": "Would you like to arrange a viewing?",
      "chinese": "你想预约看房吗？"
    },
    {
      "english": "Tuesday at five thirty works.",
      "chinese": "周二五点半可以。"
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
  "prompt": "最终预约是什么时候？",
  "choices": [
    {
      "id": "option-1",
      "text": "Tuesday at six"
    },
    {
      "id": "option-2",
      "text": "Tuesday at five thirty"
    },
    {
      "id": "option-3",
      "text": "Wednesday at five thirty"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "六点被联系人明确否定，双方最后接受并复述的是周二五点半。周三早上只是另一个可选时间，并未成为最终约定。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Jules应在哪儿见联系人？",
  "choices": [
    {
      "id": "option-1",
      "text": "Beside the garage"
    },
    {
      "id": "option-2",
      "text": "Inside the lift"
    },
    {
      "id": "option-3",
      "text": "At the main entrance"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Nadia特意区分正门与车库旁，Jules最后也复述了正门。电梯只是咨询的设施信息，不是约定的会面地点。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Jules写一条确认短信，包含看房来意、周二五点半、正门会面和感谢。保留房源位置，不能把尚未看房写成已经决定租住。",
  "successCriteria": [
    "确认看房而非签约",
    "日期时间准确",
    "正门和感谢"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello Nadia, thanks for arranging the viewing of the River Street flat. I'll meet you at the main entrance on Tuesday at five thirty. I look forward to seeing the flat.",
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
  "prompt": "演练预约电话：提出一个时间，对方拒绝后接受另一个时间，最后复述日期与地点。",
  "successCriteria": [
    "说明来意",
    "回应替代方案",
    "完整确认预约"
  ],
  "referenceTurnIds": [
    "turn-06",
    "turn-07"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：你预约共享工作间参观，周四三点不行，改为周五上午十点，在前台见Pat。写确认消息，并询问是否有可以停自行车的位置。",
  "successCriteria": [
    "周五十点",
    "前台见Pat",
    "自行车停车问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello Pat, Friday at ten in the morning works for me. Thank you for arranging the workspace visit. I'll meet you at reception. Is there a place where I can leave my bicycle?",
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
  "markdown": "不看对话回答：为什么没有约周二六点？最后在哪里见面？核对联系人说六点太晚，正门才是会面位置。再把half past five转换成five thirty。明天换一个需要预约的场景，练习提出、调整、确认三个步骤；结束时必须同时复述日期、时间和地点。检查你的短信有没有把预约看房误写成租赁承诺，这两者含义不同。"
}
```
