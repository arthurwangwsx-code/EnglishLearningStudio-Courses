# 酒店入住任务 · A Complete Check-In Conversation

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-005",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "酒店入住任务",
  "titleEnglish": "A Complete Check-In Conversation",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "结合合成预订卡完成入住确认",
    "发现房型与人数信息不一致并询问"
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
  "markdown": "使用原创合成预订卡练习，不输入真实姓名、住址或证件。卡片与前台初步口述有一处不同，应核实而非自行更改。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Check one mismatch\n\nYour practice booking is under Robin Chen for two adults, one twin room, from 8 July to 10 July. A twin room has two separate beds in this booking description. At reception, the first message says 'one double bed'. You want the booked two-bed arrangement, so you ask the receptionist to check before accepting a room. The two-night dates and two adults are correct. Breakfast is not listed as included.\n\n合成预订Robin Chen，两成人一间双床，七月八至十，两晚；本描述双床是两张分开的床。前台最初说一张双人床，你需在接受房间前核对。日期人数正确，早餐未列包含。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/travel-stays-005.png",
  "alt": "合成预订对照：两成人、七月八至十两晚一致，但预订双床两张，前台初说一张双人床；早餐未说明包含需问。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "twin与double在本卡明确是两分床与一双人床，实际预订应核对具体床型说明而非只靠单词猜。The booking says…but I heard…礼貌指出差别，Could you check…?请求核实。before accepting保留决定状态。not listed as included只说明未确认包含，不等于已经查明不能购买，也不能自动加订早餐。",
  "examples": [
    {
      "english": "The booking says two separate beds.",
      "chinese": "预订写的是两张分开的床。"
    },
    {
      "english": "Could you check the room arrangement?",
      "chinese": "能核对房间安排吗？"
    },
    {
      "english": "Please confirm the breakfast price before adding it.",
      "chinese": "添加早餐前请确认价格。"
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
  "prompt": "哪项需要优先核对不一致？",
  "choices": [
    {
      "id": "option-1",
      "text": "The bed arrangement"
    },
    {
      "id": "option-2",
      "text": "The number of adults already matching"
    },
    {
      "id": "option-3",
      "text": "A made-up passport number"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "表中房间一栏两床与一床不一致，而人数日期匹配。使用合成资料就能练习，没必要添加或披露真实证件编号来解决语言题。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "早餐目前应怎样描述？",
  "choices": [
    {
      "id": "option-1",
      "text": "Definitely free for everyone"
    },
    {
      "id": "option-2",
      "text": "Not listed as included; ask before adding"
    },
    {
      "id": "option-3",
      "text": "Already ordered for both mornings"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "卡片没有列包含，需问价格及是否添加。未写不等于已经加订，也不能反过来直接宣称所有客人免费，状态需保留未知。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Robin在前台写一段话，复述两成人七月八至十两晚，指出预订两分床而刚听一双人床，请先核对，再询问早餐范围价格且未同意添加。",
  "successCriteria": [
    "正确日期人数",
    "床型差异礼貌核对",
    "早餐先询后决定"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "My booking under Robin Chen is for two adults from 8 to 10 July, for two nights. The card says two separate beds, but I heard one double bed. Could you check that before we accept the room? Also, is breakfast included, and what would it cost if we choose to add it?",
  "minimumWords": 40,
  "maximumWords": 80
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "看卡片演练完整入住，先确认一致项，再核对床型差异，最后问一项未确认信息。",
  "successCriteria": [
    "不把差异都说成错误",
    "具体床型而非只喊不对",
    "未问清不自动加项目"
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
  "prompt": "新情境：合成工作坊预订Taylor，两成人两天，订两个独立工作台，前台说共用一张；材料费用未写。写核对与费用询问，不使用酒店床型词。",
  "successCriteria": [
    "两人两天",
    "两独立台与一共享差别",
    "材料费用先确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Our workshop booking under Taylor is for two adults over two days. The confirmation lists two separate worktables, but the desk mentioned one shared table. Could you check the arrangement before we begin? Please also explain whether materials are included and the price if they are optional, before adding anything.",
  "minimumWords": 40,
  "maximumWords": 80
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上预订卡回答：两张床与两间房相同吗？未写早餐包含是否等于已加早餐？核对床数房数不同、添加仍需选择。把一致字段与不一致字段分两组，再礼貌指出唯一差别。明天换工作坊工作台场景，先引用记录再问；不需要真实预订资料，也不把一次核对误写成所有条件已经解决。"
}
```
