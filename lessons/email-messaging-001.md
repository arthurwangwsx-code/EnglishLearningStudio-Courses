# 读懂邮件基本结构 · Find the Parts of a Short Email

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-001",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "读懂邮件基本结构",
  "titleEnglish": "Find the Parts of a Short Email",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "辨认主题称呼正文请求结束语",
    "从短邮件找出谁需要做什么"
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
  "markdown": "虚构工作邮件只展示语言结构，不含真实地址或附件。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A message with a clear request\n\nSubject: Friday room list\nHi Mina,\nThe room list for Friday is ready. It has the room names and meeting times. Please check your team's room name today. You can reply to this email if a name is wrong. I will send the final list tomorrow morning. Thank you for your help.\nBest,\nLeo\n\n主题：周五房间表。Mina你好，周五房间和时间表准备好了。请今天核团队房名，错了可回复。明早发最终表。谢谢帮助。祝好，Leo。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/email-messaging-001.png",
  "alt": "邮件结构表：主题指出周五房间表，称呼指Mina，正文请求今天核对，Best和Leo是结尾及写信者。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "Subject给主题，不代替正文具体行动。Hi后接读者名字，Best下是发件人。Please check提出请求，today是今天要核对，不是明早才核。I will send说明Leo下一步。阅读时分别找writer、reader、action、time，比只认一句问候更能理解邮件。",
  "examples": [
    {
      "english": "Subject: Friday room list",
      "chinese": "主题：周五房间表"
    },
    {
      "english": "Please check the room name today.",
      "chinese": "请今天核对房名。"
    },
    {
      "english": "I will send the final list tomorrow morning.",
      "chinese": "我明早发最终表。"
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
  "prompt": "谁需要今天核对？",
  "choices": [
    {
      "id": "option-1",
      "text": "Mina"
    },
    {
      "id": "option-2",
      "text": "Leo's printer"
    },
    {
      "id": "option-3",
      "text": "Nobody until tomorrow"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "称呼对象是Mina，正文请她今天核团队房名；Leo负责明早发最终表。不能把发最终表的时间当作读者开始核查的时间。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Best下面的Leo表示什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The writer's name"
    },
    {
      "id": "option-2",
      "text": "The meeting room"
    },
    {
      "id": "option-3",
      "text": "The reader's deadline"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "结构图把结尾和署名列一起，Leo是发件人，不是房间或截止。读者Mina在称呼位置，明辨两人才能正确理解各自行动。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给Leo写回复，称呼正确，说明已看周五房间表、自己的房名正确、谢谢，最后署名Mina。至少写一个完整正文句，不只堆结构标签。",
  "successCriteria": [
    "读者与署名正确",
    "核对结果清楚",
    "有称呼正文结尾"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Leo, thank you for the Friday room list. I have checked our team's room name, and it is correct. Thank you for sending the final list tomorrow. Best, Mina.",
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
  "prompt": "不看结构表，说出邮件主题、读者、今天行动、明天行动，然后读一遍自己的回复。",
  "successCriteria": [
    "辨认双方",
    "时间不混淆",
    "正文完整"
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
  "prompt": "新情境：Jo发周末活动名单，请你今天核自己的名字，明天下午发最终版。用你名字Nia写回复，确认名字正确，包含称呼正文和结束语。",
  "successCriteria": [
    "回复Jo署名Nia",
    "名单名字正确",
    "格式自然完整"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Jo, thanks for the weekend activity list. I have checked my name, and it is correct. I look forward to the final list tomorrow afternoon. Best, Nia.",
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
  "markdown": "关上例信回答：主题等于完整请求吗？Mina今天与Leo明天分别做什么？核对主题只是话题，Mina核房名、Leo发最终表。明天拿一封虚构短邮件，先标写者读者再圈动作时间。自己重写回复时保持真实核对结果，不因为学会格式就编造已经检查。"
}
```
