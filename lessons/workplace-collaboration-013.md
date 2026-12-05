# 说明优先级冲突 · Explaining a Priority Conflict

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "workplace-collaboration-013",
  "revision": 2,
  "categoryId": "workplace-collaboration",
  "title": "说明优先级冲突",
  "titleEnglish": "Explaining a Priority Conflict",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "清楚说明时间与任务冲突",
    "向有决定权的人提出取舍选项"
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
  "markdown": "虚构团队同一人收到两项工作，练习协商而不虚假承诺同时完成。"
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
      "name": "Ari"
    },
    {
      "id": "b",
      "name": "Lead"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Could we check priorities for this afternoon? The visitor-list check and the customer call are both scheduled from two to three, and I'm named for both.",
      "chinese": "可核下午优先级吗？访客表核对与客户电话均两至三且都指定我。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Thanks for flagging it. What is the impact if either moves?",
      "chinese": "谢谢指出，任一个改有什么影响？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "The call is already agreed with the customer. The list is needed for the four o'clock preparation meeting. I could check it from three to four if the required source arrives before then.",
      "chinese": "电话与客户已约，表四点准备会用；若原资料先到，可三至四核。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Is that a proposal or have the other people accepted the change?",
      "chinese": "这是提议还是其他人接受了？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "A proposal. I'd like you to decide whether to move the list check, ask another reviewer or discuss changing the call. I can't honestly promise both at two.",
      "chinese": "提议，请你决定改核表、另找人或谈改电话，不能真承诺两点两件。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Understood. I'll check the input and reviewer options, then confirm one plan to the people affected rather than leave you with two conflicting promises.",
      "chinese": "明白，我查输入和其他人，再统一确认，不留两冲突承诺。"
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
  "explanation": "both scheduled from…to…说明具体重叠，named for both点本人资源冲突。could…if…给条件方案，needed for four说明下游需求，不等于已定三至四可做。flag a conflict是及早指出，rather than promise both避免双承诺。优先级决策需要有权限者结合影响确认，不是让个人默默选择并假装两项都按原时点完成。",
  "examples": [
    {
      "english": "I'm scheduled for two tasks in the same hour.",
      "chinese": "同一小时安排两任务。"
    },
    {
      "english": "I could check the list afterwards if the input is ready.",
      "chinese": "若输入就绪可之后核表。"
    },
    {
      "english": "Could you confirm which plan takes priority?",
      "chinese": "能确认哪方案优先吗？"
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
  "prompt": "Ari提出的三至四核表受什么条件限制？",
  "choices": [
    {
      "id": "option-1",
      "text": "Required source information arriving in time"
    },
    {
      "id": "option-2",
      "text": "The customer call never existing"
    },
    {
      "id": "option-3",
      "text": "Everyone already accepting without discussion"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Ari明确if输入先到才可三至四核，这是条件方案。电话仍存在且已约，其他人未同意移动，不能省条件写成确定计划。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么不直接答应两项两点都做？",
  "choices": [
    {
      "id": "option-1",
      "text": "The same person is booked for overlapping work"
    },
    {
      "id": "option-2",
      "text": "Every task has no deadline"
    },
    {
      "id": "option-3",
      "text": "Ari has already hired another reviewer"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "两任务同一人同一小时，存在实际冲突，不能靠口头都答应消除。材料有四点使用期限，也没有已找替代核对人，需负责人作取舍。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Ari写优先级请求，列两至三冲突、客户电话已约、表四点要、三至四核表的输入条件，给三选项请负责人确认，不把提议写成大家已同意。",
  "successCriteria": [
    "重叠与影响具体",
    "条件方案",
    "决定权与状态清楚"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm named for both the two-to-three customer call and the visitor-list check. The call is agreed, and the list is needed for the four o'clock meeting. I could check it from three to four if the source information arrives in time. Please decide whether to move that check, find another reviewer or discuss the call timing. These are options, not accepted changes; I can't promise both tasks in the same hour.",
  "minimumWords": 55,
  "maximumWords": 125
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "模拟资源冲突，用事实、影响、选项、决定请求四步说明，避免无条件双承诺。",
  "successCriteria": [
    "时间重叠可见",
    "选项有条件",
    "相关人确认后再通知"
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
  "prompt": "新情境：志愿者两点同时需带访客与布置展台，三点开场；可另一人带访客或延后非关键布置但需负责人决定。写冲突与两方案，不自行保证能同时完成。",
  "successCriteria": [
    "两点重叠三点约束",
    "代带或后移非关键",
    "负责人确认非已同意"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "At two, I'm assigned both to guide visitors and set up the display, with opening at three. I can't complete both at the same time. Could the event lead decide whether another volunteer can guide the visitors or whether non-essential setup can move later? We should check the opening requirements and confirm the chosen arrangement with everyone affected rather than assume either proposal is already agreed.",
  "minimumWords": 50,
  "maximumWords": 120
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：两点答应两项能消除重叠吗？三至四提议是否无条件已接受？核对不能、输入与他人确认仍需。画两任务时间条，写各自下游影响，再提一个决定问题。明天换志愿资源冲突，区分能否执行与愿不愿帮忙；清楚报告取舍比为了显得配合而承诺不可能的同时完成更负责。"
}
```
