# 协调发言顺序 · Sharing the Speaking Order

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-009",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "协调发言顺序",
  "titleEnglish": "Sharing the Speaking Order",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "礼貌请求发言并安排先后",
    "让插话与回应都有清楚回到点"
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
  "markdown": "三角色虚构会议，练习话轮协调，不提供某个视频软件的操作指南。"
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
      "name": "Chair"
    },
    {
      "id": "b",
      "name": "Nora"
    },
    {
      "id": "c",
      "name": "Miguel"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "b",
      "english": "I have one more point about the proposed training session. Could I add it before we choose the format?",
      "chinese": "培训形式决定前能补一点吗？"
    },
    {
      "id": "turn-02",
      "roleId": "c",
      "english": "I also have a question, but I don't want to talk over Nora.",
      "chinese": "也有问题，不想盖过Nora。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Let's hear Nora's point first, then Miguel's question. Please keep the point brief so both of you have time.",
      "chinese": "先Nora再Miguel，请简短让双方有时间。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Thank you. My point is that the examples should show the same task in both formats, or the comparison won't be clear.",
      "chinese": "例子两形式应同任务，否则比较不清。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "I've noted that. Miguel, your question now? We can return to Nora if it needs a response.",
      "chinese": "已记，Miguel请问，需回应再回Nora。"
    },
    {
      "id": "turn-06",
      "roleId": "c",
      "english": "How will people send questions after trying the examples? I want to make sure the feedback route is part of the plan.",
      "chinese": "试例后如何送问题？反馈路径也该在计划。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Good. Let's answer that, then check whether Nora needs to respond before we move on. A speaking order should help us hear both points, not lose one.",
      "chinese": "先答再核Nora是否回应，顺序要让两点被听见而非漏一方。"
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
  "explanation": "talk over someone指盖过别人讲话，could I add…请求话轮，first…then…明确先后。keep it brief限制长度不是否定观点，return to…说明稍后回到谁。主持可说I've noted that记录后交话轮，再留回应机会，避免把排到后面误作永远不处理。发言顺序服务理解，不等于谁先讲谁的观点就自动获通过。",
  "examples": [
    {
      "english": "Let's hear Nora first, then Miguel.",
      "chinese": "先听Nora再Miguel。"
    },
    {
      "english": "I don't want to talk over you.",
      "chinese": "不想盖过你讲话。"
    },
    {
      "english": "We'll return to your response before moving on.",
      "chinese": "往下前回你回应。"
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
  "prompt": "主持安排谁先谁后？",
  "choices": [
    {
      "id": "option-1",
      "text": "Nora's point, then Miguel's question"
    },
    {
      "id": "option-2",
      "text": "Miguel only, with Nora removed"
    },
    {
      "id": "option-3",
      "text": "Everyone at the same time"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "主持明确first Nora then Miguel，并要求简短让双方都有时间。不是删除Nora，也不是同时说话；后续还留回应机会。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Miguel关心什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The route for feedback after examples"
    },
    {
      "id": "option-2",
      "text": "The colour of Nora's chair"
    },
    {
      "id": "option-3",
      "text": "A decision already made without questions"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Miguel问试例后怎么提交问题，希望反馈方式在计划内。Nora谈同任务比较，两人观点不同，协调话轮应让内容各自被记录而非混成一项。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替主持写简短话轮说明，先Nora同任务比较点、再Miguel反馈路径问题，答后留Nora回应才转项，强调简短不等于观点已批准。",
  "successCriteria": [
    "两人内容不混",
    "先后与回到点",
    "听见非自动同意"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We'll hear Nora's brief point about using the same task in both formats, then Miguel's question about the feedback route. After answering that question, we'll check whether Nora wants to respond before moving on. This order gives both contributions space; hearing a point first does not mean the proposal has already been accepted.",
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
  "prompt": "三人模拟两人都想说话，主持安排先后并在下一议题前给回应机会。",
  "successCriteria": [
    "不同时盖声",
    "顺序可复述",
    "后排观点不丢"
  ],
  "referenceTurnIds": [
    "turn-06",
    "turn-07"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：读书会Ana想讲结尾、Bo问人物动机，主持先Ana简述再Bo，答后回Ana补一句，再转下章。写话轮安排，不把先讲当解释获全体同意。",
  "successCriteria": [
    "Ana结尾Bo动机",
    "明确回到Ana",
    "先说不等同接受"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Let's hear Ana's short point about the ending first, then Bo's question about the character's motive. After discussing the question, we'll return to Ana for one response before moving to the next chapter. Please avoid speaking over each other. The order is for understanding, not a decision that the first interpretation is the group's agreed answer.",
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
  "markdown": "回忆：排后发言是否就是不处理？Nora与Miguel说的是同一内容吗？核对不是、比较例子与反馈路径。练first、then、return to三个连接，让两个人都被听见。明天换读书会轮次，保留回应机会；主持话轮不是决定观点正确，也不应因一个人已说过就让其关键回应永远消失。"
}
```
