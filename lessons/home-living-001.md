# 介绍家人 · People in My Family

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-001",
  "revision": 2,
  "categoryId": "home-living",
  "title": "介绍家人",
  "titleEnglish": "People in My Family",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "介绍家庭成员和关系",
    "区分一个人与多个人的指代"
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
  "markdown": "Lena给同事Max看一张自愿分享的家庭照片。只介绍关系和兴趣，不要求透露住址或其他私人信息。"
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
      "name": "Lena"
    },
    {
      "id": "b",
      "name": "Max"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "This is my family. This is my brother, Paul.",
      "chinese": "这是我的家人。这是我哥哥Paul。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Is this your sister?",
      "chinese": "这是你姐姐吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "No, she's my cousin, Anna. We are good friends.",
      "chinese": "不是，她是我表姐Anna。我们是好朋友。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "And who are these two people?",
      "chinese": "这两个人是谁？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "They're my parents. My mother likes music, and my father likes cooking.",
      "chinese": "他们是我父母。我妈妈喜欢音乐，我爸爸喜欢做饭。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Do you all live together?",
      "chinese": "你们都住在一起吗？"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "No. I live with Paul. My parents and Anna live in another town.",
      "chinese": "不。我和Paul一起住。我父母和Anna住在另一个镇。"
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
  "explanation": "用This is介绍一位近处的人，用These are介绍多位；回答时一位女性用she，多个人用they。my表示与说话人的关系，your表示与听者的关系。cousin不区分性别，也不等于sister。live with后接共同居住的人；是家人不代表一定住在同一屋檐下，不要从关系推断地址。",
  "examples": [
    {
      "english": "This is my cousin.",
      "chinese": "这是我表亲。"
    },
    {
      "english": "These are my parents.",
      "chinese": "这些是我的父母。"
    },
    {
      "english": "They live in another town.",
      "chinese": "他们住在另一个镇。"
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
  "prompt": "Anna与Lena是什么关系？",
  "choices": [
    {
      "id": "option-1",
      "text": "Her sister"
    },
    {
      "id": "option-2",
      "text": "Her cousin"
    },
    {
      "id": "option-3",
      "text": "Her mother"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Lena明确纠正了Max的猜测，说Anna是cousin。两人关系亲近不改变亲属称谓；不能因为一起出现在家庭照片里就认定是姐妹。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "谁与Lena住在一起？",
  "choices": [
    {
      "id": "option-1",
      "text": "Paul"
    },
    {
      "id": "option-2",
      "text": "Her parents"
    },
    {
      "id": "option-3",
      "text": "Everyone in the photo"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "最后一句直接说I live with Paul。父母和Anna住在另一个镇，所以照片里的人并非全住在一起，家庭关系与同住关系要分开判断。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "你是Lena，向新同事介绍照片中的Paul和Anna，再说明你和谁一起住。写三到四句，不补充照片没有提供的年龄、职业或具体地址。",
  "successCriteria": [
    "Paul是brother",
    "Anna是cousin",
    "说明与Paul同住"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "This is my brother, Paul. This is my cousin, Anna. We are good friends. I live with Paul. Anna lives in another town.",
  "minimumWords": 20,
  "maximumWords": 45
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "指着两张想象中的照片，介绍一位家人和两位家人。也可以使用虚构家庭。",
  "successCriteria": [
    "一人用This is",
    "多人用These are",
    "说清关系而非私人地址"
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
  "prompt": "新情境：你向朋友介绍室友Kim及Kim的两个兄弟。他们今天来做客，并不住在你家。写简短介绍，区分室友、亲属和访客身份。",
  "successCriteria": [
    "Kim是roommate",
    "介绍two brothers",
    "说清兄弟不住这里"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "This is my roommate, Kim. These are Kim's two brothers. They are here today, but they don't live here. Kim and I live together.",
  "minimumWords": 20,
  "maximumWords": 45
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上照片再回答：Anna是Lena的姐姐吗？谁和Lena住在一起？先口头给出答案，再核对Anna是cousin、同住者是Paul。用This is和These are各造一句，解释为何单复数不同。明天不看材料，向想象中的新朋友介绍两位家人，并另说一句居住关系；只分享你愿意提供的信息，也可全用虚构人物。"
}
```
