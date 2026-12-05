# 描述一天的安排 · A normal day and one change

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "daily-connections-006",
  "revision": 2,
  "categoryId": "daily-connections",
  "title": "描述一天的安排",
  "titleEnglish": "A normal day and one change",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "用频率词和具体时间描述日常安排。",
    "区分经常发生的习惯与今天临时改变的安排。"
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
  "markdown": "两位同事在上班前聊天。一人通常乘公交，今天却提前步行。听清为什么不同，再练习描述自己的一天；情境时间为虚构。"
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
      "name": "Rosa"
    },
    {
      "id": "b",
      "name": "Dan"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "You're here early today, Dan. Do you usually start at eight?",
      "chinese": "Dan，你今天来得很早。你通常八点开始工作吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes. I normally leave home at seven fifteen and take the bus. But today I'm walking because the weather is nice.",
      "chinese": "是的。我通常七点十五离家，乘公交。不过今天天气好，我步行过来。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Does walking take longer? I cycle most days, but I don't know your route.",
      "chinese": "步行会花更长时间吗？我多数日子骑车，不过不熟悉你的路线。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "It takes about forty minutes, so I left home at seven. I had breakfast before I left.",
      "chinese": "大约四十分钟，所以我七点就出门了。我出门前吃了早餐。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "I usually eat here at half past eight. Then I check messages before my first meeting.",
      "chinese": "我通常八点半在这里吃早餐，然后在第一个会议前查看消息。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "What do you do after work? Do you go straight home?",
      "chinese": "你下班后做什么？直接回家吗？"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "On Tuesdays I visit my sister. On other days I normally go home and cook.",
      "chinese": "星期二我去看姐姐。其他日子我通常回家做饭。"
    },
    {
      "id": "turn-08",
      "roleId": "b",
      "english": "That sounds good. Today I'll walk home too, but tomorrow I'll probably take my usual bus.",
      "chinese": "听起来不错。今天我回家也步行，不过明天很可能照常乘公交。"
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
  "explanation": "usually、normally和most days说明频率或通常情况；today说明当前这一天，不应自动推广成每天都如此。描述习惯可用一般现在时：I usually take the bus。对话中今天的变化用I'm walking以及具体的过去出发时间交代。before和after说明动作先后，at接具体钟点，on Tuesdays表示星期二通常发生的安排。",
  "examples": [
    {
      "english": "I usually leave at seven fifteen.",
      "chinese": "我通常七点十五出门。"
    },
    {
      "english": "Today I'm taking the train instead.",
      "chinese": "今天我改乘火车。"
    },
    {
      "english": "I check my messages before the meeting.",
      "chinese": "我在会议前查看消息。"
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
  "prompt": "Why did Dan leave home earlier today?",
  "choices": [
    {
      "id": "option-1",
      "text": "His work starts an hour earlier."
    },
    {
      "id": "option-2",
      "text": "He is walking, which takes about forty minutes."
    },
    {
      "id": "option-3",
      "text": "He wants breakfast at Rosa's sister's home."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Dan今天选择步行，路程约四十分钟，所以七点出门；他仍通常八点开始工作。Rosa探望姐姐是星期二的个人安排，不是Dan今天出门的原因。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Which statement keeps the difference between habit and today's change?",
  "choices": [
    {
      "id": "option-1",
      "text": "Dan walks to work every day."
    },
    {
      "id": "option-2",
      "text": "Rosa visits her sister every evening."
    },
    {
      "id": "option-3",
      "text": "Dan normally takes the bus, but today he is walking."
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "normally和today分别说明习惯与当天变化，第三项完整保留这种对比。Dan并非每天步行；Rosa说on Tuesdays，不能扩大成每天晚上都探亲。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Dan的口吻给朋友写一段说明：平时如何上班、几点出门，今天为什么改了方式、几点离家。至少使用一个频率表达和一个对比连接词。",
  "successCriteria": [
    "平时是七点十五离家乘公交。",
    "今天七点离家步行，原因与好天气有关。",
    "习惯与今天的安排清楚分开。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I normally leave home at seven fifteen and take the bus to work. Today the weather is nice, so I'm walking. I left at seven because the walk takes about forty minutes.",
  "minimumWords": 25,
  "maximumWords": 65
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用四到五句说明自己的一个工作日，包含出门、午间或下班后的安排。再补充今天的一项变化，让听者能够区分“通常”与“今天”。",
  "successCriteria": [
    "至少给出两个时间信息。",
    "用usually或normally描述习惯。",
    "变化有明确的today或对比表达。"
  ],
  "referenceTurnIds": [
    "turn-07",
    "turn-08"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：你平时周六九点去市场，之后在家做饭；这个周六市场关闭，你十点去朋友家一起做饭。写一段消息说明正常安排和这次改变。",
  "successCriteria": [
    "旧安排和新安排不混淆。",
    "说明市场关闭这个原因。",
    "使用before／after或清楚的时间顺序。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I usually go to the market at nine on Saturdays and cook at home afterwards. This Saturday the market is closed, so I'm going to my friend's home at ten. We will cook together there.",
  "minimumWords": 25,
  "maximumWords": 70
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "## 用时间线回想\n1. normally和today分别指向什么范围？\n2. Dan今天七点出门，是否说明他的上班时间改变了？\n3. on Tuesdays能不能改成every evening？\n\n**自检线索：** 通常情况与当天安排；没有说明上班时间改变；不能任意扩大频率。请先画自己的正常日程，再改变其中一个环节，用五句英语说明原因和先后顺序。复述时检查频率词与具体钟点是否互相矛盾。"
}
```
