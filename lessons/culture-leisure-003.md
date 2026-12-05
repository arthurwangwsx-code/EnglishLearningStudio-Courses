# 描述喜欢的音乐 · Describing Music You Like

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "culture-leisure-003",
  "revision": 2,
  "categoryId": "culture-leisure",
  "title": "描述喜欢的音乐",
  "titleEnglish": "Describing Music You Like",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用简单特征描述音乐偏好",
    "区分场景选择与对作品的好坏判断"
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
  "markdown": "两位虚构朋友谈社区乐队的原创想象作品，不引用真实歌词或推荐商业音乐。"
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
      "name": "Leo"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "What kind of music do you like?",
      "chinese": "你喜欢什么音乐？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I like quiet songs with a guitar. I often listen when I draw.",
      "chinese": "喜欢有吉他的安静歌，画画时常听。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Our street band has a new slow song. Would you like to hear it at the event?",
      "chinese": "街坊乐队有新慢歌，活动时想听吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes. Do they also play fast music?",
      "chinese": "想，也演奏快音乐吗？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Sometimes. I like the fast songs for dancing, but I prefer quiet music when I read.",
      "chinese": "有时。我喜欢快歌跳舞，读书则偏安静。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "So we can enjoy different songs at different times. Quiet doesn't mean better for everyone.",
      "chinese": "不同时间可喜欢不同歌，安静不代表对人人更好。"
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
  "explanation": "quiet、slow、fast描述不同特征：quiet关乎音量或安静感，slow与fast关乎速度，不应完全当同义词。with a guitar说明配器，本课不要求辨真实音色。when I draw把偏好连使用场景，prefer…when…比较情境选择。I like是个人意见，不等于作品对所有人客观更好。",
  "examples": [
    {
      "english": "I like quiet songs with a guitar.",
      "chinese": "喜欢有吉他的安静歌。"
    },
    {
      "english": "I prefer fast music for dancing.",
      "chinese": "跳舞更喜欢快音乐。"
    },
    {
      "english": "My choice changes with the activity.",
      "chinese": "选择随活动而变。"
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
  "prompt": "Leo常在什么活动时听安静歌？",
  "choices": [
    {
      "id": "option-1",
      "text": "Drawing"
    },
    {
      "id": "option-2",
      "text": "A confirmed daily concert"
    },
    {
      "id": "option-3",
      "text": "Running every morning"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Leo说often listen when I draw，画画是给定场景。活动演出是将来的邀请，不是每日既成习惯，跑步也未出现。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Iris读书时偏好什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Only the fastest songs"
    },
    {
      "id": "option-2",
      "text": "Quiet music"
    },
    {
      "id": "option-3",
      "text": "Every song at maximum volume"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Iris将跳舞时快歌与读书时安静音乐分开，不同场景偏好不同。不能从她喜欢跳舞快歌推到所有活动都要最快或最大声。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Iris给朋友写音乐偏好，说明跳舞喜欢快歌、读书偏安静、社区乐队有新慢歌并邀请去听。不宣称所有人必须同样喜欢或引用真实歌词。",
  "successCriteria": [
    "两种场景选择",
    "新慢歌与邀请",
    "个人范围"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I like fast songs for dancing, but I prefer quiet music when I read. Our street band has a new slow song for the event. Would you like to hear it with me? We don't need to like every song in the same way.",
  "minimumWords": 30,
  "maximumWords": 60
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用速度、安静感与一个场景介绍想象音乐，再问同伴自己的选择。",
  "successCriteria": [
    "quiet与slow不混同",
    "观点属于本人",
    "无须演唱真实歌词"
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
  "prompt": "新情境：你喜欢颜色鲜艳的画放活动室，阅读角则偏柔和颜色；朋友可不同。写两场景偏好并邀请一起看虚构社区画展，不沿用音乐速度词。",
  "successCriteria": [
    "活动室鲜艳",
    "阅读角柔和",
    "邀请与不同意见"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I like bright paintings in the activity room, but I prefer soft colours in a reading corner. Would you like to visit the community art show with me? Your choices can be different; we can talk about what each of us likes.",
  "minimumWords": 30,
  "maximumWords": 60
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "遮住对话回答：quiet是否只等于slow？Iris跳舞和读书选一样音乐吗？核对特征不同、场景选择不同。用I prefer…when写一句，再问朋友What about you。明天换画展颜色说明个人意见，不把喜好变成人人都应同意的标准；本课音乐内容为虚构，不需引用或背诵任何真实歌词。"
}
```
