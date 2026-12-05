# 处理常见投诉 · Respond to a Common Service Complaint

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-011",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "处理常见投诉",
  "titleEnglish": "Respond to a Common Service Complaint",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "先确认具体经历及影响再查原因与处理",
    "避免用辩解或空泛道歉代替下一步"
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
  "markdown": "虚构成人活动取件柜台延误投诉，处理选项仅为故事设定，不判断真实消费者法律权利。"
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
      "id": "c",
      "name": "Customer — Priya"
    },
    {
      "id": "s",
      "name": "Staff — Owen"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "I was told my workshop materials would be ready at ten. It's nearly eleven, and I've been waiting instead of setting up the room. This is affecting the whole morning.",
      "chinese": "说十点资料好，快十一还等没布置，影响整上午。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "I'm sorry you've had that wait, especially when you need to set up. Let me check the collection record and find out which part is holding the pack up.",
      "chinese": "抱歉耽误布置，查领取记录看哪部分卡。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "Please don't just tell me it will be ready soon. I need to decide whether to ask a colleague to collect it while I go back.",
      "chinese": "别只说很快，我得决定是否回去让同事来取。"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "That's reasonable. The record shows the workbooks are ready, but the separate activity cards are still being counted. I'll ask the desk lead for a specific update now, then explain what can be collected separately.",
      "chinese": "合理。讲义好了，活动卡仍点数；现在问负责人具体更新再说明可分取什么。"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "If the workbooks are ready, I can take those. Can my colleague collect the cards later?",
      "chinese": "讲义好我先拿，同事晚点领卡可以吗？"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "I'll check the collection arrangement with the lead rather than assume it. You can take the ready workbooks now. I'll return to you in five minutes with the card status and the available handover option.",
      "chinese": "交接安排先核不假设；讲义现在可取，五分钟内回来报卡状态及交接选项。"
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
  "explanation": "I'm sorry you've had that wait承认具体经历，especially…回应实际影响，不急着说我方很忙。which part is holding…up定位阻碍，specific update代替模糊soon。I'll return in five minutes承诺给信息，不等于卡一定五分钟完成；分取与他人代领须核故事可行安排，不能因同理就自动答应所有方案。",
  "examples": [
    {
      "english": "I'm sorry the wait has disrupted your setup.",
      "chinese": "抱歉等待打乱布置。"
    },
    {
      "english": "Let me find out which part is holding the pack up.",
      "chinese": "查哪部分卡住资料包。"
    },
    {
      "english": "I'll return in five minutes with a specific update.",
      "chinese": "五分钟内回来给具体更新。"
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
  "prompt": "Owen五分钟内承诺什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "All cards definitely finished and delivered"
    },
    {
      "id": "option-2",
      "text": "A specific status and collection-option update"
    },
    {
      "id": "option-3",
      "text": "A refund policy that was never discussed"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Owen承诺回报卡状态及可用交接选项，不是卡必定点完或交付，更没讨论退款。投诉处理中应明确承诺对象，避免用回应时限冒充完成时限。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项目前可立即做？",
  "choices": [
    {
      "id": "option-1",
      "text": "Collect the ready workbooks"
    },
    {
      "id": "option-2",
      "text": "Assume any colleague can collect anything without checking"
    },
    {
      "id": "option-3",
      "text": "Declare the whole pack complete"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "讲义已好且员工明确可现在拿，卡与代领安排仍核。可以部分可用与全包解决不同；未经查证的代领也不能凭顾客提议直接确认。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Owen写投诉回应，承认等近一小时影响布置，说明讲义可先拿、卡仍点、代领需核，五分钟内给具体更新，不以很忙为借口或保证卡五分好。",
  "successCriteria": [
    "经历影响具体",
    "已好待做分开",
    "更新时间非完工保证"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm sorry the wait has disrupted your room setup. The workbooks are ready and you can take them now, but the activity cards are still being counted. I'll check their status and the colleague-collection arrangement with the desk lead. I'll return in five minutes with a specific update, rather than simply say soon or promise the cards will be finished before I have that information.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "顾客不满说别再说很快，你承认影响，给可先拿成果和具体信息更新时间，伙伴追问区分卡何时好。",
  "successCriteria": [
    "不防御争辩",
    "不空泛道歉",
    "承诺范围准确"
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
  "prompt": "新情境：成人作品展标签说两点好，三点仍等影响布展；姓名卡已好，作品说明仍核。写回应可先取姓名卡、十分钟内报说明状态，代领需核，不虚构退费规定。",
  "successCriteria": [
    "延误影响回应",
    "两部分分开",
    "十分钟更新不假完工"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm sorry the delay from two to three has interrupted your exhibition setup. The name cards are ready, so you can collect those now. The work descriptions are still being checked. I'll ask the lead for their status and check any colleague-collection option. I'll return within ten minutes with clear information; that is an update time, not a promise that unchecked descriptions are already complete.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：说我方很忙能代替回应顾客影响吗？五分钟更新是否等于卡五分钟全好？核对不能，也不等于。明天用展签延误练投诉，先经历影响再真实状态与动作。承认困难不必先争谁有理，解决也不靠承诺未知结果；让顾客据具体可用信息安排下一步才有帮助。"
}
```
