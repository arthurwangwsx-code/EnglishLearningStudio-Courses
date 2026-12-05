# 打招呼与告别 · Hello, and see you later

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "daily-connections-001",
  "revision": 2,
  "categoryId": "daily-connections",
  "title": "打招呼与告别",
  "titleEnglish": "Hello, and see you later",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "按上午见面的情境打招呼，并介绍自己。",
    "用合适的简短句结束第一次见面，而不把告别当问候。"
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
  "markdown": "你第一次参加社区读书小组，在门口遇到组织者。先听清两个人的名字和下一步安排，再练习开场与告别。人物和活动均为原创练习情境。"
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
      "name": "Maya"
    },
    {
      "id": "b",
      "name": "Owen"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Good morning. Is this the book group?",
      "chinese": "早上好。这是读书小组吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes, it is. Welcome! I'm Owen. What's your name?",
      "chinese": "是的，欢迎！我叫欧文。你叫什么名字？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "I'm Maya. It's my first day here.",
      "chinese": "我叫玛雅。今天是我第一次来。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Nice to meet you, Maya. Your seat is by the window.",
      "chinese": "很高兴认识你，玛雅。你的座位在窗边。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Nice to meet you too. Is it OK to sit there now?",
      "chinese": "我也很高兴认识你。我现在可以坐过去吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Of course. I need to get the books. See you in a minute.",
      "chinese": "当然可以。我得去拿书。一会儿见。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Great, thank you. See you in a minute.",
      "chinese": "好的，谢谢。一会儿见。"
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
  "explanation": "Good morning用于上午见面；Hello可用于更多时段。第一次认识某人可说Nice to meet you，对方回应时加too。See you in a minute表示很快再次见面，适合暂时离开；它不是初次见面时的问候。I'm是I am的缩写。选择表达时，先判断现在是在开始交谈还是结束交谈。",
  "examples": [
    {
      "english": "Hello. I'm Amir.",
      "chinese": "你好。我叫阿米尔。"
    },
    {
      "english": "Nice to meet you too.",
      "chinese": "我也很高兴认识你。"
    },
    {
      "english": "I need to go now. See you later.",
      "chinese": "我现在得走了。回头见。"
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
  "prompt": "Where is Maya's seat?",
  "choices": [
    {
      "id": "option-1",
      "text": "By the door."
    },
    {
      "id": "option-2",
      "text": "By the window."
    },
    {
      "id": "option-3",
      "text": "Next to the books."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Owen明确说Your seat is by the window，因此选窗边。门口只是两人见面的地点，拿书是Owen接下来要做的事，都不是座位位置。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Which sentence fits the end of this short conversation?",
  "choices": [
    {
      "id": "option-1",
      "text": "See you in a minute."
    },
    {
      "id": "option-2",
      "text": "Good morning."
    },
    {
      "id": "option-3",
      "text": "What's your name?"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "两个人还会马上见面，因此用See you in a minute结束这段交谈。Good morning用于开场，What's your name用于询问名字，都不承担这里的告别功能。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "你是首次参加读书小组的Maya。用英语写两到三句：回应Owen的自我介绍，表达很高兴认识他，再用适合马上见面的方式暂时告别。",
  "successCriteria": [
    "回应认识对方，可用too。",
    "名字与角色不混淆。",
    "告别表达适合很快再见。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Nice to meet you too, Owen. Thank you for your help. See you in a minute.",
  "minimumWords": 8,
  "maximumWords": 35
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "扮演Maya，从门口打招呼开始说一遍。然后更换自己的真实名字重新表达，练习把首次认识和暂时告别两种功能清楚地区分开。",
  "successCriteria": [
    "开头有问候和名字。",
    "回应对方的欢迎。",
    "结尾有自然告别，不只重复Hello。"
  ],
  "referenceTurnIds": [
    "turn-06",
    "turn-07"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "换一个情境：你在下午第一次参加烹饪小组，组织者叫Leah。请问候、自我介绍，然后说明自己先去洗手，一会儿再见；不要照抄上午的问候。",
  "successCriteria": [
    "使用适合下午或通用的问候。",
    "说明先去洗手这个新动作。",
    "告别表明很快回来。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello, Leah. I'm Ben. Nice to meet you. I need to wash my hands. See you in a minute.",
  "minimumWords": 10,
  "maximumWords": 40
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "## 合上前页再回想\n1. 上午见面可用什么问候？\n2. 第一次认识对方，如何回应Nice to meet you？\n3. 只是离开一分钟，应怎样告别？\n\n**自检线索：** Good morning；Nice to meet you too；See you in a minute。不要把所有句子都当成Hello的同义句。最后换一个自己的活动场景，说出开场、名字和告别；可以换词，交际功能要保持清楚。"
}
```
