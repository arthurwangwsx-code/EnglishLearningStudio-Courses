# 主持简短同步沟通 · Running a Short Team Check-In

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "workplace-collaboration-014",
  "revision": 2,
  "categoryId": "workplace-collaboration",
  "title": "主持简短同步沟通",
  "titleEnglish": "Running a Short Team Check-In",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "用简短同步明确进展下一步和求助",
    "在多角色交流中限制跑题并确认行动"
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
  "markdown": "三角色虚构团队同步，可用播放模式听不同说话人，或选一个角色练习。任务不使用真实工作数据。"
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
      "name": "Em"
    },
    {
      "id": "b",
      "name": "Tao"
    },
    {
      "id": "c",
      "name": "Rae"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Let's use three minutes for a quick check-in: what's ready, what's next, and where do you need help? Tao, could you start?",
      "chinese": "三分钟同步：已好、下一步、需助。Tao先？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "The room list is checked. Next I'll update the visitor sheet, but I'm waiting for two arrival times from the contact team.",
      "chinese": "房间表已核，下一步访客表，待联系组两到达时间。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "I can ask the contact team for those times after this meeting. Is the full visitor sheet needed today?",
      "chinese": "会后可问，今天要整表吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Only the first page is needed by four. The remaining pages can follow tomorrow.",
      "chinese": "四点前只首面，其余明天。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Good, let's record Rae asking for the two times and Tao preparing page one. Rae, your update?",
      "chinese": "记录Rae问两时间，Tao备首面。Rae进展？"
    },
    {
      "id": "turn-06",
      "roleId": "c",
      "english": "The signs are drafted. I need a wording check on one entrance sentence. I can send it to you after this.",
      "chinese": "标牌草稿已好，入口一句需核措辞，会后发你。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Yes, I'll review that sentence by noon. A longer design discussion can be separate so this check-in stays short.",
      "chinese": "好，中午前核该句，长设计讨论另约，保持同步短。"
    },
    {
      "id": "turn-08",
      "roleId": "b",
      "english": "Before we finish, can we repeat the owners and deadlines? I don't want the useful offers to stay as vague ideas.",
      "chinese": "结束前复述责任截止，免有用提议停在模糊。"
    },
    {
      "id": "turn-09",
      "roleId": "a",
      "english": "Rae asks for times, Tao prepares page one by four, and I review the sentence by noon. We'll confirm any missing reply in the task thread.",
      "chinese": "Rae问时间、Tao四点首面、我中午句子，缺回复在任务串确认。"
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
  "explanation": "check-in用what's ready、what's next、need help结构，only page one needed by four收窄需求。after this meeting让细节会后处理，a separate discussion避免跑题。offer to help需转为owner and deadline才便于执行。三角色时姓名复述比一直说you更清楚；简短会议不等于省掉最后行动确认，也不把草稿误称最终。",
  "examples": [
    {
      "english": "What's ready, what's next, and where do you need help?",
      "chinese": "已好什么、下步什么、哪里需助？"
    },
    {
      "english": "Let's take the longer discussion separately.",
      "chinese": "长讨论另开。"
    },
    {
      "english": "Before we finish, let's repeat owners and deadlines.",
      "chinese": "结束前重复负责人截止。"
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
  "prompt": "今天四点真正需要什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Only page one of the visitor sheet"
    },
    {
      "id": "option-2",
      "text": "Every page and a redesigned office"
    },
    {
      "id": "option-3",
      "text": "Nothing at all"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Tao明确今天只首面，其余明天。需求被收窄有助分配，不能把first page扩成全部或忽略已有四点期限。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Em中午前承担什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Reviewing one entrance sentence"
    },
    {
      "id": "option-2",
      "text": "Obtaining every arrival time personally"
    },
    {
      "id": "option-3",
      "text": "Finishing all signs without Rae"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Em同意中午前核一入口句，Rae去问时间、Tao备首面。多角色同步要逐一配人任务，不能因为主持会就默认其包办全部。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Em写会后摘要，列Rae问两到达时间、Tao四点备首面其余明天、Em中午核入口句，长设计另谈；保持简洁并说明缺回复在任务串确认。",
  "successCriteria": [
    "三人动作匹配",
    "范围与截止",
    "长讨论分开后续明确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Rae will ask the contact team for the two missing arrival times. Tao will prepare page one of the visitor sheet by four; the remaining pages can follow tomorrow. Em will review the entrance sentence by noon. We'll keep the longer design discussion separate and confirm any missing reply in the task thread so the owners and next actions remain clear.",
  "minimumWords": 45,
  "maximumWords": 105
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "三人或一人分角色演练三分钟同步，每人说已做下一步求助，主持结尾复述动作。",
  "successCriteria": [
    "角色轮次清楚",
    "不展开所有细节",
    "最后责任截止具体"
  ],
  "referenceTurnIds": [
    "turn-08",
    "turn-09"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：三人社区同步，Jo已核票数待两位志愿到场时间，Pat会后去问，Lee中午前核一条标牌，Jo三点备首张名单，剩余次日。写简短纪要，详细宣传另谈。",
  "successCriteria": [
    "Pat问Jo备Lee核",
    "中午三点与次日范围",
    "宣传讨论另分"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Pat will ask for the two missing volunteer arrival times after the check-in. Jo will prepare the first list by three, with the remaining lists following tomorrow. Lee will check the sign wording by noon. The detailed publicity discussion will be separate. We'll use the agreed task thread to confirm replies rather than let the offers remain unassigned ideas.",
  "minimumWords": 45,
  "maximumWords": 105
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上对话回答：主持Em是否负责所有工作？今天首面与明天其余是否能省略？核对不是、范围很重要。按姓名、动作、截止写三行再口头复述。明天用社区三角色同步，控制话轮但保留求助；简短不应变成信息含糊，详细讨论另开也不表示不再处理。"
}
```
