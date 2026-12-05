# 询问近况并回应 · Catching up without asking too much

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "daily-connections-009",
  "revision": 2,
  "categoryId": "daily-connections",
  "title": "询问近况并回应",
  "titleEnglish": "Catching up without asking too much",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "从近况消息中识别变化、原因与接下来的计划。",
    "用开放但不过度私人的问题接续对方的近况。"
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
  "markdown": "你与几个月没见的朋友重新联系。阅读近况消息，选择一个对方已经主动提及的话题继续，而不是要求解释全部私人情况。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## An update from Malik\n\nHi Jess, it's lovely to hear from you. Things are a little different now. I started a new job at a local museum last month. The first few weeks were busy because I was learning the ticket system, but I feel more comfortable now. I work some weekends, so I don't go to the Saturday swimming group as often. I'm hoping to try the evening session next week. My family is doing well, although my brother has moved to another city. What have you been up to? Are you still learning to play the guitar? Malik\n\nJess，很高兴收到你的消息。现在有些变化了。我上个月开始在当地博物馆工作。最初几周忙着学习售票系统，不过现在自在多了。我有时周末上班，因此不再像以前那样经常参加星期六游泳小组。我希望下星期试试晚间时段。家人都不错，不过弟弟搬去了另一个城市。你最近在做什么？还在学吉他吗？Malik"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "How have you been?和What have you been up to?可用来重启久未联系的交流，前者较宽泛，后者常问近来做了什么。对方主动说出新工作、时间安排或兴趣时，可以选择一个话题跟进。last month说明已发生的时间；I'm hoping to…表达打算或期待，不等于事情已经完成。回应时先承认变化，再问具体而不冒犯的问题。",
  "examples": [
    {
      "english": "How have you been since we last met?",
      "chinese": "上次见面之后你过得怎么样？"
    },
    {
      "english": "How is the new job going?",
      "chinese": "新工作进展如何？"
    },
    {
      "english": "I'm hoping to join the evening class next week.",
      "chinese": "我希望下星期参加晚间课程。"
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
  "prompt": "Why does Malik go to the Saturday swimming group less often?",
  "choices": [
    {
      "id": "option-1",
      "text": "He works on some weekends."
    },
    {
      "id": "option-2",
      "text": "He has already stopped swimming completely."
    },
    {
      "id": "option-3",
      "text": "His brother uses his ticket."
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Malik直接把周末有时工作与较少参加周六游泳联系起来。他还打算尝试晚间时段，并没有说彻底停止游泳；弟弟搬家与游泳票也没有关联。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Which reply follows a topic Malik has chosen to share?",
  "choices": [
    {
      "id": "option-1",
      "text": "You must explain all your family problems."
    },
    {
      "id": "option-2",
      "text": "Why didn't you tell me every detail earlier?"
    },
    {
      "id": "option-3",
      "text": "How is the new museum job going now?"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "新博物馆工作是Malik主动分享的近况，询问目前进展能自然接续。另两项要求大量私人解释或带有责备，不符合这封友好更新的内容与语气。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给Malik写一段友好回复，回应他新工作的变化，再问一个有关工作或晚间游泳计划的问题，并简短回答他对吉他学习的关心。吉他近况可自行设定。",
  "successCriteria": [
    "回应具体近况，不只写I'm fine。",
    "只跟进已分享的话题。",
    "区分已经发生的事与未来计划。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "It's great to hear that you're feeling more comfortable at the museum. What do you enjoy most about the new job? I hope the evening swimming session works for you. I'm still learning the guitar and can now play two short songs.",
  "minimumWords": 30,
  "maximumWords": 85
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "想象与三个月未见的朋友联系，说明一个已经发生的变化和一个尚未实现的计划，再请对方说说近况。练习给回应留出空间，不连续追问私人细节。",
  "successCriteria": [
    "变化与计划分别表达。",
    "提问自然、具体而有边界。",
    "包含双向分享。"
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
  "prompt": "朋友告诉你：她刚搬到新城市，工作没变，想下个月参加合唱团。请回复并提出一个与新生活或合唱计划有关的问题，不要误写成她已经参加合唱团。",
  "successCriteria": [
    "正确保留搬家与工作的信息。",
    "合唱团仍是未来计划。",
    "问题来自对方已分享内容。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm glad you're settling into the new city while keeping your job. What do you like about the area so far? Joining a choir next month sounds exciting. Have you found a group you would like to try?",
  "minimumWords": 30,
  "maximumWords": 85
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "## 时间与回应范围\n1. Malik哪些事情已经发生，哪些仍是计划？\n2. 为什么较少参加周六游泳不能等于彻底不游泳？\n3. 哪一种跟进问题比较尊重对方？\n\n**自检线索：** 新工作已开始，晚间游泳尚待尝试；频率降低不代表完全停止；选择已主动分享的话题。请写一段自己的近况消息，再分别圈出过去事实、现在状态和未来计划，检查听者是否容易区分。"
}
```
