# 安排搬家分工 · A Moving Day With Clear Roles

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-014",
  "revision": 2,
  "categoryId": "home-living",
  "title": "安排搬家分工",
  "titleEnglish": "A Moving Day With Clear Roles",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "明确搬家任务依赖和负责人",
    "及时修正容易误解的时间安排"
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
  "markdown": "Sofia与朋友Leon分配搬家帮助。搬运由合适的人和服务安排，本课不提供搬重物或设备操作指导。"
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
      "name": "Sofia"
    },
    {
      "id": "b",
      "name": "Leon"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Thanks for helping on Saturday. The van arrives at nine, but we can't use the new flat until eleven.",
      "chinese": "谢谢周六帮忙。货车九点到，但新公寓十一点才能使用。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Should I wait at the new building from nine, then?",
      "chinese": "那我九点就去新楼等吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "No, sorry, I wasn't clear. Could you meet me at the old flat at eight thirty to label the boxes? The moving service will handle the heavy furniture.",
      "chinese": "不是，抱歉我没说清。你能八点半到旧公寓帮我给箱子贴标签吗？重家具由搬家服务处理。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes. Who will collect the new keys?",
      "chinese": "可以。谁去领新钥匙？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "I'll collect them at ten thirty. My sister will stay with the van driver while I'm away.",
      "chinese": "我十点半去领。我不在时姐姐会陪着货车司机。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "I'll check the box list, then meet you at the new entrance at eleven. Could you send me the entrance details?",
      "chinese": "我核对箱子清单后，十一点在新入口见你。能把入口信息发我吗？"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Of course. I'll send the details privately tonight. Let's confirm everyone has the same plan tomorrow.",
      "chinese": "当然，今晚私下发给你。明天再确认大家收到的是同一个计划。"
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
  "explanation": "分工需要区分任务时间和可以进入新场地的时间。not until eleven或can't…until eleven表示十一点之前不能进入。Could you…?明确交办，I'll…说明自己负责，while I'm away交代临时覆盖。发现误解时用I wasn't clear修正信息，并重新复述，而不是继续沿用模糊的“九点到”。",
  "examples": [
    {
      "english": "We can't use the flat until eleven.",
      "chinese": "十一点前不能使用公寓。"
    },
    {
      "english": "I'll collect the keys at ten thirty.",
      "chinese": "我十点半去领钥匙。"
    },
    {
      "english": "My sister will stay while I'm away.",
      "chinese": "我不在时姐姐会留下。"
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
  "prompt": "Leon八点半应在哪里做什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Wait at the new entrance"
    },
    {
      "id": "option-2",
      "text": "Label boxes at the old flat"
    },
    {
      "id": "option-3",
      "text": "Collect the keys"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Sofia纠正误会后，安排Leon八点半到旧公寓贴箱子标签。新入口会面是十一点，领取钥匙则由Sofia十点半负责。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Sofia领钥匙时由谁留在货车旁？",
  "choices": [
    {
      "id": "option-1",
      "text": "Her sister"
    },
    {
      "id": "option-2",
      "text": "Leon at the new flat"
    },
    {
      "id": "option-3",
      "text": "No one is assigned"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "对话明确指定姐姐在Sofia外出期间陪货车司机，形成任务覆盖。不能因为Leon也帮忙就把所有空缺都自动交给他。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Sofia写给Leon的确认，按顺序列明八点半旧房任务、十点半领钥匙的负责人和临时覆盖、十一点新入口会面，说明入口信息私下发送。",
  "successCriteria": [
    "时间地点任务准确",
    "领取与覆盖人明确",
    "私发入口并确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please meet me at the old flat at eight thirty to label the boxes. I'll collect the new keys at ten thirty, while my sister stays with the driver. After checking the box list, please meet me at the new entrance at eleven. I'll send the entrance details privately tonight.",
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
  "prompt": "口头组织一份三步骤计划，故意发现一个时间误解后，用澄清句修正并再次确认。",
  "successCriteria": [
    "每步有负责人",
    "区分旧地点和新地点",
    "修正后复述一致安排"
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
  "prompt": "新情境：展览旧场地九点收展，新场地十二点才开放；你十一点取钥匙，Jo留在旧场地交接，Lee十点核对展品清单，十二点新入口见。写清分工，避免把所有人九点派去新场地。",
  "successCriteria": [
    "场地时间约束",
    "Jo和Lee各自任务",
    "十一点钥匙十二点会面"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The old exhibition closes at nine, but we can't enter the new venue until noon. Lee will check the exhibit list at ten. I'll collect the keys at eleven, while Jo handles the handover at the old venue. Let's meet at the new entrance at twelve after those tasks are complete.",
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
  "markdown": "不看对话回答：九点货车到就能进新房吗？谁十点半领钥匙？核对十一点前不能使用、Sofia领钥匙。画三个时间点，分别写下负责人和地点，再口头复述。明天换一个有先后依赖的活动安排，检查是否有人同时被分配到两个地方，是否说明临时覆盖；把模糊的“大家早点到”改成可以实际执行的具体任务。"
}
```
