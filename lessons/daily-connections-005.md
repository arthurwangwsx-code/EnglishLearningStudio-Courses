# 新邻居见面任务 · Meeting a new neighbour at the welcome table

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "daily-connections-005",
  "revision": 2,
  "categoryId": "daily-connections",
  "title": "新邻居见面任务",
  "titleEnglish": "Meeting a new neighbour at the welcome table",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "结合活动告示找出时间、地点与可以接触的人。",
    "在新邻居见面情境中组合问候、介绍和一个实际问题。"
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
  "markdown": "你刚搬进Maple Court。看欢迎活动告示，再读组织者的说明。所有时间地点都是本课虚构信息，练习中不需要提供真实门牌。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Welcome to Maple Court\n\nWelcome, new neighbours! On Saturday, our welcome table is open from two to four in the afternoon in the shared garden. Jo can answer questions about the building. Luis can introduce the walking group. Please bring your first name, not your full address, for the name card. There is tea and water, but no lunch. If you arrive after four, please come to the next event instead.\n\n欢迎新邻居！星期六下午两点到四点，我们在公共花园设置欢迎桌。Jo可以回答有关楼宇的问题，Luis可以介绍散步小组。姓名卡只需要名字，不需要完整地址。现场有茶和水，但不提供午餐。如果四点后才到，请参加下次活动。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/daily-connections-005.png",
  "alt": "Maple Court欢迎告示：星期六下午2至4点，公共花园。Jo负责楼宇问题，Luis介绍散步小组；有茶和水，没有午餐。姓名卡只写名字；4点后到访应参加下次活动。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "综合见面任务需要先找到实际信息，再开始交谈。from two to four表示从两点到四点；Where is…?询问地点；Who can help me with…?询问谁能提供帮助。姓名卡中的first name是名字，不等于完整地址。不要把告示中的人物职责交换，也不要根据茶和水推断活动提供午餐。",
  "examples": [
    {
      "english": "The table is open from two to four.",
      "chinese": "欢迎桌开放时间是两点到四点。"
    },
    {
      "english": "Who can help me with the building rules?",
      "chinese": "谁能帮我了解楼宇规则？"
    },
    {
      "english": "Hi, I'm Kim. Where is the shared garden?",
      "chinese": "你好，我是Kim。公共花园在哪里？"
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
  "prompt": "You want to know about the walking group. Who should you speak to?",
  "choices": [
    {
      "id": "option-1",
      "text": "Luis."
    },
    {
      "id": "option-2",
      "text": "Jo."
    },
    {
      "id": "option-3",
      "text": "A lunch organiser."
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "告示把Walking与Luis对应，阅读说明也明确由Luis介绍散步小组。Jo负责楼宇问题，材料并没有午餐组织者，而且明确说不提供午餐。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Which visit matches the welcome-table information?",
  "choices": [
    {
      "id": "option-1",
      "text": "Saturday at five for lunch."
    },
    {
      "id": "option-2",
      "text": "Sunday at two with a full address card."
    },
    {
      "id": "option-3",
      "text": "Saturday at three, using a first-name card."
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "星期六三点位于2至4点的开放时段，first-name card也符合要求。五点已超过活动时间；星期日和完整地址卡都与给出的信息不一致。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "你叫Kim，星期六三点来到欢迎桌。写出向Luis打招呼、介绍自己，并询问散步小组的一段英语；只使用图文中确实提供的信息。",
  "successCriteria": [
    "称呼正确的联系人Luis。",
    "提供名字而非详细住址。",
    "问题聚焦散步小组。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello, Luis. I'm Kim, a new neighbour. Nice to meet you. Can you tell me about the walking group?",
  "minimumWords": 12,
  "maximumWords": 45
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "把图文告示当作真实任务卡，先向组织者打招呼并自我介绍，再询问一个楼宇或散步问题；最后以适合结束短交谈的方式告别。",
  "successCriteria": [
    "根据问题选择对应联系人。",
    "使用清楚的问候和名字。",
    "结束时不再加入未核实的新信息。"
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
  "prompt": "新的社区告示写着：Sunday 10-12，library entrance，Ana介绍读书小组，只有水。你十一点到达，请写一段向Ana介绍自己并询问小组的英语，不要沿用旧地点。",
  "successCriteria": [
    "使用新联系人Ana。",
    "把任务放在图书馆入口情境。",
    "不请求告示没有提供的午餐或茶。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Good morning, Ana. I'm Lee. I'm new here. Is this the library entrance? Can you tell me about the book group?",
  "minimumWords": 15,
  "maximumWords": 50
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "## 综合迁移自检\n1. 图中的活动在哪一天、哪个时段开放？\n2. 想问楼宇问题与散步活动，分别找谁？\n3. first name only是否要求填写完整住址？\n\n**自检线索：** 星期六2至4点；Jo与Luis分别负责两类信息；只写名字。现在遮住图，用自己的话复述三项实际安排，再对照检查。复述后换一张社区活动告示，重新组织问候、问题和告别，不只背诵人物姓名。"
}
```
