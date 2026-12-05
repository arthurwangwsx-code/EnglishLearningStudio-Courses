# 用顺序词连接内容 · Use Sequence Words to Guide a Listener

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "presentations-reporting-004",
  "revision": 2,
  "categoryId": "presentations-reporting",
  "title": "用顺序词连接内容",
  "titleEnglish": "Use Sequence Words to Guide a Listener",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用first next then finally组织步骤",
    "让连接词对应实际顺序而非装饰"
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
  "markdown": "虚构成人艺术展助理说明准备作品卡流程，只作一般语言练习。"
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
      "id": "s",
      "name": "Sara"
    },
    {
      "id": "j",
      "name": "Jon"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "s",
      "english": "How do we prepare the artist cards for the small exhibition?",
      "chinese": "小展作品卡怎么准备？"
    },
    {
      "id": "turn-02",
      "roleId": "j",
      "english": "First, we check each artist's name against the list.",
      "chinese": "先对名单核艺术家名。"
    },
    {
      "id": "turn-03",
      "roleId": "s",
      "english": "What comes next? Do we print them now?",
      "chinese": "然后呢，现在印吗？"
    },
    {
      "id": "turn-04",
      "roleId": "j",
      "english": "Not yet. Next, we add the work titles. Then we ask the artists to check the text.",
      "chinese": "还没，接着加作品名，然后请作者核文字。"
    },
    {
      "id": "turn-05",
      "roleId": "s",
      "english": "So we print only after the text check?",
      "chinese": "文字核后才印？"
    },
    {
      "id": "turn-06",
      "roleId": "j",
      "english": "Yes. Finally, we print the cards and place them beside the works.",
      "chinese": "对，最后印卡放作品旁。"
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
  "explanation": "First、Next、Then、Finally提示过程位置，不能随意交换动作。only after强调先核后印的依赖，not yet回答尚未到此步骤。finally是本流程最后阶段，不表示任何情境都只能用四步。连接词帮助听众，但若步骤错误，加再多then也不会使过程正确。",
  "examples": [
    {
      "english": "First, we check the names.",
      "chinese": "首先核姓名。"
    },
    {
      "english": "Next, we add the titles. Then the artists check the text.",
      "chinese": "再加标题，然后作者核文字。"
    },
    {
      "english": "Finally, we print the cards.",
      "chinese": "最后印卡。"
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
  "prompt": "印刷前要做什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Place blank cards beside works"
    },
    {
      "id": "option-2",
      "text": "Ask artists to check the text"
    },
    {
      "id": "option-3",
      "text": "Remove every work title"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Jon明确请艺术家核文字后才印，包含姓名和作品名输入。先放空卡或删标题都不在所述流程中，不能把finally的动作提前而无视依赖。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Next和Then在本课主要作用是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "To mark the order of actions"
    },
    {
      "id": "option-2",
      "text": "To change the artist names"
    },
    {
      "id": "option-3",
      "text": "To prove the printed cards are already delivered"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "它们引导听众按顺序理解步骤，本身不改变姓名或证明实际交付。语言介绍流程和现实中已经执行完流程是两个层面的事实。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写一段作品卡准备说明，按核作者名、加作品名、作者核文字、最后印并放作品旁四段顺序，使用连接词并保留核后才印的要求。",
  "successCriteria": [
    "四阶段顺序正确",
    "连接词有对应动作",
    "核后才印"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "First, we check each artist's name against the list. Next, we add the work titles. Then we ask the artists to check the text. Finally, after that check, we print the cards and place them beside the works.",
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
  "prompt": "不看正文给同伴讲步骤，对方故意问先印再核行吗，解释本流程顺序。",
  "successCriteria": [
    "动作清楚",
    "连接词自然",
    "不把说过当做过"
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
  "prompt": "新情境：成人课程证书流程先核学习者姓名、再加课程名、然后请负责人核文字、最后印交前台。写步骤说明，不沿用艺术家作品信息。",
  "successCriteria": [
    "课程证书新情境",
    "四步骤及核后印",
    "连接词清楚"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "First, we check each learner's name. Next, we add the course title. Then the coordinator checks the certificate text. Finally, after that check, we print the certificates and give them to reception. We do not print before the check.",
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
  "markdown": "闭书回答：Then后与Finally后各做什么？只加连接词能纠正错误流程吗？核对先作者核字、最后印放，不会自动纠错。明天用证书情境从记忆讲流程，伙伴复述并找依赖。连接词要服务实际顺序，别把本题四步当成所有工作都必须四步的模板。"
}
```
