# 表达物品位置 · Where Are the Keys?

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-003",
  "revision": 2,
  "categoryId": "home-living",
  "title": "表达物品位置",
  "titleEnglish": "Where Are the Keys?",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用位置词帮助别人找物品",
    "核对相似物品的颜色和归属"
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
  "markdown": "室友Omar正在找钥匙，Bea通过位置和颜色帮助确认。听完后分清“在哪里”和“是谁的”两个问题。"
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
      "name": "Omar"
    },
    {
      "id": "b",
      "name": "Bea"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Where are my keys? Are they on the kitchen table?",
      "chinese": "我的钥匙在哪儿？在厨房桌上吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "No. Look in the bowl next to the door.",
      "chinese": "不在。看看门旁的碗里。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "There are some keys here, but these are blue.",
      "chinese": "这里有些钥匙，但这些是蓝色的。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Those are mine. Your keys have a red ring.",
      "chinese": "那些是我的。你的钥匙有个红色钥匙圈。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Oh, they're under my bag, on the chair!",
      "chinese": "哦，它们在我包下面，在椅子上！"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Good. Please put them in the bowl when you get home.",
      "chinese": "太好了。回家时请把它们放在碗里。"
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
  "explanation": "where询问位置，in表示在内部，on表示在表面，under表示在下方，next to表示紧邻。寻找复数keys时问Where are，回答可用They're。my keys是我的钥匙；Those are mine里的mine可以单独代表my keys，不能再接keys。先确认颜色或特征，再判断物品归属，避免把室友的钥匙拿走。",
  "examples": [
    {
      "english": "The keys are in the bowl.",
      "chinese": "钥匙在碗里。"
    },
    {
      "english": "My bag is on the chair.",
      "chinese": "我的包在椅子上。"
    },
    {
      "english": "Your keys are under the bag.",
      "chinese": "你的钥匙在包下面。"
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
  "prompt": "Omar最后在哪里找到自己的钥匙？",
  "choices": [
    {
      "id": "option-1",
      "text": "In the bowl"
    },
    {
      "id": "option-2",
      "text": "Under his bag on the chair"
    },
    {
      "id": "option-3",
      "text": "On the kitchen table"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "最后找到的是椅子上的包下面那串钥匙。门边碗里的蓝色钥匙属于Bea，厨房桌上只是最初的猜测，不能当作最终位置。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪种特征帮助区分Omar的钥匙？",
  "choices": [
    {
      "id": "option-1",
      "text": "A red ring"
    },
    {
      "id": "option-2",
      "text": "A blue bag"
    },
    {
      "id": "option-3",
      "text": "A kitchen label"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Bea说Your keys have a red ring，用红色钥匙圈区分归属。材料没有说包是蓝色，也没有厨房标签；蓝色描述的是另一串钥匙。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Bea给Omar留一张寻物便条，说明他的钥匙实际位置、红色钥匙圈，以及回家后的收纳位置。写三四句，别把碗中的蓝色钥匙当成他的。",
  "successCriteria": [
    "在椅子上的包下面",
    "红色钥匙圈",
    "建议回家放门旁碗里"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Your keys are under your bag, on the chair. They have a red ring. The blue keys are mine. Please put your keys in the bowl by the door.",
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
  "prompt": "用三个不同位置词描述虚构桌面，让朋友根据描述找到一本书。",
  "successCriteria": [
    "位置词表达清楚",
    "提到参照物",
    "用一个问题确认找到正确物品"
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
  "prompt": "新情境：图书角的绿色笔记本在桌子下面的盒子里，桌上的黑色本子属于老师。给朋友写寻物指引，说明目标特征、位置和不能拿错的物品。",
  "successCriteria": [
    "绿色本子",
    "桌下盒子里",
    "黑色本子属于老师"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Your green notebook is in the box under the table. The black notebook on the table is the teacher's. Please check the colour before you take a notebook.",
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
  "markdown": "闭上眼回忆：蓝色钥匙是谁的？Omar的钥匙在碗里吗？先说完整答案，再核对蓝色属于Bea、Omar的在椅子上包下面。用in、on、under各说一个不同位置，必须带参照物。稍后把真实物品或纸片摆成新位置，让朋友按英语找到它；如果不方便移动物品，就画三个简单位置并口头说明，不只背这段钥匙对话。"
}
```
