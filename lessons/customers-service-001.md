# 问候并确认称呼 · Greet a Customer and Check Their Preferred Name

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-001",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "问候并确认称呼",
  "titleEnglish": "Greet a Customer and Check Their Preferred Name",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "礼貌问候并核实希望使用的称呼",
    "听取纠正后用准确名字继续服务"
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
  "markdown": "虚构成人课程服务台初次接待，称呼按对方偏好核实，不以外观猜身份。"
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
      "id": "s",
      "name": "Staff — Erin"
    },
    {
      "id": "c",
      "name": "Customer — Taylor"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "s",
      "english": "Good morning. Welcome to the learning centre. My name is Erin. How can I help?",
      "chinese": "早上好，欢迎学习中心，我是Erin，有何需要？"
    },
    {
      "id": "turn-02",
      "roleId": "c",
      "english": "Hello. I have an appointment about an evening course. My name is Taylor Reed.",
      "chinese": "你好，我来询晚课，有预约，我是Taylor Reed。"
    },
    {
      "id": "turn-03",
      "roleId": "s",
      "english": "Thank you. May I call you Taylor?",
      "chinese": "谢谢，可以称Taylor吗？"
    },
    {
      "id": "turn-04",
      "roleId": "c",
      "english": "Yes, Taylor is fine. The family name is Reed, with two e's.",
      "chinese": "可以，姓Reed有两个e。"
    },
    {
      "id": "turn-05",
      "roleId": "s",
      "english": "Thank you, Taylor. I have your appointment here. Please take a seat.",
      "chinese": "谢谢Taylor，我这里有预约，请坐。"
    },
    {
      "id": "turn-06",
      "roleId": "c",
      "english": "Thanks, Erin. It's nice to meet you.",
      "chinese": "谢谢Erin，很高兴认识你。"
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
  "explanation": "Welcome to…迎接，My name is…介绍员工自己，May I call you…?核偏好而非替对方决定。family name是姓，with two e's说明拼写，确认后实际用准确名字。对方主动给称呼可按其意愿，不必机械重复问很多次，也不从名字或外观猜性别头衔。",
  "examples": [
    {
      "english": "Welcome to the learning centre.",
      "chinese": "欢迎来到学习中心。"
    },
    {
      "english": "May I call you Taylor?",
      "chinese": "可以称呼你Taylor吗？"
    },
    {
      "english": "Reed, with two e's. Thank you for clarifying.",
      "chinese": "Reed，两个e，谢谢说明。"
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
  "prompt": "顾客希望怎样称呼？",
  "choices": [
    {
      "id": "option-1",
      "text": "Erin"
    },
    {
      "id": "option-2",
      "text": "Taylor"
    },
    {
      "id": "option-3",
      "text": "The evening room"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "员工问能否叫Taylor，对方明确说可以。Erin是员工自己的名字，不是顾客；读角色和回应比只抓一个出现的名字更能准确判断称呼。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Reed with two e's说明什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The family name's spelling"
    },
    {
      "id": "option-2",
      "text": "Two appointments for everyone"
    },
    {
      "id": "option-3",
      "text": "The course starts at two"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "对方在说姓的拼写含两个e，不是预约数量或开课时间。服务接待要将纠正用回姓名记录，不能把数字线索脱离所修饰的对象。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Erin的接待话语，问候、自我介绍，询问可否称Taylor，对方同意后感谢并请坐。不要叫错成员角色或加未经确认的头衔。",
  "successCriteria": [
    "问候介绍自然",
    "核称呼并采用",
    "角色名字准确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Good morning, welcome to the learning centre. I'm Erin. May I call you Taylor? Thank you, Taylor. I have your appointment here. Please take a seat, and we can discuss the evening course.",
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
  "prompt": "两人接待演练，顾客主动纠正名字拼写，员工复述一次并自然继续服务。",
  "successCriteria": [
    "听取纠正",
    "不猜头衔",
    "不机械反复确认"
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
  "prompt": "新情境：你Noah在艺术活动服务台迎接Alex Lin，对方可叫Alex，姓Lin只有一个n。写问候核称呼与请坐话语，不沿用Reed拼写。",
  "successCriteria": [
    "Noah与Alex角色准",
    "Lin拼写核实",
    "自然继续服务"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello, welcome to the art-event desk. I'm Noah. May I call you Alex? Thank you. Your family name is Lin, with one n. Please take a seat, and tell me about your booking.",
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
  "markdown": "闭书回答：Erin与Taylor分别是谁？核完称呼之后还要每句重复问吗？核对员工与顾客，不需要。明天换Alex Lin练接待，伙伴纠正拼写后应能听到你正确使用。礼貌在于留意偏好并继续提供帮助，不靠猜头衔或把简单问候变成反复确认的障碍。"
}
```
