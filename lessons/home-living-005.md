# 介绍我的家任务 · Welcome to Our Flat

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-005",
  "revision": 2,
  "categoryId": "home-living",
  "title": "介绍我的家任务",
  "titleEnglish": "Welcome to Our Flat",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "结合房间信息介绍住所",
    "清楚说明可使用和私人区域"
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
  "markdown": "你要向短暂来访的朋友介绍虚构公寓。查看房间用途图，再说明可以使用的地方及一条尊重隐私的规则。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A visitor's guide\n\nWelcome to our flat. The living room is for everyone. There is a sofa and a small table there. The kitchen is next to it. You can make tea in the kitchen. The blue door is the bathroom. My bedroom has a white door. Please knock before you come in. The spare room is for you tonight.\n\n欢迎来到我们的公寓。客厅供大家使用，里面有沙发和小桌子，厨房在客厅旁边。你可以在厨房泡茶。蓝门是浴室，我的卧室是白门，进来前请敲门。今晚客房给你使用。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/home-living-005.png",
  "alt": "房间用途表：客厅共享有沙发桌子，厨房可泡茶且在客厅旁，浴室蓝门，主人卧室白门需先敲门，客房今晚给客人。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "介绍空间先说名称和用途，再补充位置或使用规则。You can…表示允许做某事；Please knock…是礼貌指引。before后可接完整小句before you come in，说明进门前先做什么。my bedroom与the spare room是不同空间，不能看到bedroom就把所有卧室当成自己的。图表用短语，口头介绍要补成完整句。",
  "examples": [
    {
      "english": "You can make tea here.",
      "chinese": "你可以在这里泡茶。"
    },
    {
      "english": "The kitchen is next to the living room.",
      "chinese": "厨房在客厅旁边。"
    },
    {
      "english": "Please knock before you come in.",
      "chinese": "进来前请敲门。"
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
  "prompt": "根据用途图，访客今晚住哪里？",
  "choices": [
    {
      "id": "option-1",
      "text": "The white-door bedroom"
    },
    {
      "id": "option-2",
      "text": "The spare room"
    },
    {
      "id": "option-3",
      "text": "The kitchen"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "用途图和正文均把spare room指定给今晚访客。白门房间属于主人，需要敲门；厨房用于泡茶，不是因为能进入就能住宿。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪条给访客的指引正确？",
  "choices": [
    {
      "id": "option-1",
      "text": "The blue door is the bathroom."
    },
    {
      "id": "option-2",
      "text": "All bedrooms are shared."
    },
    {
      "id": "option-3",
      "text": "The kitchen is private."
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "图中浴室对应Blue door。主人的卧室明确是Private，厨房可用于泡茶；其他两句把共享和私人用途混淆了。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "朋友刚到门口，请根据图表写一段欢迎说明，介绍泡茶位置、浴室门的颜色、今晚客房安排，并礼貌提醒进入你卧室之前先敲门。",
  "successCriteria": [
    "厨房泡茶和蓝门浴室",
    "客房供今晚使用",
    "卧室先敲门"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Welcome! You can make tea in the kitchen. The bathroom has a blue door. The spare room is for you tonight. My bedroom has a white door. Please knock before you come in.",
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
  "prompt": "看图作一分钟以内的公寓导览，先说共享区域，再说明一个私人区域。",
  "successCriteria": [
    "图中至少三个空间",
    "一条允许的活动",
    "一条明确礼貌规则"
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
  "prompt": "新情境：社区工作室中大厅共享，茶水在大厅旁的小厨房，绿色门是洗手间，红色门后的储藏室仅员工使用。给新成员写导览，别照搬住宅的卧室规则。",
  "successCriteria": [
    "大厅和厨房位置",
    "绿色门洗手间",
    "红门储藏室仅员工"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The main hall is for everyone. You can make tea in the small kitchen next to it. The green door is the bathroom. The store room behind the red door is for staff only.",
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
  "markdown": "合上图表回忆：蓝门和白门分别通向哪里？访客今晚可以住哪一间？先说答案，再核对浴室、主人卧室和客房。用You can说一个许可，用Please说一个礼貌请求。明天换成工作室导览，保留“共享区域与私人区域”的区分，重新组织三句话；检查颜色、用途和规则是否一致，不要把住宅信息机械搬进新空间。"
}
```
