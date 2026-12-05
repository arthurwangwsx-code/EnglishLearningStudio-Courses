# 询问个人信息 · Asking a little, not everything

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "daily-connections-003",
  "revision": 2,
  "categoryId": "daily-connections",
  "title": "询问个人信息",
  "titleEnglish": "Asking a little, not everything",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用简单问题询问工作和兴趣，并接续一个相关问题。",
    "在对方不愿分享信息时，接受回应并更换话题。"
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
  "markdown": "你在公共花园的志愿活动中认识新朋友。了解对方不需要一次问完所有私人信息；练习根据回答继续问一个合适的问题。"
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
      "name": "Nina"
    },
    {
      "id": "b",
      "name": "Sam"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Hi, I'm Nina. Do you work near this garden?",
      "chinese": "你好，我是Nina。你在这个花园附近工作吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes, I do. I work in a small shop across the road.",
      "chinese": "是的。我在马路对面的一家小店工作。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Oh, what do you do there?",
      "chinese": "哦，你在那里做什么工作？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I sell books. I like talking to readers.",
      "chinese": "我卖书。我喜欢和读者聊天。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "That sounds nice. Do you read a lot after work?",
      "chinese": "听起来不错。你下班后经常看书吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Sometimes. I also like walking. What about you?",
      "chinese": "有时会。我也喜欢散步。你呢？"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "I like walking too. Do you live on this street?",
      "chinese": "我也喜欢散步。你住在这条街上吗？"
    },
    {
      "id": "turn-08",
      "roleId": "b",
      "english": "I'd rather not share that, but I come to this garden often.",
      "chinese": "我不太想分享这个，不过我常来这个花园。"
    },
    {
      "id": "turn-09",
      "roleId": "a",
      "english": "No problem. What's your favourite place in the garden?",
      "chinese": "没问题。你最喜欢花园里的哪个地方？"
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
  "explanation": "Do you…?可以询问一般情况或习惯，简短肯定回答常用Yes, I do。What do you do?通常问工作内容，而不是问对方此刻正在做什么。What about you?把相同话题交还给对方。对方不愿分享某项信息时，用No problem接受，再换成活动或兴趣等话题；这比重复追问地址更自然。",
  "examples": [
    {
      "english": "Do you work here? Yes, I do.",
      "chinese": "你在这里工作吗？是的。"
    },
    {
      "english": "What do you do? I teach music.",
      "chinese": "你做什么工作？我教音乐。"
    },
    {
      "english": "I like swimming. What about you?",
      "chinese": "我喜欢游泳。你呢？"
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
  "prompt": "What does Sam do at the shop?",
  "choices": [
    {
      "id": "option-1",
      "text": "He sells books."
    },
    {
      "id": "option-2",
      "text": "He plants flowers."
    },
    {
      "id": "option-3",
      "text": "He teaches readers."
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Sam明确说I sell books，工作是卖书。在花园参加活动不等于他的工作是种花；他喜欢与读者交谈，也不表示他教读者课程。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Sam does not want to share where he lives. Which reply fits?",
  "choices": [
    {
      "id": "option-1",
      "text": "Please tell me your street number."
    },
    {
      "id": "option-2",
      "text": "No problem. What's your favourite place here?"
    },
    {
      "id": "option-3",
      "text": "But do you live on this street?"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "合适回应是接受边界，再转向共同活动。继续追问门牌或重复原问题都会忽略对方已经表达的不愿分享，不能因为语法正确就认为交际上合适。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "你是Nina。写一段简短回应，先接住Sam喜欢读书的信息，再问一个相关兴趣问题；不要询问住址，也不要在一句里连续追问三件事。",
  "successCriteria": [
    "回应已经听到的兴趣信息。",
    "只提出一个相关问题。",
    "不追问对方不愿分享的信息。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "You sell books and like talking to readers. That sounds interesting. Do you read stories at home?",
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
  "prompt": "先问对方一个关于工作或兴趣的问题，听完后复述一个关键信息，再提一个跟进问题。最后练习回应对方说“不想分享这个”的情况。",
  "successCriteria": [
    "问题与回答相关。",
    "给对方回应空间。",
    "听到拒绝后自然换题。"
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
  "prompt": "你在绘画课遇到Alex。他说自己在学校工作，喜欢画动物，但不想谈年龄。用英语回应并问一个有关绘画的问题，避免追问年龄。",
  "successCriteria": [
    "接住画动物这个新信息。",
    "问句与绘画活动有关。",
    "不把拒绝当成需要说服的事情。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "No problem, Alex. You like drawing animals. That sounds fun. Do you draw birds in this class?",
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
  "markdown": "## 回想问题的功能\n1. Do you…?适合询问哪类信息？\n2. What about you?如何帮助双向交流？\n3. 对方不愿分享信息后，你可以怎样接话？\n\n**自检线索：** 一般情况或习惯；把同一话题还给对方；先接受再换到共同活动。用三轮小对话检验自己：一个问题、一个相关跟进、一次尊重边界的换题。不要把问得越多当成交流越好。"
}
```
