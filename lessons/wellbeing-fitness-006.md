# 描述症状发生时间 · Describing When a Feeling Started

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "wellbeing-fitness-006",
  "revision": 2,
  "categoryId": "wellbeing-fitness",
  "title": "描述症状发生时间",
  "titleEnglish": "Describing When a Feeling Started",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "按时间顺序说明感受开始和变化",
    "区分持续与间歇且不推断原因"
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
  "markdown": "虚构人物准备与医护沟通的时间笔记，不作诊断、分诊或治疗。沟通原则参考[NHS预约问题指南](https://www.nhs.uk/nhs-services/gps/what-to-ask-your-doctor/)，真实需要应使用适当医疗服务。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A timeline, not a diagnosis\n\nFor a practice conversation with a health professional, Eva writes down what she remembers. On Tuesday at about three, her right wrist felt uncomfortable while she was typing. She does not know whether typing caused it. On Wednesday morning, she did not notice the feeling for several hours. It returned after lunch on Thursday, and she is writing the note on Thursday afternoon. She avoids saying 'It has been constant for two days', because that would leave out the gap. Her note distinguishes the first time she noticed it, when it returned and what she is unsure about. The language task is to report observations accurately, not decide what the feeling means.\n\n为模拟医护交流，Eva记录周二约三点打字时右腕不适，但不知是否打字所致；周三上午几小时没察觉，周四午后再出现，现周四下午写。不能说两天持续不间断，因为中有空档。笔记分首次注意、再出现和未知；任务是准确描述，不判断医学意义。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "started at说明开始点，returned after lunch说明再次出现，for several hours是持续时段。while I was typing给当时背景，不证明caused by typing。constant表示持续不间断，came and went表示时有时无，需按观察选择。first noticed可能不是绝对最早生理发生时刻，使用about或I remember可标记回忆的不确定性。",
  "examples": [
    {
      "english": "I first noticed it on Tuesday at about three.",
      "chinese": "周二约三点首次注意到。"
    },
    {
      "english": "It returned after lunch on Thursday.",
      "chinese": "周四午饭后再出现。"
    },
    {
      "english": "I don't know whether typing caused it.",
      "chinese": "不知道是否由打字导致。"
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
  "prompt": "为什么constant for two days不准确？",
  "choices": [
    {
      "id": "option-1",
      "text": "There was a period without the noticed feeling"
    },
    {
      "id": "option-2",
      "text": "Eva has a confirmed diagnosis"
    },
    {
      "id": "option-3",
      "text": "The note is about the left foot"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "周三有几小时没察觉该感觉，因此不能省略间歇改成两天不间断。材料没有诊断，部位右腕也清楚，语句需对应真实观察范围。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "while she was typing能证明什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Typing is definitely the medical cause"
    },
    {
      "id": "option-2",
      "text": "It gives the activity happening at that time"
    },
    {
      "id": "option-3",
      "text": "Every keyboard produces the same symptom"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "while引入当时活动背景，不自动建立因果。Eva明确不知道原因，不能把时间同时发生写成确诊因果，更不能推广所有键盘或使用者。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Eva写给医护的模拟时间说明，含周二约三点右腕、打字背景、周三空档、周四午后返回与原因未知。不要写连续两天或自行判断疾病。",
  "successCriteria": [
    "时间部位准确",
    "间歇不删",
    "背景不当病因"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I first noticed discomfort in my right wrist at about three on Tuesday while I was typing. I don't know whether typing caused it. I did not notice it for several hours on Wednesday morning, but it returned after lunch on Thursday. I'm writing this on Thursday afternoon, so I wouldn't describe it as constant throughout the two days.",
  "minimumWords": 45,
  "maximumWords": 100
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用虚构人物讲三点时间线，至少一次说明间歇和一个不知道的原因。",
  "successCriteria": [
    "先后清楚",
    "about标估计",
    "不作临床结论"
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
  "prompt": "新情境：虚构笔记写周一早看见左手发红，周二上午没注意到、晚上又见，现周三准备向医护描述，不知原因。写事实时间线，不能写一直如此或自己下诊断。",
  "successCriteria": [
    "左手与周一开始注意",
    "周二有间歇再见",
    "现周三原因未知"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I first noticed redness on my left hand on Monday morning. I did not notice it on Tuesday morning, but saw it again that evening. I'm preparing this note on Wednesday. I don't know the cause, and I can't say it was present continuously. I would like to describe the sequence clearly to the health professional.",
  "minimumWords": 45,
  "maximumWords": 100
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上笔记回答：while发生是否证明原因？周三空档能否省略后说持续两天？核对不能。把首次注意、间歇、再出现分开说，用about保留回忆范围。明天用另一虚构笔记练习，不必透露真实症状；本课只核对语言时间线，不能据此判断是否紧急或选择治疗，真实健康需要应向合适现实服务求助。"
}
```
