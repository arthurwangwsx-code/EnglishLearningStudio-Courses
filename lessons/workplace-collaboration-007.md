# 确认任务分工 · Agreeing Who Does What

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "workplace-collaboration-007",
  "revision": 2,
  "categoryId": "workplace-collaboration",
  "title": "确认任务分工",
  "titleEnglish": "Agreeing Who Does What",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "确认任务负责人、输入与截止",
    "区分草拟、核对与最终决定"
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
  "markdown": "虚构团队准备活动简报，任务与人物为合成资料，不代表真实组织流程。"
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
      "name": "Rosa"
    },
    {
      "id": "b",
      "name": "Jay"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Before we start the briefing, can we confirm the split? I'll draft the visitor instructions, but I need the final dates from you.",
      "chinese": "开始简报前确认分工？我写访客指引，但需你最终日期。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes. I'll send the dates by Tuesday at noon. Should I also edit the instructions?",
      "chinese": "好，周二中午前发日期，也改指引吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Not the whole text. Could you check that the dates in my draft match your list? I'll handle the wording.",
      "chinese": "不用全改，可核草稿日期与你清单一致吗？文字我处理。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Agreed. Who gives the final decision before it is sent to visitors?",
      "chinese": "同意，发访客前谁最后决定？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Morgan, the event lead. We prepare and check the draft, then ask Morgan to approve the finished version.",
      "chinese": "活动负责人Morgan，我们先写和查，再请其批准成稿。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "So I'll provide dates and check them in the draft. You write the instructions. Morgan decides on release. Let's put that on the task board with the deadline.",
      "chinese": "我供日期核草稿，你写，Morgan决定发布，把分工截止写板上。"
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
  "explanation": "I'll draft与I'll send用will承诺自己任务，need…from you说明输入依赖。check that…match…限定核对内容，handle the wording区分文字职责。final decision不同于providing input，then说明步骤顺序。任务板记录谁、做什么、何时、依赖谁，比只说we'll work together更可执行；本故事审批属于虚构活动流程，不推广为所有团队。",
  "examples": [
    {
      "english": "I'll provide the dates by Tuesday noon.",
      "chinese": "周二中午前供日期。"
    },
    {
      "english": "Please check that the draft matches the list.",
      "chinese": "请核草稿与清单一致。"
    },
    {
      "english": "We prepare the draft; the lead makes the final decision.",
      "chinese": "我们备稿，负责人作最终决定。"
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
  "prompt": "Jay承担哪些事？",
  "choices": [
    {
      "id": "option-1",
      "text": "Provide dates and check them in the draft"
    },
    {
      "id": "option-2",
      "text": "Write every word and release alone"
    },
    {
      "id": "option-3",
      "text": "Approve Morgan's role"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Jay复述供日期与核草稿日期，Rosa负责措辞，Morgan负责最终发送决定。输入、核对和批准是不同责任，不能集中到一个愿协作的人身上。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Rosa写指引先需要什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Jay's final dates"
    },
    {
      "id": "option-2",
      "text": "A made-up release approval"
    },
    {
      "id": "option-3",
      "text": "Every visitor's private history"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "开头明确需要Jay最终日期，是写作输入依赖。审批在成稿后另找Morgan，访客私人历史既未提也不必要，不能为任务添加无关信息。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写一段任务板摘要，列Rosa写措辞、Jay周二中午供日期并核草稿、Morgan最后决定，说明先拿输入再成稿，不把check等同release。",
  "successCriteria": [
    "三人责任准确",
    "输入与截止",
    "核对批准不同"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Rosa will draft the visitor instructions and handle the wording. Jay will provide the final dates by Tuesday noon and check that the draft matches his list. Once the draft is ready and checked, Morgan, the event lead, will make the final release decision. We'll record those roles and the input deadline on the task board.",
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
  "prompt": "与同伴把一任务分成输入、草拟、核对、决定四步，复述各负责人与一个截止。",
  "successCriteria": [
    "不只说大家一起",
    "依赖顺序明确",
    "不默认越过决定人"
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
  "prompt": "新情境：展览标签由Nia写，Omar周三十点前给展品名并核拼写，负责人Lee决定印刷。写分工，不把Omar核名字解释为可自行印刷。",
  "successCriteria": [
    "Nia写Omar供核",
    "周三十点输入",
    "Lee印刷决定"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Nia will write the exhibition labels. Omar will send the exhibit names by Wednesday at ten and check the spelling in the draft. Lee will decide when the finished labels can be printed. Omar's check is an input review, not permission to print. We'll make the sequence and owners clear before starting.",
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
  "markdown": "回忆：给日期、核日期、决定发送是同一责任吗？周二中午是谁给谁的输入？核对责任分开、Jay给Rosa。用I'll和need…from写两句，再按then复述顺序。明天换展签任务，把输入截止与最终决定分别记录；团队协作清楚并不要求一人包办，也不把某一次核对当作所有后续动作都已授权。"
}
```
