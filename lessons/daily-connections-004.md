# 表达喜欢与不喜欢 · Likes, dislikes and one shared activity

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "daily-connections-004",
  "revision": 2,
  "categoryId": "daily-connections",
  "title": "表达喜欢与不喜欢",
  "titleEnglish": "Likes, dislikes and one shared activity",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "从简短信息中区分喜欢、不喜欢与愿意尝试。",
    "用like加名词或动词-ing表达偏好，并提出兼顾双方的活动。"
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
  "markdown": "你和两位新朋友准备选一个周末活动。阅读各人的偏好，不要把不喜欢跑步理解成不喜欢所有户外活动。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## What can we do together?\n\nI am Eva. I like cooking and quiet cafés. I don't like running, but I like walking by the river. My friend Tom likes football and cooking. He doesn't like crowded cafés. Our new friend Imani likes drawing and walking. She wants to try cooking with us. On Saturday we have two hours together. We want one activity that is comfortable for all three of us.\n\n我是Eva。我喜欢做饭和安静的咖啡馆。我不喜欢跑步，但喜欢在河边散步。我的朋友Tom喜欢足球和做饭。他不喜欢拥挤的咖啡馆。新朋友Imani喜欢画画和散步。她想试试和我们一起做饭。星期六我们有两个小时共处时间，想选择一项三个人都感到舒服的活动。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "表达偏好可用like加名词，也可用like加动词-ing，例如like cooking。I don't like running只否定跑步，不自动否定散步。but连接两种有对比的信息。want to try表示想尝试，和已经长期喜欢不同；读材料时要保留这个区别。提出共同活动时，需要照顾每个人的信息，而不只选自己最喜欢的活动。",
  "examples": [
    {
      "english": "I like music, and I like singing.",
      "chinese": "我喜欢音乐，也喜欢唱歌。"
    },
    {
      "english": "I don't like running, but I like walking.",
      "chinese": "我不喜欢跑步，但喜欢散步。"
    },
    {
      "english": "Would you like to try cooking with us?",
      "chinese": "你想试试和我们一起做饭吗？"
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
  "prompt": "Which activity best matches the information about all three friends?",
  "choices": [
    {
      "id": "option-1",
      "text": "Running for two hours."
    },
    {
      "id": "option-2",
      "text": "A crowded café visit."
    },
    {
      "id": "option-3",
      "text": "Cooking together."
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Eva和Tom都喜欢做饭，Imani也想尝试，因此一起做饭兼顾了三人。Eva不喜欢跑步，Tom不喜欢拥挤咖啡馆，另外两个选项都忽略了明确偏好。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "What does Eva say about outdoor activities?",
  "choices": [
    {
      "id": "option-1",
      "text": "She dislikes all outdoor activities."
    },
    {
      "id": "option-2",
      "text": "She dislikes running but likes walking by the river."
    },
    {
      "id": "option-3",
      "text": "She likes running and football."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "材料把running和walking分开说明，不能把不喜欢一项活动扩大成不喜欢所有户外活动。足球是Tom的兴趣，不能错误地归到Eva身上。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给这三位朋友写一段活动建议，说明为什么一起做饭适合大家。保留Imani是“想尝试”的意思，不要把她写成已经很擅长做饭。",
  "successCriteria": [
    "提出一起做饭。",
    "说明Eva和Tom的偏好。",
    "准确表达Imani愿意尝试。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Let's cook together on Saturday. Eva and Tom like cooking, and Imani wants to try it with us.",
  "minimumWords": 12,
  "maximumWords": 40
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "说出你喜欢的一项活动、不喜欢的一项活动，以及愿意尝试的一项新活动；再向伙伴提出一个能兼顾双方偏好的共同活动建议。",
  "successCriteria": [
    "区分喜欢与愿意尝试。",
    "至少使用一次but或and连接信息。",
    "建议有对方的偏好依据。"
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
  "prompt": "换成新的两人组合：你喜欢安静的地方，朋友喜欢画画但不喜欢吵闹的室内活动。提议去安静的公园画画，并用一句英语解释理由。",
  "successCriteria": [
    "建议回应两人的偏好。",
    "包含画画与安静环境。",
    "不用旧材料的人物偏好代替新信息。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Let's draw in the quiet park. You like drawing, and I like quiet places. We can spend an hour there.",
  "minimumWords": 12,
  "maximumWords": 40
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "## 从信息到共同选择\n1. I don't like running是否等于不喜欢散步？\n2. want to try和like表达的状态相同吗？\n3. 为什么只读一个人的偏好不够？\n\n**自检线索：** 不等于；前者是愿意尝试，后者是喜好；共同决定要照顾所有参与者。请写三张新的偏好卡，每张包含喜欢与不喜欢，再提出一个各方都能接受的活动，并检查理由是否确实来自卡片。"
}
```
