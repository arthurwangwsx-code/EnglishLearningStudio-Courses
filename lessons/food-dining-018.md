# 委婉表达用餐不满 · A Clear and Courteous Complaint

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-018",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "委婉表达用餐不满",
  "titleEnglish": "A Clear and Courteous Complaint",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "具体说明用餐体验与预期差别",
    "提出适度处理请求并记录未解决项"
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
  "markdown": "餐后顾客Tessa就等待与冷菜沟通。它是虚构普通服务情境，不涉及食品安全事故或法律索赔。"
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
      "name": "Tessa"
    },
    {
      "id": "b",
      "name": "Manager"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Could I speak with you about our meal? I appreciate that the restaurant is busy, but two dishes arrived much later than the others, and mine was cold when it reached the table.",
      "chinese": "可以聊聊用餐情况吗？我理解餐厅忙，但两道比其他晚很多，我那道上桌时是冷的。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I'm sorry the experience was disappointing. Could you tell me roughly when you ordered and which dish was cold?",
      "chinese": "抱歉让你失望。能说大概何时下单、哪道是冷的吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "We ordered around seven. The first plates came at seven twenty, and the last two at seven fifty. Mine was the vegetable pasta. I mentioned it to a server, but we haven't agreed on a response yet.",
      "chinese": "约七点下单，首批七点二十到，最后两道七点五十。冷的是蔬菜意面，我跟服务员说过，但还没商定处理。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Thank you for being specific. I can check with the team and discuss what we can offer. Would you like a replacement, or would you rather discuss the bill since you're about to leave?",
      "chinese": "谢谢说清楚。我可向团队核实并讨论能提供什么。想换一份，还是快走了谈账单处理？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "We need to leave soon, so another dish would not help now. Could you review the charge for the cold pasta and explain the available options?",
      "chinese": "我们快走了，再来一份现在无助。能复核冷意面的收费并说明可选处理吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. I'll check before promising an adjustment and come back to you in a few minutes. I understand the issue is not resolved merely because we've discussed it.",
      "chinese": "可以，我先核实再承诺调整，几分钟后回来。我理解谈过不代表已经解决。"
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
  "explanation": "委婉投诉不是把问题淡化到无法理解，而是礼貌开头后说具体事实和影响。I appreciate…but…承认背景仍保留问题；roughly表示时间大致值，不应改成精确记录。Would not help now解释为何拒绝某方案，available options请求对方说明可行处理。discussed与resolved不同，未明确同意前不写“已补偿”。",
  "examples": [
    {
      "english": "I appreciate you're busy, but the dishes arrived far apart.",
      "chinese": "我理解你们忙，但菜品上桌相隔很久。"
    },
    {
      "english": "A replacement would not help because we need to leave.",
      "chinese": "我们要走了，再换一份无助。"
    },
    {
      "english": "Could you explain the available options?",
      "chinese": "能说明可行处理方式吗？"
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
  "prompt": "Tessa为什么不选择再上一份？",
  "choices": [
    {
      "id": "option-1",
      "text": "She has already agreed to stay all evening"
    },
    {
      "id": "option-2",
      "text": "They need to leave soon"
    },
    {
      "id": "option-3",
      "text": "She never mentioned the cold dish"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "她需要很快离开，因此替换无法解决当前时间限制，并非从未提过问题。服务员曾被告知，但尚未商定响应，这也是她找经理的原因。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "对话结尾问题是什么状态？",
  "choices": [
    {
      "id": "option-1",
      "text": "Fully resolved with a guaranteed refund"
    },
    {
      "id": "option-2",
      "text": "Under review, with no promised adjustment yet"
    },
    {
      "id": "option-3",
      "text": "Never acknowledged by the manager"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "经理承认问题并要核实可行方案，但尚未承诺账单调整。讨论、承认、核实与最终解决是不同状态，不能提前记录为退款完成。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Tessa写给经理的简短事实摘要，保留约七点下单、两批上桌时间、冷意面和离开限制，提出账单复核请求并说明处理尚待确认，避免夸大为精确审计或补偿承诺。",
  "successCriteria": [
    "时间与菜品事实",
    "替换不适用的原因",
    "请求与结果状态分开"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We ordered at around seven. Some dishes arrived at seven twenty, but the last two came at seven fifty, and my vegetable pasta was cold. I reported it, but we have not yet agreed on a response. As we need to leave soon, a replacement would not help. Could you review the charge and explain the available options? I understand that any adjustment still needs confirmation.",
  "minimumWords": 55,
  "maximumWords": 120
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练投诉：礼貌开场、三项具体事实、时间限制、可行请求，再确认对方下一步而不提前宣告解决。",
  "successCriteria": [
    "不靠人格指责",
    "请求与情境相符",
    "未解决状态明确"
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
  "prompt": "新情境：打印订单约十点交付，实际十一点才到且两页倒置；你十二点演示，不能整批重印。写沟通说明，请问能否先修两页及确认费用，未承诺前不宣布已处理。",
  "successCriteria": [
    "约定实际差异",
    "十二点截止及有限修复",
    "核实方案费用与状态"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We expected the copies at around ten, but they arrived at eleven and two pages were upside down. I appreciate that the shop is busy, but our presentation starts at noon, so reprinting the whole order would not help. Could you check whether the two pages can be corrected in time and confirm any agreed charge? We have raised the issue, but a solution has not yet been confirmed.",
  "minimumWords": 55,
  "maximumWords": 120
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：约七点能改写成精确七点整吗？经理承认问题是否等于已退款？核对大致时间应保留、承认与解决不同。把一段情绪化投诉改成事实、影响、请求、状态四部分。明天换打印服务情境，说明为什么某种处理不适用，再问实际可行选项；避免把礼貌表达误当成放弃问题，也避免把讨论过程记作完成结果。"
}
```
