# 补充自己的观点 · Adding a Point Without Dismissing Others

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-007",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "补充自己的观点",
  "titleEnglish": "Adding a Point Without Dismissing Others",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "连接前一个观点再补充理由",
    "把新增观点变成可讨论的问题"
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
  "markdown": "虚构团队讨论培训资料形式，不使用真实产品或用户信息。"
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
      "name": "Tara"
    },
    {
      "id": "b",
      "name": "Hugo"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "A short training video would show the process clearly. People could see each step instead of read a long explanation.",
      "chinese": "短培训视频可看每步而非长说明。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Could I add a point to that? I agree the demonstration would help, and a short written summary could make the steps easier to find later.",
      "chinese": "可补一点吗？赞同演示有助，短文字摘要可日后易找步骤。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Are you suggesting we replace the video with a document?",
      "chinese": "建议用文替视频？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "No, I'm suggesting both for different uses. Some people may want to revisit one step without playing the whole clip again.",
      "chinese": "不是，两种用途，某些人只想重看一步不播全片。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "That makes sense. What should the summary include?",
      "chinese": "有道理，摘要放什么？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Perhaps the step names and key questions, not a transcript of every word. Could we test whether a small summary supports the video without creating another long document?",
      "chinese": "或步骤名关键问题，非逐字稿，可试小摘要是否辅助而非又造长文？"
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
  "explanation": "Could I add a point to that?接前文补充，I agree…and…承认已有理由再扩展。both for different uses避免被误解成取代，without playing the whole clip说明具体场景。perhaps和could we test使建议可讨论，not a transcript收窄内容。补充观点应说带来什么新用途，不只用also列更多工作而不给理由。",
  "examples": [
    {
      "english": "Could I add a point to that?",
      "chinese": "可在此补一点吗？"
    },
    {
      "english": "I'm suggesting both for different uses.",
      "chinese": "建议两者服务不同用途。"
    },
    {
      "english": "A short summary could help people revisit one step.",
      "chinese": "短摘要可帮重访一步。"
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
  "prompt": "Hugo是否建议删掉视频？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, replace it completely"
    },
    {
      "id": "option-2",
      "text": "No, combine video and a short summary for different uses"
    },
    {
      "id": "option-3",
      "text": "Yes, stop every form of training"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Hugo澄清两者服务不同用途，支持演示同时补便于查步骤的文字。补充不等于取代，Tara的问句也不能直接当最终提案。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "摘要提议包含什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Every spoken word as a long transcript"
    },
    {
      "id": "option-2",
      "text": "Step names and key questions"
    },
    {
      "id": "option-3",
      "text": "Unrelated tasks from every team"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Hugo想简短步骤名与关键问题，明确非逐字稿，避免另增长文。新增资料需围绕使用目的，不能因also就无限扩展范围。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Hugo写补充发言，承接视频清楚的优点，补短文字利日后查一步，说明两者非替代、范围为步骤名问题并提小试用。",
  "successCriteria": [
    "承接原观点",
    "新增使用场景",
    "范围与试用问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could I add a point? I agree a video would make the process visible. A short written summary could help people return to one step without replaying the whole clip. I'm suggesting both for different uses, not replacing the video. Could we try a summary of step names and key questions rather than a full transcript?",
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
  "prompt": "先复述同伴一点价值，再用Could I add提出一个不同使用场景和具体建议。",
  "successCriteria": [
    "不是假赞同后全否定",
    "理由具体",
    "新增范围可讨论"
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
  "prompt": "新情境：社区导览用现场讲解，你认可互动，再补一张简图便于独自重访，不要求逐句印讲稿。写补充与小范围试用问题，不沿用视频播放。",
  "successCriteria": [
    "认可现场互动",
    "简图支持重访",
    "非替代长逐字稿"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could I add something to the live tour idea? I like that visitors can ask questions in person. A small map could also help them revisit a place independently afterwards. I'm suggesting a support tool, not replacing the guide or printing every spoken sentence. Could we test a simple route map with the main stops first?",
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
  "markdown": "回忆：补文字是否一定删视频？“步骤名”与“逐字稿”范围相同吗？核对都不同。练承接、补用途、收范围三个句子，再问可否小试。明天换现场导览简图，用真实新增使用情境支持观点；建设性补充不只是多要一项产出，也要让大家知道它怎样帮助已有方案。"
}
```
