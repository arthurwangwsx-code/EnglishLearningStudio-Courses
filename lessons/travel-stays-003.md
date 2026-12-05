# 办理酒店入住 · Checking In at the Front Desk

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-003",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "办理酒店入住",
  "titleEnglish": "Checking In at the Front Desk",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用姓名和预订信息办理入住交流",
    "核对房号与退房时间"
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
  "markdown": "虚构旅客Sam到前台办理入住。只练习合成信息，不需要出示或上传真实证件与预订资料。"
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
      "name": "Sam"
    },
    {
      "id": "b",
      "name": "Receptionist"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Hello, I have a booking under Sam Lee for two nights.",
      "chinese": "你好，我以Sam Lee名字订了两晚。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Welcome. May I check your booking reference here at the desk?",
      "chinese": "欢迎，可以在柜台核对预订号吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Yes, here it is. Is the room ready?",
      "chinese": "可以，在这里。房间准备好了吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes. Your room is 208, on the second floor. The lift is beside reception.",
      "chinese": "好了，二层208，电梯在前台旁。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Thank you. What time is check-out?",
      "chinese": "谢谢，几点退房？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "For this booking, check-out is at eleven in the morning. Here is your key card.",
      "chinese": "这次预订上午十一点退房，这是房卡。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Room 208 and check-out at eleven. Could you show me where to go?",
      "chinese": "208，十一点退房。能指一下怎么去吗？"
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
  "explanation": "I have a booking under…说明预订姓名，booking reference是预订编号，不是银行卡密码。Is the room ready?询问当前能否使用。key card是房卡，check-out与check-in分别退房入住。房号208与楼层信息需按前台给出的本地标记核实，不能只凭数字推断任何酒店规律。最后复述可及时纠正误听。",
  "examples": [
    {
      "english": "I have a booking under Sam Lee.",
      "chinese": "我以Sam Lee名字预订。"
    },
    {
      "english": "Is the room ready?",
      "chinese": "房间准备好了吗？"
    },
    {
      "english": "What time is check-out?",
      "chinese": "几点退房？"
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
  "prompt": "本题前台确认的房号是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "208"
    },
    {
      "id": "option-2",
      "text": "280"
    },
    {
      "id": "option-3",
      "text": "802"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "前台明确说208，Sam也复述208。近似数字容易误听，因此核对房号有实际作用，但不能把其他数字仅凭相似发音当作正确。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "十一点对应什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Tonight's dinner"
    },
    {
      "id": "option-2",
      "text": "Morning check-out for this booking"
    },
    {
      "id": "option-3",
      "text": "A universal hotel check-in rule"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "前台说这次预订上午十一点退房，不是晚餐或入住时间，也不是所有酒店的统一规定。复述时应保留事件、上午和本次范围。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Sam身份写前台确认话语，包含姓名两晚、核对208、上午十一退房及询问电梯路线，不加入真实证件信息或把本次时间推广为所有酒店规则。",
  "successCriteria": [
    "Sam Lee两晚",
    "208十一点退房",
    "路线询问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I have a booking under Sam Lee for two nights. Thank you for the key card. Could I confirm that my room is 208 and check-out is at eleven in the morning? Where is the lift, please?",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练入住，接待员读出一个合成房号后复述，再询问一个实用信息。",
  "successCriteria": [
    "预订姓名清楚",
    "房号复述",
    "不使用真实敏感资料"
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
  "prompt": "新情境：你到工作坊签到，名字Alex Park，参加一天，分到B12桌，下午五点结束，材料柜在前台后。写签到确认与材料位置提问，不沿用酒店房卡和退房。",
  "successCriteria": [
    "Alex Park一天",
    "B12五点结束",
    "材料柜问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello, I'm registered under Alex Park for today's workshop. Could I confirm that my table is B12 and the session ends at five this afternoon? Thank you. Where can I find the materials cupboard behind reception?",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：Sam预订几晚？十一点是入住还是退房？核对两晚、上午退房。读三组合成房号，让同伴复述检查，再问电梯在哪里。明天换活动签到，用姓名、分配位置和结束时间练习同样的核对能力；真实证件或预订编号不必用于公开语言练习，时间条件也不推广为所有酒店通则。"
}
```
