# 说明简单服务时间 · Explain Simple Service Hours

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-004",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "说明简单服务时间",
  "titleEnglish": "Explain Simple Service Hours",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "准确介绍工作日周末服务时段",
    "区分开放时间与顾客应到访的可行时段"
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
  "markdown": "虚构成人课程咨询台时间表，不代表任何真实机构营业时间。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## When the course desk is open\n\nThe course advice desk is open from nine to five, Monday to Friday. On Saturday, it opens at ten and closes at two. It is closed on Sunday. A visitor wants to come at three on Saturday. That time is too late for this desk, so the assistant explains the Saturday hours and asks whether a time before two would work instead.\n\n课程咨询台周一至五九至五，周六十至二，周日关。访客周六三点来太晚，员工说明周六时段，问两点前是否有合适时间。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/customers-service-004.png",
  "alt": "虚构咨询台表：周一至五九点到十七点，周六十点到十四点，周日关闭；周六十五点不在服务时段。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "is open from…to讲时段，opens at/closes at讲开关时点，is closed讲状态。Saturday three晚于two，应给正确时段再问可否调整，不直接说任何时间都行。before two不包括两点之后，本题也没有承诺临近关门时一定能完成所有咨询，真实预约仍可按需要问。",
  "examples": [
    {
      "english": "We're open from nine to five on weekdays.",
      "chinese": "工作日九至五开放。"
    },
    {
      "english": "On Saturday, we close at two.",
      "chinese": "周六两点关。"
    },
    {
      "english": "Would a time before two work for you?",
      "chinese": "两点前有适合你的时间吗？"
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
  "prompt": "周六下午三点可去该台咨询吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, it closes at five every day"
    },
    {
      "id": "option-2",
      "text": "No, Saturday closing is two"
    },
    {
      "id": "option-3",
      "text": "Yes, Sunday hours apply"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "表中周六十四点关，十五点已过；工作日十七点不能套周末，周日则关闭。服务时间要匹配具体星期，不能只记一个最晚关门数字。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪句说明开放状态？",
  "choices": [
    {
      "id": "option-1",
      "text": "It is closed on Sunday"
    },
    {
      "id": "option-2",
      "text": "It opens at three on Saturday"
    },
    {
      "id": "option-3",
      "text": "It closes at ten on Saturday"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "周日关闭与表一致，周六十点是开门不是关门，三点也不在周六服务范围。相同数字与open/close组合不同会改变含义，需一起读。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给想周六三点来的访客写回复，说明周六十到二所以三点太晚，请问两点前能否来；可补工作日九至五、周日关，不承诺超时服务。",
  "successCriteria": [
    "周六时段正确",
    "三点不可与替代询问",
    "其他星期不混"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The advice desk is open from ten to two on Saturday, so three is too late. Would a time before two work for you? We're also open from nine to five on weekdays, but closed on Sunday.",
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
  "prompt": "访客分别问周六三点与周日，你看表解释并提供一个符合表的时段选择。",
  "successCriteria": [
    "星期匹配",
    "open close不倒",
    "替代有依据"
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
  "prompt": "新情境：虚构艺术咨询台周二至五十至六、周六十一至三、周日周一关。顾客周六四点想来，写说明并问三点前是否合适，不照搬原表。",
  "successCriteria": [
    "新周六十一至三",
    "四点太晚",
    "三点前替代有据"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Our art advice desk opens at eleven and closes at three on Saturday, so four is too late. Could you come before three instead? We're open ten to six from Tuesday to Friday, and closed on Sunday and Monday.",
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
  "markdown": "关表回答：周六十点是开还是关？工作日五点能否套到周六？核对开门，不能。明天换艺术咨询台表说各时段，再回答一个超时请求。给替代应落在真实表范围，不为了礼貌说任何时间都行，也不要把开门到关门的时段自动理解成无须询问的无限服务承诺。"
}
```
