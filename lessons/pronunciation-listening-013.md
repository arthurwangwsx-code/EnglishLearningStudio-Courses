# 听取说明中的关键词 · Listen for Actions, Owners and Conditions

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-013",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "听取说明中的关键词",
  "titleEnglish": "Listen for Actions, Owners and Conditions",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "illustrated",
  "objectives": [
    "在说明中抓行动负责人截止并保留否定条件",
    "用笔记复述而不只摘几个关键词"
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
  "markdown": "虚构团队指令。第一遍不看表记任务，第二遍核否定与前置，再看文本。关键词不能代替完整关系。"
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
      "name": "Coordinator — Pia"
    },
    {
      "id": "a",
      "name": "Assistant — Omar"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "Please check the two speaker-name spellings with Rina by Tuesday noon. Don't send the programme draft to guests on Tuesday; it is still for internal checking.",
      "chinese": "周二午前与Rina核两讲者名，周二别发客草稿仍内核。"
    },
    {
      "id": "turn-02",
      "roleId": "a",
      "english": "I heard Tuesday and send, but the negative changes the action. My task is the name check, not guest distribution.",
      "chinese": "听周二send但否定改动作，我核名非发客。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "Exactly. After Rina confirms the spellings, update the file and tell the designer. The designer can then prepare the final layout for Wednesday's review.",
      "chinese": "Rina确认后改文件告设计，再备周三核最终排。"
    },
    {
      "id": "turn-04",
      "roleId": "a",
      "english": "If Rina hasn't replied by noon, should I guess the spelling to keep layout moving?",
      "chinese": "中午未回可猜拼写让排动吗？"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "No. Report the open names to me at noon, with the last known version. We'll decide what can proceed without inventing a confirmation.",
      "chinese": "不，中午报未决与最后已知版，再定可做非编确认。"
    },
    {
      "id": "turn-06",
      "roleId": "a",
      "english": "I'll check two names with Rina by Tuesday noon, update and tell design after confirmation, and report any missing reply instead of sending the internal draft to guests.",
      "chinese": "周二午前核两名，确认后更新告设计，未回则报非发客内稿。"
    }
  ]
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/pronunciation-listening-013.png",
  "alt": "听力笔记：Omar周二午前与Rina核两拼写，确认后改告设计，设计备周三核；中午未回报Pia不猜；本指令周二不向客发内稿。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "关键词Tuesday/send若漏don't会反转指令；after confirmation保依赖，if no reply…report保替代动作。听笔记可用action/owner/when/condition四问，不是抄所有字，也不能只列名词动词。Rina confirms与Omar updates不同主语动作，复述整体才能发现关系错位。否定和小词虽短却可能决定能否执行。",
  "examples": [
    {
      "english": "Don't send the internal draft to guests on Tuesday.",
      "chinese": "周二别向客发内稿。"
    },
    {
      "english": "After confirmation, update the file and tell design.",
      "chinese": "确认后改文件告设计。"
    },
    {
      "english": "If no reply arrives by noon, report the open item.",
      "chinese": "午前未回则报未决。"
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
  "prompt": "若只听到Tuesday与send会漏什么关键关系？",
  "choices": [
    {
      "id": "option-1",
      "text": "The instruction says not to send the internal draft to guests"
    },
    {
      "id": "option-2",
      "text": "That Tuesday must mean a price"
    },
    {
      "id": "option-3",
      "text": "That all names are already confirmed"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "don't否定决定行为，遗漏会把禁止发内稿听成发送要求。日期与send本身不足，还需对象状态；原文也没说所有名已确认，必须保关系和条件。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Rina未在中午回时应怎么做？",
  "choices": [
    {
      "id": "option-1",
      "text": "Guess both spellings and call them confirmed"
    },
    {
      "id": "option-2",
      "text": "Report the open names and last known version to Pia"
    },
    {
      "id": "option-3",
      "text": "Send the draft to guests instead"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "协调人明确中午报未决及最近已知版再定可继续范围，不授权猜名。另发内稿也违明确禁止，没输入时不能靠替换任务让自己看似完成。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写听后任务摘要，核两名Rina周二午前，确认后改告设计供周三核，未回中午报Pia与现版，周二不发客内稿。要求各动作主语条件清楚而非关键词列表。",
  "successCriteria": [
    "行动人时间齐",
    "否定依赖保留",
    "未回替代动作"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Omar will check two spellings with Rina by Tuesday noon. After confirmation, he updates the file and tells design, which prepares layout for Wednesday review. If Rina hasn't replied, Omar reports the open names and last known version to Pia at noon. He must not guess or send the internal draft to guests on Tuesday. The note keeps actions and conditions together rather than list isolated words.",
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
  "prompt": "先听记四栏，再不看稿口头交接，伙伴故意漏don't或after，你核含义并纠关系。",
  "successCriteria": [
    "不是只抓重词",
    "条件顺序正确",
    "整体复述可执行"
  ],
  "referenceTurnIds": [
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
  "prompt": "新情境：周四三点前向Jo核课程价，确认后改价目告排版，周五核；未回三点报Lee现版，不向学员发草稿。写听后说明并保否定与依赖，不沿用周二姓名。",
  "successCriteria": [
    "周四三点Jo价",
    "确认后改告排版周五核",
    "未回报Lee不发学员"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Check the course prices with Jo by three on Thursday. Only after confirmation should the price page be updated and layout notified for Friday review. If the reply is missing, report the open figures and current version to Lee at three. Do not send the draft to learners. A useful listening note must preserve those conditions and owners, not just the words Thursday, prices and send.",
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
  "markdown": "关表回答：重词send听到是否就该发？未回时先猜还是先报？核对要听don't与对象，不猜按指令报。明天用周四价目说明先听记动作人时条件，再整体读回。关键词帮助抓结构，但否定、after和if等短词不能因不重读就丢掉，真正理解应能产生正确下一步而非漂亮词表。"
}
```
