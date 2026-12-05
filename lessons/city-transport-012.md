# 改签出行计划 · Changing a Journey After Plans Change

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-012",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "改签出行计划",
  "titleEnglish": "Changing a Journey After Plans Change",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "说明原票与新出行需求",
    "在改签前核实条件、差价及座位"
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
  "markdown": "虚构铁路柜台讨论改出行日期。本课不陈述真实票务权利或规则，是否可改以故事中的查询结果为准。"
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
      "name": "Hugo"
    },
    {
      "id": "b",
      "name": "Clerk"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "My meeting has moved from Thursday to Friday. I have a Thursday ticket to Glenford. Could you check whether it can be changed?",
      "chinese": "会议从周四改周五。我有周四去Glenford的票，能查可否改吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes, I'll need to inspect the ticket conditions first. Which Friday service would you prefer?",
      "chinese": "可以先查票条件。想改周五哪班？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "The eight-ten service would suit the meeting, but I haven't checked availability. I don't want to buy another ticket before understanding the options.",
      "chinese": "八点十分适合，但未查余位。我不想不了解选项就另买。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "That is sensible to clarify. The original ticket's conditions, any price difference and seats on the new service all need checking separately.",
      "chinese": "先问清楚合适。原票条件、差价和新班余位需分别查。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Could you show me the complete amount and explain what happens to the old ticket before making a change?",
      "chinese": "更改前能给完整金额，并说明旧票怎么处理吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Of course. At this point, Friday at eight ten is your preference, not an accepted change. I'll ask you to confirm once I have the details.",
      "chinese": "当然。目前周五八点十分只是偏好，不是已改签。查清后请你确认。"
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
  "explanation": "改计划先交代原票日期目的地，再说新需求。whether it can be changed请求核实可改性，would suit说明偏好，not an accepted change保留状态。price difference只是价格差，complete amount可能还需看本题具体条件；不要自己假设免费、必付或一定有座。before making a change强调在执行前说明并让乘客确认。",
  "examples": [
    {
      "english": "Could you check whether my ticket can be changed?",
      "chinese": "能核实我的票是否可改吗？"
    },
    {
      "english": "The eight-ten service would suit me, if available.",
      "chinese": "若有余位，八点十分适合我。"
    },
    {
      "english": "Please explain the complete amount before changing it.",
      "chinese": "更改前请说明完整金额。"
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
  "prompt": "周五八点十分目前是什么状态？",
  "choices": [
    {
      "id": "option-1",
      "text": "Already accepted and paid"
    },
    {
      "id": "option-2",
      "text": "Hugo's preferred service, pending checks"
    },
    {
      "id": "option-3",
      "text": "A guaranteed free replacement"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "售票员明确它只是偏好，还需票条件、差价和余位检查。没有执行或付款记录，也没有免费保证，不能把提出新需求当成改签成功。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "更改前应分别核实什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Only the name of the destination"
    },
    {
      "id": "option-2",
      "text": "Old conditions, new availability and complete cost"
    },
    {
      "id": "option-3",
      "text": "A guessed policy from another operator"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "对话列出原票条件、所选班次余位和费用，并询问旧票处理。其他运营方经验或只知道目的地不能代替这张票的具体查询。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Hugo写改签咨询，说明原周四Glenford票、会议改周五、偏好八点十分，询问原票条件、余位、完整费用和旧票处理，并请对方执行前等你确认。",
  "successCriteria": [
    "原新需求完整",
    "四项核实",
    "先确认后执行"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "My meeting has moved to Friday, so I'd like to ask about changing my Thursday ticket to Glenford. My preferred service is Friday at eight ten, if available. Could you check the original conditions, seats and complete cost, and explain what happens to the old ticket? Please wait for my confirmation before making the change.",
  "minimumWords": 45,
  "maximumWords": 100
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练改计划请求，分开原安排、新偏好、待核实条件和执行前确认。",
  "successCriteria": [
    "不默认新方案有位",
    "费用未知不编数字",
    "明确需本人接受"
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
  "prompt": "新情境：你订周六摄影课，活动改到周日，你偏好上午十点但未查余位。写改课询问，核实原报名条件、差额、旧名额处理，执行前等确认，不套铁路政策。",
  "successCriteria": [
    "原周六改周日需求",
    "十点偏好待位",
    "条件费用旧名额与确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I booked the Saturday photography class, but my plans have changed and I would prefer Sunday at ten, if a place is available. Could you check the original booking conditions, any price difference and what would happen to my Saturday place? Please explain the full arrangement and wait for my confirmation before moving the booking.",
  "minimumWords": 45,
  "maximumWords": 100
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "回想：想改到某班就等于有座吗？价格差与完整更改金额是否必然同义？核对仍需查位、费用范围需说明。把改签消息拆成原票、新需求、条件、确认四段。明天换课程改期，避免把一种虚构规则推广为真实票务政策；在对方执行前取得清晰说明，也不把咨询过程登记为已经完成更改。"
}
```
