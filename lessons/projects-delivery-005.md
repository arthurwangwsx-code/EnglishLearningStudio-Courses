# 完成简单任务交接 · Hand Over a Small Task Clearly

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-005",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "完成简单任务交接",
  "titleEnglish": "Hand Over a Small Task Clearly",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "交接时说明现有成果与接收者下一步",
    "确认收到和理解而不误写全部完成"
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
  "markdown": "虚构成人读书活动接待表交接，所有姓名与材料为合成练习。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## What the next person needs to know\n\nHi Jo, the reading-event name list is ready in the shared event folder. It lists twelve confirmed participants. Two spellings are marked for checking with the organiser, so please don't print the badges yet. Could you check those spellings today, update the list and tell Mina when it is ready for printing? Please reply to confirm that you have the list and understand the next step. Thanks, Eli.\n\nJo，读书活动表在共享活动夹，十二位已确认参加者，两拼写标待组织者核，暂别印名牌。请今天核改后告诉Mina可印。回信确认拿到并理解下一步。Eli。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "ready in the folder说明文件在，但两拼写标待核，不能把ready泛读最终可印。Could you check…update…tell…列接手动作，reply to confirm receipt and understanding不等于声称都已核完。交接包含位置、范围、缺项、下一人和通知对象，简短也可以让人不必猜下一步。",
  "examples": [
    {
      "english": "Two spellings are marked for checking.",
      "chinese": "两拼写标待核。"
    },
    {
      "english": "Please don't print the badges yet.",
      "chinese": "暂别印名牌。"
    },
    {
      "english": "Reply to confirm you have the list and understand the next step.",
      "chinese": "回复确认拿到及理解下一步。"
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
  "prompt": "Jo接手后先做什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Print all badges without checking"
    },
    {
      "id": "option-2",
      "text": "Check the two marked spellings with the organiser"
    },
    {
      "id": "option-3",
      "text": "Delete Mina from every activity"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "两拼写是明确缺项，要先找组织者核改，再通知Mina可印。表在文件夹不等于印刷终稿，删除Mina也不是任何被要求的交接动作。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "收到交接的确认应说明什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Receipt and understanding, without claiming the checks are already finished"
    },
    {
      "id": "option-2",
      "text": "That the entire project is closed immediately"
    },
    {
      "id": "option-3",
      "text": "That all twelve people attended yesterday"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Eli请求确认拿到表和理解下一步，而非核查已做完或活动已出席。确认消息要符合当前阶段，不能把接收交接扩写成所有后续事实都完成。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Jo写交接确认，已拿到十二位已确认参加者的名单、理解先今天核两拼写改表再告诉Mina可印，当前不会先印。不虚称自己已核过，表达接下来将做。",
  "successCriteria": [
    "收到与范围准确",
    "两拼写下一步",
    "通知Mina和暂不印"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thanks, Eli. I have the list of twelve confirmed participants. I understand that two spellings need checking with the organiser today. I'll update them and tell Mina when the list is ready for printing. I won't print the badges before that check.",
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
  "prompt": "交出者讲位置范围缺项，接收者用自己的话复述下一步，检查是否把收到当作做完。",
  "successCriteria": [
    "交接有足够上下文",
    "接手能复述",
    "状态不混淆"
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
  "prompt": "新情境：成人展览十件作品表在共享夹，三标题待作者核；你Tia接手今天核改后告诉Omar可印标签，先不印。写接收确认，不沿用姓名名牌任务。",
  "successCriteria": [
    "十作品三标题",
    "今天核作者改表",
    "通知Omar后再印"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thanks, I have the list of ten artworks from the shared folder. Three titles still need checking with the artists. I'll check and update them today, then tell Omar when the list is ready for label printing. I won't print before that check. Tia.",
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
  "markdown": "闭书回答：交接确认是否等于核查已完成？两拼写未核时表在夹里能直接印吗？核对不等，不能。明天用十件作品三标题接手，复述位置范围、自己动作、通知对象和暂不做什么。交接顺畅取决于下一人能理解并行动，不是只回复收到两个字或立即把任务勾完成。"
}
```
