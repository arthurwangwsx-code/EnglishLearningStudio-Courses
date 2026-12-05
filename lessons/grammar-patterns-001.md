# 主语与be动词 · Introduce People with Be

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "grammar-patterns-001",
  "revision": 3,
  "categoryId": "grammar-patterns",
  "title": "主语与be动词",
  "titleEnglish": "Introduce People with Be",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "根据主语选择am is are",
    "用be介绍身份地点和状态"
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
  "markdown": "成人社区夜校第一次见面。先听同伴的自我介绍，注意单人和多人主语与be搭配，再介绍自己。"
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
      "name": "Nora"
    },
    {
      "id": "b",
      "name": "Luis"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Hello, I'm Nora. I am a new student in the evening class.",
      "chinese": "你好，我是诺拉，是夜校的新学生。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Hi, I'm Luis. I am a designer, and this is my friend Eva.",
      "chinese": "你好，我是路易斯，做设计，这是朋友伊娃。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Is Eva a student here too? She is near the window.",
      "chinese": "伊娃也是这里的学生吗？她在窗边。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes, she is. We are in the same class, but we are not colleagues.",
      "chinese": "是的。我们同班，但不是同事。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Our teacher is at the door. The room is ready now.",
      "chinese": "老师在门边，教室准备好了。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Great. You and I are early. Let's choose two seats.",
      "chinese": "好，我们来得早，选两个座位吧。"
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
  "explanation": "be在这里连接主语与身份、地点或状态：I am，单数he/she/it及一个人名用is，you/we/they及并列主语用are。I’m/you’re是常见缩写。否定在be后加not，问句将be移到主语前；不要用普通动词问句的do再叠be。a designer表示一位设计师，身份名词前的冠词也要保留。",
  "examples": [
    {
      "english": "I am a new student.",
      "chinese": "我是一名新学生。"
    },
    {
      "english": "Eva is near the window.",
      "chinese": "伊娃在窗边。"
    },
    {
      "english": "Nora and Luis are early.",
      "chinese": "诺拉和路易斯来得早。"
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
  "prompt": "填空：Nora and Luis ___ in the evening class.",
  "choices": [
    {
      "id": "option-1",
      "text": "am"
    },
    {
      "id": "option-2",
      "text": "is"
    },
    {
      "id": "option-3",
      "text": "are"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Nora and Luis是两个人组成的并列主语，使用are。am只与I搭配，is用于本课的第三人称单数，不能只看离空最近的Luis判断。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪句正确询问伊娃是否也是学生？",
  "choices": [
    {
      "id": "option-1",
      "text": "Does Eva is a student too?"
    },
    {
      "id": "option-2",
      "text": "Is Eva a student too?"
    },
    {
      "id": "option-3",
      "text": "Are Eva a student too?"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "be作谓语时直接把is放主语Eva前构成一般疑问句，不再加does。Eva单人搭配is，are不适用；too表达也，置句末自然。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以夜校新同学身份写一段介绍，含自己的姓名职业、一位朋友和两人的班级。至少正确使用一次am、is、are；可使用虚构资料，不需要提供真实个人信息。",
  "successCriteria": [
    "三种be搭配正确",
    "身份地点有具体信息",
    "句子完整易懂"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I am Nora, a new student in the evening class. My friend is Eva. She is a designer. We are in the same room tonight, and our teacher is near the door. We are ready to begin.",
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
  "prompt": "录一段自我介绍，再介绍虚构同伴与两人的共同情况。回听I am、she/he is、we are是否都与主语相配。",
  "successCriteria": [
    "主语be匹配",
    "身份可理解",
    "用完整介绍"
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
  "prompt": "新情境：你在周末读书会接待两个新人，向他们介绍主持人和场地。写一段欢迎词，使用you are、the host is、we are，不再照搬夜校同学职业。",
  "successCriteria": [
    "读书会新语境",
    "三类主语准确",
    "欢迎信息有用"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Welcome to our book club. You are in Room Two. The host is Maya, and she is beside the bookshelf. We are a small group today. I am your contact for questions, and the first activity is ready.",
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
  "markdown": "合上例句想一想：I后面用哪个be？两个人名并列时用is还是are？核对am与are，再自己说一单数一复数介绍。明天换成读书会角色重做，不只记住原人名。问句把be提前，否定在后加not；若说Does she is…，要删多余助动词并改成Is she…? 最后核职业名词前a是否保留。"
}
```
