# 办理机场值机 · Checking In for a Practice Flight

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-007",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "办理机场值机",
  "titleEnglish": "Checking In for a Practice Flight",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "核对模拟航班目的地与托运行李数量",
    "向服务方询问具体要求而非套用旧规则"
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
  "markdown": "完全虚构航空柜台交流，不提供真实证件、签证、行李额度或安检规定。具体旅行要求应查实际承运方当前信息。"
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
      "name": "Noa"
    },
    {
      "id": "b",
      "name": "Agent"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Hello, I'm checking in for the practice flight to Elm City. I have my booking details here.",
      "chinese": "你好，办理去Elm City的模拟航班手续，预订信息在这里。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Let me check the destination and date. Are you asking to check a bag for this booking?",
      "chinese": "我核对目的地日期。这次要办理托运吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "I have one suitcase. Could you confirm what my booking includes before I leave it with you?",
      "chinese": "一个箱子。交给你前能确认本预订包含什么吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes. The included allowance and any charges need to be checked against this booking, not assumed from another journey.",
      "chinese": "可以，额度费用需核本预订，不沿用别次旅行。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Thank you. Please also explain which documents you need to see and where I can check current gate information.",
      "chinese": "谢谢，也请说明要看哪些文件，以及哪里查当前登机口。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "I'll explain the requirements for this simulated service. After check-in, confirm the boarding information on the current display rather than treat an earlier gate as permanent.",
      "chinese": "会说明这次模拟服务要求。手续后再查显示屏登机信息，不把旧登机口当永久不变。"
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
  "explanation": "check in for a flight办理航班手续，check a bag办理托运，动作相关但不相同。allowance指本预订包含的额度，charges是费用，两者都应结合具体服务核实。before I leave it with you强调交付前问清。current gate information是当前登机口信息，不是永远固定的号码；本课没有列真实限重或证件规则，不能自行补充。",
  "examples": [
    {
      "english": "I'd like to check in for my flight.",
      "chinese": "我想办理航班手续。"
    },
    {
      "english": "Could you confirm what my booking includes?",
      "chinese": "能确认预订包含什么吗？"
    },
    {
      "english": "Where can I check the current gate information?",
      "chinese": "哪里查当前登机口信息？"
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
  "prompt": "Noa明确提出几个托运行李？",
  "choices": [
    {
      "id": "option-1",
      "text": "One suitcase"
    },
    {
      "id": "option-2",
      "text": "Two bags automatically included"
    },
    {
      "id": "option-3",
      "text": "No bag of any kind"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Noa说一个箱子，但并未得知是否包含或收费。行李数量是自己的请求，额度则需核实，不能把one suitcase改成所有票自动含两件。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "能从上次旅程直接推定本次额度吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, every booking is identical"
    },
    {
      "id": "option-2",
      "text": "No, it needs checking against this booking"
    },
    {
      "id": "option-3",
      "text": "Only if an old gate number is remembered"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "对话明确按这次预订查询，不套用别次。额度、费用与登机口是不同信息，记得旧号码不能证明本次行李条件。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Noa身份写柜台请求，说明去Elm City模拟航班、一箱拟托运，询问本预订额度费用、所需文件及当前登机信息；不加入真实限重或通行要求。",
  "successCriteria": [
    "目的地拟一箱",
    "额度费用待核",
    "文件和当前信息询问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'd like to check in for the practice flight to Elm City. I have one suitcase that I'd like to check. Could you confirm this booking's included allowance and any charges first? Please explain which documents you need to see and where I should check the current boarding and gate information.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练模拟值机，只提出自己的请求与核实问题，不给同伴现实规则答案。",
  "successCriteria": [
    "check in与check bag区别",
    "不套旧额度",
    "当前信息主动查"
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
  "prompt": "新情境：你向虚构展馆托存一件展品，报名是否含存放未知，需问尺寸条件、费用和取件处当前信息。写咨询，不借用航空限重或证件规则。",
  "successCriteria": [
    "一件展品",
    "报名包含与尺寸费用待核",
    "当前取件信息"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'd like to store one display item during the event. Could you check whether storage is included in my registration and explain any size conditions or additional charge? Please tell me what information you need from me and where I can check the current collection point before leaving the item.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "回忆：一个箱子是已确认免费额度吗？旧登机口是否永久有效？核对只是拟托运数量、登机信息需当前核实。用check in与check a bag各说一句，再提出包含范围问题。明天换展品托存练习，把本题未给的规则留作询问；真实航空或通行要求须另查实际当前来源，不使用模拟课堂数字或旧旅行经验替代。"
}
```
