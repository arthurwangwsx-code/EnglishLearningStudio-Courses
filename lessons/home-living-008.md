# 与室友分配家务 · Sharing the Chores

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-008",
  "revision": 2,
  "categoryId": "home-living",
  "title": "与室友分配家务",
  "titleEnglish": "Sharing the Chores",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "按可用时间分配具体家务",
    "确认频率并提出调整机制"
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
  "markdown": "新室友Iris和Noah讨论共享区域家务。重点是把“帮忙”变成清楚、可调整的安排。"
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
      "english": "Can we agree on a cleaning plan? I don't want either of us to do everything.",
      "chinese": "能商量个打扫计划吗？我不希望任何一个人包揽所有事情。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Sure. I work late on weekdays, but I'm free on Saturday mornings.",
      "chinese": "当然。我工作日晚下班，但周六上午有空。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Could you clean the bathroom once a week? I can clean the kitchen on Wednesdays.",
      "chinese": "你可以每周打扫一次浴室吗？我周三可以打扫厨房。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "That sounds fair. What about the rubbish?",
      "chinese": "这样挺公平。垃圾怎么办？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Let's take turns. I'll take it out this week, and you can do it next week.",
      "chinese": "轮流吧。这周我倒，下周你倒。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Agreed. Let's try this for two weeks and talk again if it doesn't work.",
      "chinese": "同意。先试两周，不合适就再商量。"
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
  "explanation": "Could you…?适合提出具体请求；I can…主动承担任务，两者结合比You must…更利于协商。once a week表示每周一次；take turns表示轮流，但还要说清从谁开始。try this for two weeks是试行期限，不是只打扫一次。安排应包含任务、负责人、频率，并留下重新讨论的机会。",
  "examples": [
    {
      "english": "Could you clean the bathroom once a week?",
      "chinese": "你可以每周打扫一次浴室吗？"
    },
    {
      "english": "I can clean the kitchen on Wednesdays.",
      "chinese": "我可以周三打扫厨房。"
    },
    {
      "english": "Let's take turns taking out the rubbish.",
      "chinese": "我们轮流倒垃圾吧。"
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
  "prompt": "本周谁负责倒垃圾？",
  "choices": [
    {
      "id": "option-1",
      "text": "Noah"
    },
    {
      "id": "option-2",
      "text": "Iris"
    },
    {
      "id": "option-3",
      "text": "Neither of them"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Iris说I'll take it out this week，然后下周由Noah做。take turns只说明轮流，必须结合后面的起始安排才能确定本周负责人。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么两周后再讨论？",
  "choices": [
    {
      "id": "option-1",
      "text": "To cancel all cleaning"
    },
    {
      "id": "option-2",
      "text": "To check whether the plan works"
    },
    {
      "id": "option-3",
      "text": "Because they clean only every two weeks"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "最后一句提出试行两周、不合适再商量，是检查分工是否可行。浴室仍每周打扫，厨房周三打扫，并未把频率改成每两周一次。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "把两人的口头约定写成室友消息，包含浴室和厨房负责人及频率、本周与下周倒垃圾安排，以及两周后的检查，不添加未商量过的处罚规则。",
  "successCriteria": [
    "浴室Noah每周厨房Iris周三",
    "倒垃圾从Iris开始轮流",
    "两周后检查"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Noah will clean the bathroom once a week, and I'll clean the kitchen on Wednesdays. I'll take the rubbish out this week; Noah will do it next week. Let's try the plan for two weeks and then check whether it works for both of us.",
  "minimumWords": 35,
  "maximumWords": 70
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "和虚构室友分配两项家务。先说可用时间，提出请求，再确认一次轮流顺序。",
  "successCriteria": [
    "请求具体可执行",
    "说清时间或频率",
    "得到并复述一致意见"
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
  "prompt": "新情境：你们共用办公室茶水角，Ava周一三在办公室，你周二四在。提议按各自在场日检查杯子，周五由两人轮流补茶包，从你开始，下周五由Ava负责。",
  "successCriteria": [
    "在场日各自检查杯子",
    "周五轮流补茶包",
    "起始顺序明确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you check the cups on Mondays and Wednesdays? I can check them on Tuesdays and Thursdays. Let's take turns buying tea on Fridays. I'll do it this Friday, and you can do it next Friday. We can change the plan if our office days change.",
  "minimumWords": 35,
  "maximumWords": 75
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先回答：谁周三打扫厨房？下周谁倒垃圾？核对Iris和Noah。再解释once a week与for two weeks分别表示什么。不要只说“我们轮流”就结束：补上任务、起始者和下一次负责人。明天选择一个共享空间，用礼貌请求、主动承担、复述确认三步提出分工；如果对方时间改变，练习重新协商，而不是自动把旧安排当作永久承诺。"
}
```
