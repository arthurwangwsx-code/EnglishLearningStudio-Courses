# 工作场景句型迁移 · Use Grammar to Explain a Work Request

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "grammar-patterns-015",
  "revision": 2,
  "categoryId": "grammar-patterns",
  "title": "工作场景句型迁移",
  "titleEnglish": "Use Grammar to Explain a Work Request",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "整合完成时条件句情态请求与关系从句",
    "根据沟通目的选择结构"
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
  "markdown": "同事为员工读书会准备房间与材料，不涉及真实公司数据。用结构解释现状、限制与下一步。"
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
      "name": "Maya"
    },
    {
      "id": "b",
      "name": "Jon"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "We've booked the meeting room for Thursday, but we haven't printed the discussion sheets yet. Could you check the file that I sent this morning?",
      "chinese": "周四会议室已订，讨论纸未印，能查今早文件吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes. Is it the document with three questions, or the version that includes the reading list? I can see both in the folder.",
      "chinese": "三题版还是带书单版？文件夹都有。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Use the version that includes the reading list. The colleague who leads the first discussion asked us to keep the list on the final page.",
      "chinese": "用含书单版，首讨论主持同事要末页保留。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "If the printer is available after lunch, I'll make fifteen copies. We don't have to print the whole article because everyone already has the link.",
      "chinese": "午后打印机可用就印十五份，不必全文，大家有链接。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "That sounds right. If we had a bigger room, we could invite more people, but fifteen is our current limit. Please don't add extra guests yet.",
      "chinese": "大房可多邀，但现限十五，先别增客。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "I'll check the correct file, print when the machine is free and tell you when it's done. I won't treat the larger event as an agreed plan.",
      "chinese": "核文件机器空再印告完成，不把大活动想象当确定。"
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
  "explanation": "完成时说与现在相关的进展，Could you查文件作礼貌请求，that/who从句辨认版本和负责人。if printer is available配will是现实条件；if we had bigger room配could是当前没有的大房假设。don't have to说明不必印全文，不是禁止阅读。整段并非每句越复杂越好，应先确保版本、数量、条件和状态可行动。",
  "examples": [
    {
      "english": "We haven't printed the sheets yet.",
      "chinese": "纸还没印。"
    },
    {
      "english": "Could you check the file that I sent?",
      "chinese": "能查我发的文件吗？"
    },
    {
      "english": "If the printer is free, I'll make fifteen copies.",
      "chinese": "机器有空就印十五份。"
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
  "prompt": "实际应打印哪一份？",
  "choices": [
    {
      "id": "option-1",
      "text": "The version including the reading list"
    },
    {
      "id": "option-2",
      "text": "Any file with the same first word"
    },
    {
      "id": "option-3",
      "text": "Only the entire linked article"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Maya明确含书单版并保留末页书单。关系从句用于区分同目录两版，不能仅按文件开头相似或把不必打印全文理解成必须全文。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项是当前假设而非已安排？",
  "choices": [
    {
      "id": "option-1",
      "text": "The Thursday room booking"
    },
    {
      "id": "option-2",
      "text": "Inviting more people in a bigger room they don't have"
    },
    {
      "id": "option-3",
      "text": "Checking the file sent this morning"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "if we had a bigger room表示与当前条件有距离的设想，现限十五。房间已订、文件可检查是本次真实步骤，不能把复杂假设直接升级成更多邀约。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写同事任务回执，含已订未印、含书单正确版本、午后机器空印十五份、不必全文与大房仅假设。选择必要结构组成连贯消息，不只列四种语法名称。",
  "successCriteria": [
    "版本数量无误",
    "进展与条件清楚",
    "假设不当承诺"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We've booked the room for Thursday, but the sheets haven't been printed yet. I'll check the version that includes the reading list and keep the list on the final page. If the printer is free after lunch, I'll make fifteen copies. We don't have to print the whole article. A larger event remains hypothetical because our current room holds fifteen.",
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
  "prompt": "录一段工作回执，先现状、再请求或承诺、最后限制。录完检查听者能否知道下一步而不仅听到复杂句。",
  "successCriteria": [
    "任务具体",
    "结构有用途",
    "状态不混"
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
  "prompt": "新情境：培训室已订但耳机未收齐，需要同事检查贴蓝标的一箱；若中午到货就布置十二座，大教室尚无。写消息含关系从句与现实条件，不复用读书会打印。",
  "successCriteria": [
    "设备培训新任务",
    "蓝标箱可辨认",
    "十二座条件明确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We've booked the training room, but we haven't collected all the headphones yet. Could you check the box that has the blue label? If the remaining equipment arrives by noon, we'll prepare twelve places this afternoon. If we had a larger room, we could invite another group, but that isn't our current arrangement.",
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
  "markdown": "闭书回答：辨认含书单版用哪段从句？不必全文是否等于禁止全文？核对that includes the reading list与不是。明天把同样任务换成设备或活动，用现状、条件、辨认三提示写新回执。再问自己假设是否被误写成已订；能让收件人准确执行并知道限制，比一段堆满复杂结构的消息更能体现语法迁移。"
}
```
