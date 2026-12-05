# 转述与时态呼应 · Report Speech from a New Time and Viewpoint

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "grammar-patterns-018",
  "revision": 2,
  "categoryId": "grammar-patterns",
  "title": "转述与时态呼应",
  "titleEnglish": "Report Speech from a New Time and Viewpoint",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "转述陈述时调整人称时间和常见时态",
    "按仍然有效的情境理解非强制后移"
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
  "markdown": "周二同事向周一缺席者转述排练安排。直接引语与周二报告视角不同，变换需看事实是否仍成立。"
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
      "name": "Iris"
    },
    {
      "id": "b",
      "name": "Noah"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "You missed Monday's rehearsal briefing. I'm reporting it on Tuesday, so I'll make the dates clear. Lea said, 'I'll send the revised script tomorrow.'",
      "chinese": "你错过周一说明，我周二转述说清日期。Lea当时说明天发修订稿。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "So Lea said she would send it on Tuesday, which is today for us. Has it arrived yet? I don't want to confuse her tomorrow with Wednesday.",
      "chinese": "所以她说周二发，即今天，到了吗？别混成周三。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Not yet. She also said, 'I have checked the opening scene.' I can report that she said she had checked it before the briefing ended.",
      "chinese": "还没，她还说已查开场，我可说她说在说明结束前已查。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "And what did she say about the rehearsal room? Is the next session still in the studio beside the library?",
      "chinese": "房间呢，下次仍图书馆旁工作室吗？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Yes. She said the studio is available every Wednesday. It is still true on our calendar, so I can keep is when I pass on that continuing information.",
      "chinese": "是，她说工作室每周三可用，日历仍真，转述可保is。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Then I'll note the promised script for Tuesday, the earlier scene check and the continuing room arrangement separately. Reporting a promise doesn't prove the file has already been sent.",
      "chinese": "分开周二稿承诺、早先检查、继续房安排；转述承诺非稿已发证明。"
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
  "explanation": "过去报告动词said后常后移：will→would，have checked→had checked；I→she按说者身份变。tomorrow从周一视角是周二，周二转述可写on Tuesday/today，不机械永远换next day而仍含糊。信息仍真或相关可保现在时，如said studio is available；后移是常见选择非每句强制。say that与tell someone that区分，不能单说she told that而缺听者。",
  "examples": [
    {
      "english": "Lea said she would send it on Tuesday.",
      "chinese": "Lea说她周二会发。"
    },
    {
      "english": "She said she had checked the scene.",
      "chinese": "她说已检查场景。"
    },
    {
      "english": "She told me the studio is available every Wednesday.",
      "chinese": "她告诉我工作室每周三可用，目前仍真。"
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
  "prompt": "周一的tomorrow在周二转述中实际指哪一天？",
  "choices": [
    {
      "id": "option-1",
      "text": "Wednesday automatically"
    },
    {
      "id": "option-2",
      "text": "Tuesday, today in the reporting context"
    },
    {
      "id": "option-3",
      "text": "Any day after the next rehearsal"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "直接发言周一，明天就是周二；报告发生周二，宜明确周二或今天。不能只见tomorrow就沿用报告者的明天而挪至周三，需建立两时间视角。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪句符合仍然有效的周三场地信息？",
  "choices": [
    {
      "id": "option-1",
      "text": "She said the studio is available every Wednesday."
    },
    {
      "id": "option-2",
      "text": "Present tense must never appear after said."
    },
    {
      "id": "option-3",
      "text": "She told that the script has certainly been sent."
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "仍真相关的信息可保现在时，said不强制每个从句后移。第三项tell缺对象且把承诺变成已发事实，语法结构和证据意义都不正确。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写周二给缺席同事的报告，转述Lea周一说次日发稿、已查开场与每周三场地仍有效。明确周二稿尚未收到，不把would send写成has sent的结果。",
  "successCriteria": [
    "人称日期视角正确",
    "后移与持续现在有依据",
    "承诺不当已完成"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "At Monday's briefing, Lea said she would send the revised script on Tuesday, which is today. She also said she had checked the opening scene. She told us the studio is available every Wednesday, and that arrangement remains on the calendar. We haven't received the script yet, so this reports her promise rather than confirms delivery. I'll check for the file before telling the group it has arrived.",
  "minimumWords": 60,
  "maximumWords": 135
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "录一段隔天转述，先读虚构直接句，再改人称时态日期报告。补一句什么仍真或什么未核实。",
  "successCriteria": [
    "视角可追踪",
    "形式变化有意义",
    "事实状态清楚"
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
  "prompt": "新情境：经理周四说I will call the supplier tomorrow和The office opens at eight，周五你转述，开门规律仍真、电话未确认。写报告注明日期，不把电话说成已打。",
  "successCriteria": [
    "周四周五不混",
    "常态可保现在",
    "承诺状态准确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "On Thursday, the manager said she would call the supplier on Friday, which is today. I haven't confirmed whether the call has happened. She also told us the office opens at eight, and that routine is still current. I'll keep the promised action separate from the continuing opening time so that readers don't mistake a reported intention for a completed call.",
  "minimumWords": 60,
  "maximumWords": 135
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "离开文本回答：said后是否每句都必须后移？周一tomorrow在周二报告时是哪日？核对不必须与周二。明天自己写一直接引语和隔天报告，核人称、时态、日期三个变化，再说明一条仍真信息。也问tell后是否有接收者；明确报告对象和证据状态，避免格式改对却把承诺传成完成事实。"
}
```
