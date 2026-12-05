# 询问无障碍设施 · Asking About a Step-Free Route

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-009",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "询问无障碍设施",
  "titleEnglish": "Asking About a Step-Free Route",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "说明具体通行需求并核实完整路线",
    "区分设施存在、当前可用与全程匹配"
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
  "markdown": "虚构旅客Ren询问站内无台阶路线。重点是尊重本人需求与当前确认，不根据外观替人判断能力，也不保证真实设施状态。"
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
      "name": "Ren"
    },
    {
      "id": "b",
      "name": "Staff"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Could you help me check a step-free route to Platform Two? I need to avoid stairs throughout the route.",
      "chinese": "能帮我查到二号站台的无台阶路线吗？我全程都需要避开楼梯。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "There is a lift near the west entrance. Let me check whether it is operating today and whether that route reaches your platform.",
      "chinese": "西入口附近有电梯。我查今天是否运行，以及那条路线是否通到你的站台。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Thank you. I also need to know how far the route is from the entrance. Please explain it rather than choose for me.",
      "chinese": "谢谢，还想知道从入口过去多远。请给信息而非替我选择。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Of course. I haven't confirmed the full route yet, so I won't say it is suitable just because a lift is listed.",
      "chinese": "当然。全程没查清，我不会仅因列有电梯就说一定合适。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "If there is a problem with that lift, could you explain the alternatives and where I can ask for assistance?",
      "chinese": "如果那部电梯有问题，能说明替代路线和求助位置吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. I'll check the current information and then go through the options with you.",
      "chinese": "可以，我查当前信息，再和你逐项看选项。"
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
  "explanation": "step-free route说明无台阶路径，throughout强调全程而不是入口一段。operating today核实当前运行，listed只说明记录中存在。suitable for my needs需要结合本人具体需求判断，不能由他人看外观决定。Could you explain the alternatives?请求信息，go through the options with you表示共同核对，保留旅客自主选择。",
  "examples": [
    {
      "english": "I need to avoid stairs throughout the route.",
      "chinese": "我全程需要避开楼梯。"
    },
    {
      "english": "Is the lift operating today?",
      "chinese": "电梯今天在运行吗？"
    },
    {
      "english": "Please explain the options so I can decide.",
      "chinese": "请说明选项，让我决定。"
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
  "prompt": "为什么列有电梯还不能直接说路线合适？",
  "choices": [
    {
      "id": "option-1",
      "text": "Current operation and full platform access remain unchecked"
    },
    {
      "id": "option-2",
      "text": "No one may ask about lifts"
    },
    {
      "id": "option-3",
      "text": "All stations have identical routes"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "电梯是否运行、能否连接到所需站台及全程距离尚待确认。存在一项设施不等于完整路线已匹配，不能把记录信息升级为当前适用保证。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪种帮助方式符合Ren的请求？",
  "choices": [
    {
      "id": "option-1",
      "text": "Choose without explaining"
    },
    {
      "id": "option-2",
      "text": "Explain current routes and alternatives for Ren to decide"
    },
    {
      "id": "option-3",
      "text": "Judge needs only from appearance"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Ren明确希望获得说明而不是被代选。工作人员会查当前信息并一起看选项，既不根据外观判断，也不跳过旅客对距离与全程的具体询问。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Ren身份写咨询请求，说明到二号站台全程无台阶、想知道距离与电梯当前运行，若不可用请解释替代及求助点。让信息支持自主决定，不要求无法验证的保证。",
  "successCriteria": [
    "全程与站台具体",
    "距离当前运行",
    "替代求助及自己选择"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please help me check a step-free route to Platform Two. I need to avoid stairs throughout, and I'd like to know the distance from the entrance. Is the west-entrance lift operating today and connected to that platform? If not, please explain the alternatives and assistance point so I can decide which option meets my needs.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "练习清楚说明一项通行需求，询问当前设施和完整路径，不代表所有旅客作同一选择。",
  "successCriteria": [
    "需求由本人定义",
    "存在与可用区分",
    "有替代问题"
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
  "prompt": "新情境：你带大型展品去会场，需要全程无楼梯并核实门宽和距离，场地只说有货梯。写询问当前货梯、到展区路线和替代安排，不直接认定“有梯就能到”。",
  "successCriteria": [
    "展品通行的具体条件",
    "当前货梯和完整路线",
    "门宽距离及替代"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We need to move a large display to the exhibition area without using stairs. Could you confirm whether the goods lift is operating and connects to the full route? Please provide the relevant door widths and travel distance rather than assume the lift alone makes it suitable. If that route is unavailable, what alternatives can we discuss?",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "回忆：listed和operating today相同吗？Ren为什么强调throughout？核对记录存在不等于当前可用、全程需避开楼梯。写三个信息问题：设施、路径、距离。明天换展品通行情境，明确对象和尺寸需求，别把一种需求推广到所有人；现实出行应核实当前信息，提供帮助时让本人根据说明选择，而不靠外观或单一设施作判断。"
}
```
