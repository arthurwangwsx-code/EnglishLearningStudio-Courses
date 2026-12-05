# 询问方向 · Finding the Library

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-001",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "询问方向",
  "titleEnglish": "Finding the Library",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "询问并复述简短步行方向",
    "用地标确认目的地"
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
  "markdown": "在虚构小镇，Ava从广场找图书馆。路线只用于英语练习，不是现实导航或过街指导。"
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
      "name": "Ava"
    },
    {
      "id": "b",
      "name": "Local"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Excuse me, how do I get to the library from this square?",
      "chinese": "请问从广场怎么去图书馆？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Go straight along Green Street. Turn left at the bookshop.",
      "chinese": "沿Green街直走，在书店左转。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Left at the bookshop. Is the library next to it?",
      "chinese": "书店左转。图书馆就在书店旁吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "No. Walk past the café. The library is opposite the small park.",
      "chinese": "不是。经过咖啡店，图书馆在小公园对面。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Is it a long walk?",
      "chinese": "走很远吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "About five minutes from here. Look for the green library sign.",
      "chinese": "从这里约五分钟。找绿色图书馆牌子。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Thank you. Straight, left at the bookshop, then past the café.",
      "chinese": "谢谢。直走，书店左转，再经过咖啡店。"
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
  "explanation": "方向指令常用动词原形开头：Go straight、Turn left、Walk past。at the bookshop说明转弯地标，opposite表示在对面，next to表示紧邻，两者不能替换。about five minutes是大约步行时长，不是保证。听完复述关键转弯与地标，可用Is it next to…?核实自己是否误解目的地位置。",
  "examples": [
    {
      "english": "Turn left at the bookshop.",
      "chinese": "在书店左转。"
    },
    {
      "english": "Walk past the café.",
      "chinese": "走过咖啡店。"
    },
    {
      "english": "The library is opposite the park.",
      "chinese": "图书馆在公园对面。"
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
  "prompt": "应该在哪里左转？",
  "choices": [
    {
      "id": "option-1",
      "text": "At the bookshop"
    },
    {
      "id": "option-2",
      "text": "At the library desk"
    },
    {
      "id": "option-3",
      "text": "Inside the park"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "当地人明确说at the bookshop左转，之后还要经过咖啡店。图书馆和公园描述目的地位置，不是最初转弯处，不能混用地标功能。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "图书馆与小公园是什么关系？",
  "choices": [
    {
      "id": "option-1",
      "text": "Inside the park"
    },
    {
      "id": "option-2",
      "text": "Opposite the park"
    },
    {
      "id": "option-3",
      "text": "Next to the bookshop"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "对话纠正了Ava关于紧邻书店的猜测，说明图书馆在小公园对面。回答应使用opposite，不把经过的地标当作目的地相邻位置。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给同行朋友写路线说明，包含沿Green街直走、书店左转、经过咖啡店、图书馆在公园对面及大约五分钟。不要把图书馆写成书店隔壁。",
  "successCriteria": [
    "转弯点正确",
    "经过咖啡店",
    "公园对面及约五分钟"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Go straight along Green Street and turn left at the bookshop. Walk past the café. The library is opposite the small park. It's about five minutes from the square.",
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
  "prompt": "用虚构路线说明一个转弯和两个地标，让朋友复述后确认。",
  "successCriteria": [
    "动词开头清楚",
    "past与opposite区别",
    "复述纠错"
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
  "prompt": "新情境：从社区门口去画室，沿Oak路直走，在花店右转，经过面包店，画室在银行旁，约三分钟。写给朋友的指引，不沿用图书馆路线。",
  "successCriteria": [
    "花店右转",
    "经过面包店",
    "银行旁约三分钟"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Go straight along Oak Road and turn right at the flower shop. Walk past the bakery. The art studio is next to the bank. It's about three minutes from the community entrance.",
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
  "markdown": "不看对话回答：在哪里左转？图书馆是公园里面还是对面？核对书店、对面。分别用past、next to、opposite各造一个位置句。明天画虚构街区，让同伴按照你的转弯和地标找地方，再听他复述；如果地标关系说错，明确纠正，不把估计五分钟当作任何真实路线的准确承诺。"
}
```
