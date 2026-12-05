# 询问同事职责 · Finding the Right Colleague

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "workplace-collaboration-002",
  "revision": 2,
  "categoryId": "workplace-collaboration",
  "title": "询问同事职责",
  "titleEnglish": "Finding the Right Colleague",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "询问谁负责某项工作",
    "区分协助者与决定负责人"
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
  "markdown": "虚构团队中Lin需要找到更新活动页面的同事，学习问清联系人而非按座位猜。"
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
      "name": "Lin"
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
      "english": "Who updates the event page? I have the new date and a short description.",
      "chinese": "谁更新活动页？我有新日期和简介。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Rosa updates the text. Dan checks the pictures before the page goes live.",
      "chinese": "Rosa更新文字，Dan上线前检查图片。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Should I send everything to you?",
      "chinese": "全发你吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I can help you find the right contact, but I don't approve the page. Please send the date and description to Rosa.",
      "chinese": "可帮找联系人，但我不批准页面。日期简介请给Rosa。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "And if I have a question about a picture?",
      "chinese": "图片问题呢？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Ask Dan. You can tell both of them which event you mean so they don't have to guess.",
      "chinese": "问Dan，向两人说清哪个活动，免得猜。"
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
  "explanation": "Who updates…?用who作主语时后接updates单数形式，询问负责人。Rosa updates、Dan checks体现第三人称单数。help you find contacts不等于approve决定权，text与pictures分别有对应人。Should I send…?核对递交对象，which event说明事项身份，避免只因同事愿帮忙就把全部职责转给他。",
  "examples": [
    {
      "english": "Who updates the text?",
      "chinese": "谁更新文字？"
    },
    {
      "english": "Dan checks the pictures.",
      "chinese": "Dan检查图片。"
    },
    {
      "english": "I can help, but I don't approve the page.",
      "chinese": "我可协助，但不批准页面。"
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
  "prompt": "日期和简介应发给谁？",
  "choices": [
    {
      "id": "option-1",
      "text": "Rosa"
    },
    {
      "id": "option-2",
      "text": "Dan only"
    },
    {
      "id": "option-3",
      "text": "Owen as automatic approver"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Rosa更新文字，是日期简介的对应联系人。Dan检查图片，Owen只是帮找人而不批准页面，不能把协助与负责混同。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "问图片问题时还应说明什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Which event the picture belongs to"
    },
    {
      "id": "option-2",
      "text": "An invented password"
    },
    {
      "id": "option-3",
      "text": "That all colleagues have identical roles"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Owen建议说明哪个活动，帮助联系人定位。密码不是这里需要的信息，角色也已分开；清楚事项身份比把无关资料全发送更有效。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Lin给Rosa写简短消息，说明有某个虚构活动的新日期简介，请她更新文字；图片问题会找Dan。不要把协助者Owen写成批准负责人。",
  "successCriteria": [
    "文字找Rosa",
    "具体活动身份",
    "图片找Dan"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Rosa, I have a new date and description for the community open-day page. I understand you update the text. Could I send the details to you? If I have a picture question, I'll ask Dan, who checks the images.",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "模拟找负责人，问谁处理文字、谁处理图片，再复述同事协助范围。",
  "successCriteria": [
    "who主语搭配",
    "角色不混用",
    "具体事项说清"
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
  "prompt": "新情境：社区展览中Jo安排房间、Tia准备标牌、你只指路不批准。写给新志愿者的联系人说明，提醒说哪个展览，不套用网站文字职责。",
  "successCriteria": [
    "Jo房间Tia标牌",
    "本人协助非批准",
    "展览身份明确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the spring exhibition, Jo arranges the rooms and Tia prepares the signs. I can help you find them, but I don't approve their plans. Please tell them which exhibition your question is about so they can understand the request.",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上对话回答：谁更新文字，谁查图片？Owen愿帮忙是否就是批准者？核对Rosa、Dan，不是。用Who…?问两个职责，再以第三人称回答。明天换社区展览联系人，清楚事项与角色；不要把一个人热心协助解释成接下全部责任，也不向错误联系人发送所有无关资料。"
}
```
