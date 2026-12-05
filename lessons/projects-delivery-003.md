# 确认任务负责人 · Confirm Who Owns Each Task

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-003",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "确认任务负责人",
  "titleEnglish": "Confirm Who Owns Each Task",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "用负责人与动作配对说明任务分工",
    "区分提供帮助和最终负责"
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
  "markdown": "虚构成人学习活动团队制作接待卡，职责为本项目约定。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Three people, three clear responsibilities\n\nFor the welcome-card project, Mei writes the text, Omar checks the room names and Lina prepares the layout. Mei can ask Lina for help with a long sentence, but Mei still owns the text task. Omar sends room corrections to Mei before Lina makes the final layout. Everyone can help, but each task has one named owner in this small team.\n\n接待卡Mei写字、Omar核房名、Lina排版。Mei可问Lina长句帮助但写字仍Mei负责。Omar把房名修正给Mei，Lina再最终排版。都可帮，各任务指定负责人。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/projects-delivery-003.png",
  "alt": "责任表：Mei写文字并用房名修正，Omar核房名给Mei，Lina收到修正文字后排版；帮助不改变原负责人。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "is responsible for/owns the task在此说负责，不指财产所有权。can help with说明协助，不自动换负责人。before Lina…说明交接顺序，named owner避免以everyone泛称没人具体负责。本题单一责任人是小团队约定，不宣称所有组织都必须同样分工。",
  "examples": [
    {
      "english": "Mei is responsible for the text.",
      "chinese": "Mei负责文字。"
    },
    {
      "english": "Lina can help, but Mei still owns that task.",
      "chinese": "Lina可帮，Mei仍负责。"
    },
    {
      "english": "Omar sends corrections before Lina prepares the layout.",
      "chinese": "Omar先给修正，Lina再排。"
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
  "prompt": "Lina帮改一句时谁仍负责文字？",
  "choices": [
    {
      "id": "option-1",
      "text": "Nobody"
    },
    {
      "id": "option-2",
      "text": "Mei"
    },
    {
      "id": "option-3",
      "text": "Omar automatically"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "课文明说Lina可帮但Mei仍是文字负责人。协助与责任转移不同，不能因多人参与就没人负责，也不能把核房名者自动换成写字负责人。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Omar的房名修正先给谁？",
  "choices": [
    {
      "id": "option-1",
      "text": "Mei, before final layout"
    },
    {
      "id": "option-2",
      "text": "Visitors after printing only"
    },
    {
      "id": "option-3",
      "text": "An unnamed person with no task"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "表与正文都将修正交给Mei整文字，然后Lina排最终版。等印后才给访客不符合交接顺序，泛称某人也失去本课明确分工的信息。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写小团队分工，含Mei文字、Omar房名核后给Mei、Lina收修正后排版；Lina可帮长句但Mei仍负责，不把大家帮忙写成无负责人。",
  "successCriteria": [
    "三人动作准确",
    "交接顺序明确",
    "帮助不自动改责任"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Mei owns the text task. Omar checks room names and sends corrections to Mei. Lina prepares the layout after the text is corrected. Lina can help with a sentence, but Mei remains responsible for the text.",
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
  "prompt": "三人分别说自己负责与交给谁，再加一次协助请求，检查是否误把帮忙当责任已转移。",
  "successCriteria": [
    "明确动作人",
    "交接可复述",
    "协助范围清楚"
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
  "prompt": "新情境：成人作品册Sam写简介、Jo核作者名给Sam、Eve排版。Eve可帮短句但Sam仍负责文字。写分工，不沿用房间卡名字。",
  "successCriteria": [
    "Sam Jo Eve对应",
    "姓名修正先整合",
    "帮忙与负责分开"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Sam is responsible for the introductions. Jo checks the artists' names and sends corrections to Sam. Eve prepares the layout after the corrected text arrives. Eve can help shorten a sentence, but Sam still owns the writing task.",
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
  "markdown": "关表回答：大家都帮忙是否等于不用指定负责人？帮一句是否自动接管全任务？核对本团队仍指定，不自动。明天换作品册分工，伙伴应能复述谁写、谁核、谁排以及交给谁。语言清楚能减少任务落空，但本课小团队安排不应被说成任何组织唯一正确的管理制度。"
}
```
