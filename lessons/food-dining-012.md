# 解释上错菜的问题 · When the Wrong Dish Arrives

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-012",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "解释上错菜的问题",
  "titleEnglish": "When the Wrong Dish Arrives",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "礼貌指出收到项目与订单的差别",
    "核对替换安排、等待时间与账单"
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
  "markdown": "Ben收到错误餐点。他先请服务员核对订单，再讨论对方能实际提供的处理方式，不推断失误动机。"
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
      "name": "Ben"
    },
    {
      "id": "b",
      "name": "Server"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Excuse me, I think this may be for another table. I ordered the mushroom pasta, but this looks like chicken rice.",
      "chinese": "不好意思，这可能是另一桌的。我点的是蘑菇意面，但这看起来是鸡肉饭。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I'm sorry. Let me check the order ticket before I take anything away. Yes, your ticket says mushroom pasta.",
      "chinese": "抱歉，我先核对订单再收走。确实写的是蘑菇意面。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Thank you. Could you let me know how long the correct dish would take? I need to leave by one thirty.",
      "chinese": "谢谢。能告诉我正确那份要等多久吗？我一点半前需要离开。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "The kitchen estimates ten minutes, but I'll confirm with them. We can also discuss a different option if that won't work for you.",
      "chinese": "厨房估计十分钟，我再确认。如果不合适也可讨论别的选择。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Please check first. I haven't eaten this dish. I'd prefer the pasta if it can arrive before one fifteen.",
      "chinese": "请先确认。我还没吃这份。如果一点十五前能到，我还是想要意面。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Understood. I'll confirm the timing and make sure the bill reflects the dish you actually choose. I won't assume you want both.",
      "chinese": "明白。我确认时间，并确保账单按你实际选择的菜，不会假定两份都要。"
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
  "explanation": "指出错误可用I think this may be…降低未经核实判断的强度，再说明I ordered…but this looks like…。need to leave by给出实际截止时间，would take询问处理时长。estimates是估计，confirm才是核实；I'd prefer…if…表达有条件偏好。don't assume I want both区分替换与增加项目，账单也应核对实际选择。",
  "examples": [
    {
      "english": "I ordered pasta, but this looks like rice.",
      "chinese": "我点的是意面，但这看起来是米饭。"
    },
    {
      "english": "Could you confirm how long it would take?",
      "chinese": "能确认要等多久吗？"
    },
    {
      "english": "I'd prefer the pasta if it can arrive in time.",
      "chinese": "如果来得及，我更想要意面。"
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
  "prompt": "订单单据确认Ben点的是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Chicken rice"
    },
    {
      "id": "option-2",
      "text": "Mushroom pasta"
    },
    {
      "id": "option-3",
      "text": "Both dishes"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "服务员核对后确认单据是蘑菇意面。鸡肉饭是误送的餐点，Ben没有说要两份，不能把桌上出现的菜都算进他的选择。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Ben给出的决定条件是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Pasta arrives before one fifteen"
    },
    {
      "id": "option-2",
      "text": "Any dish can arrive after two"
    },
    {
      "id": "option-3",
      "text": "He must accept the ten-minute estimate without checking"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Ben一点半前要离开，希望意面一点十五前到；这为是否等待提供条件。十分钟仍是厨房估计并待确认，不是顾客必须无条件接受的保证。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Ben写给服务员的简短澄清，说明原订单与误送餐点、尚未食用、一点十五前送达才偏好意面，并请求核对时间和最终账单，不要求两份都留下。",
  "successCriteria": [
    "差异与未食用",
    "一点十五条件",
    "确认时间和实际选择账单"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I ordered mushroom pasta, but chicken rice arrived, and I haven't eaten it. I need to leave by one thirty, so I'd prefer the pasta only if it can arrive before one fifteen. Could you confirm the timing with the kitchen and make sure the bill shows whichever dish we finally agree on, rather than both?",
  "minimumWords": 45,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练收到错误项目后的沟通：先核实差别，说明时间限制，听处理选项，再有条件接受。",
  "successCriteria": [
    "先核对事实",
    "条件明确",
    "复述最终选择而非猜测"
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
  "prompt": "新情境：打印店把你订的十张A3海报印成A4。你三点要走，若两点半前可重印就接受，否则想讨论替代方案。写清差别、时间条件与费用核对，不下未经证实的责任结论。",
  "successCriteria": [
    "十张A3与A4区别",
    "两点半三点时间关系",
    "核实方案和费用"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I ordered ten A3 posters, but these appear to be A4. Could you check the order record? I need to leave at three, so I'd prefer a reprint if it can be ready by two thirty. If not, could we discuss an alternative? Please confirm the timing and any agreed charges before proceeding.",
  "minimumWords": 45,
  "maximumWords": 95
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先回答：Ben是不是一开始就确认厨房只需十分钟？他为何说一点十五前而非一点半前到菜？核对时间还待确认，且离开前需要用餐时间。把“你送错了所以立刻解决”改成事实、截止条件、确认请求三部分。次日用打印情境再练，检查是否明确替换而非增加项目，以及最终费用有没有对应双方实际选择。"
}
```
