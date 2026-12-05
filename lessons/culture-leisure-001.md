# 介绍个人爱好 · What Do You Enjoy Doing?

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "culture-leisure-001",
  "revision": 2,
  "categoryId": "culture-leisure",
  "title": "介绍个人爱好",
  "titleEnglish": "What Do You Enjoy Doing?",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "介绍爱好及简单原因",
    "用后续问题延续兴趣交流"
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
  "markdown": "两位虚构社区成员认识彼此，交流各自爱好，不要求两人喜欢完全相同的活动。"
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
      "name": "Asha"
    },
    {
      "id": "b",
      "name": "Ben"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "What do you like doing in your free time?",
      "chinese": "空闲喜欢做什么？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I like drawing buildings. I take a small notebook with me when I walk.",
      "chinese": "喜欢画建筑，走路时带小本子。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Do you draw every day?",
      "chinese": "每天画吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "No, usually at weekends. What about you?",
      "chinese": "不是，通常周末。你呢？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "I enjoy reading short stories because I can finish one on the bus.",
      "chinese": "喜欢短篇，因为坐公交能读完一篇。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "That sounds good. Do you have a favourite kind of story?",
      "chinese": "不错，特别喜欢哪类故事？"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Funny stories. Maybe you can show me a drawing, and I can tell you about a story.",
      "chinese": "有趣的故事，也许你给我看画，我给你讲故事。"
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
  "explanation": "like或enjoy后可接动名词drawing、reading，说明喜欢做的事。in your free time询问空闲兴趣，What about you?把话题还给对方。because补简单原因，usually at weekends说明频率，不等于every day。交流不同爱好时可用后续问题表达兴趣，而不必假装双方有同一爱好。",
  "examples": [
    {
      "english": "I enjoy reading short stories.",
      "chinese": "我喜欢读短篇。"
    },
    {
      "english": "I like drawing buildings at weekends.",
      "chinese": "我喜欢周末画建筑。"
    },
    {
      "english": "What kind of story do you like?",
      "chinese": "你喜欢哪类故事？"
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
  "prompt": "Ben通常何时画画？",
  "choices": [
    {
      "id": "option-1",
      "text": "Every hour at work"
    },
    {
      "id": "option-2",
      "text": "At weekends"
    },
    {
      "id": "option-3",
      "text": "Only on the bus"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Ben否定每天，说明通常周末。公交是Asha读短篇的场景，不属于Ben画画的时间；不同说话人的信息不能交换。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Asha为何喜欢短篇？",
  "choices": [
    {
      "id": "option-1",
      "text": "She can finish one on the bus"
    },
    {
      "id": "option-2",
      "text": "She dislikes every building"
    },
    {
      "id": "option-3",
      "text": "Ben requires her to draw"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Asha给的原因是在公交上可读完一篇，具体连接作品长度与使用场景。材料没说不喜欢建筑，也没有让她必须改成画画。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Asha给新朋友介绍兴趣，说明短篇、公交能读完、偏好有趣故事，再问对方一个爱好问题；不把Ben的建筑画说成自己的习惯。",
  "successCriteria": [
    "短篇与原因",
    "有趣故事偏好",
    "后续问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I enjoy reading short stories because I can finish one on the bus. I like funny stories most. What do you enjoy doing in your free time? Do you have a favourite hobby?",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "介绍一个虚构爱好和原因，听同伴不同爱好后问一个相关问题。",
  "successCriteria": [
    "like或enjoy搭配",
    "原因具体",
    "不要求喜好一致"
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
  "prompt": "新情境：虚构人物喜欢阳台种花，因为喜欢看颜色变化，通常周日上午照顾；想问朋友是否喜欢手工。写介绍与问题，不沿用短篇公交。",
  "successCriteria": [
    "种花与颜色原因",
    "周日通常",
    "手工兴趣问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I enjoy growing flowers on my balcony because I like seeing the colours change. I usually look after them on Sunday mornings. What about you? Do you like making things by hand?",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上对话回答：Ben的爱好是什么？公交读短篇是谁的习惯？核对建筑画、Asha。用enjoy加活动，再用because说原因。明天换种花或手工介绍，问一个与对方回答有关的后续问题；兴趣不同不影响交流，不需把别人的爱好或频率搬成自己的事实。"
}
```
