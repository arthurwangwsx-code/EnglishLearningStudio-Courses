# 预约就诊沟通任务 · An Appointment Request With Communication Support

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "wellbeing-fitness-010",
  "revision": 2,
  "categoryId": "wellbeing-fitness",
  "title": "预约就诊沟通任务",
  "titleEnglish": "An Appointment Request With Communication Support",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "核对虚构医疗预约的日期形式与联络角色",
    "提出语言支持和理解确认问题"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "reading"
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
  "markdown": "模拟预约语言任务，不分诊、不诊断、不推荐就医等待时间。沟通参考[NHS预约问题指南](https://www.nhs.uk/nhs-services/gps/what-to-ask-your-doctor/)，实际服务安排需直接向相应机构确认。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Ask what is confirmed and what is requested\n\nA practice clinic message offers Jo a phone appointment on Wednesday at eleven, not an in-person visit. The clinic plans to call using the contact method already agreed in the simulated booking. Jo would like language support and asks what can be arranged, rather than assume it is already booked. Jo also prepares two questions for the health professional and asks how to check understanding if an unfamiliar word is used. The reception desk can explain appointment logistics, but the exercise does not ask it to diagnose symptoms. Until the clinic responds about language support, the time and phone format are confirmed in the message while the support request remains pending.\n\n模拟诊所提供Jo周三十一点电话预约非到场，按已同意方式来电。Jo请求语言支持，未假定已安排；为医护备两问题，并问不懂词怎么确认。前台负责预约流程而非诊断。当前时间电话形式已确认，语言支持待回复。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/wellbeing-fitness-010.png",
  "alt": "Jo模拟预约表：周三十一点电话由诊所拨已确认；语言支持已请求待回复；两项给医护问题是私人练习笔记。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "phone appointment与in-person visit形式不同，the clinic calls说明主动方。requested language support不等于support arranged，pending reply保留待定。Could you explain that word?和Can I check my understanding?可帮助理解沟通，不是从接待信息推断诊断。prepare questions是个人准备，不要求公开健康详情；本表不含任何真实诊疗或等待规定。",
  "examples": [
    {
      "english": "Is this a phone appointment or an in-person visit?",
      "chinese": "是电话还是到场预约？"
    },
    {
      "english": "Could you explain how language support can be arranged?",
      "chinese": "能说明如何安排语言支持吗？"
    },
    {
      "english": "Can I check that I have understood the word?",
      "chinese": "可以核对我理解这个词了吗？"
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
  "prompt": "哪项仍待回复？",
  "choices": [
    {
      "id": "option-1",
      "text": "Wednesday eleven"
    },
    {
      "id": "option-2",
      "text": "Phone format"
    },
    {
      "id": "option-3",
      "text": "Language support arrangement"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "消息已确认时间与电话，Jo只是提出语言支持请求，还要等机构回复。不能因为其他预约字段确定，就把全部附带请求也当作获同意。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "对不熟悉词，哪种说法有助理解？",
  "choices": [
    {
      "id": "option-1",
      "text": "I must pretend I understand."
    },
    {
      "id": "option-2",
      "text": "Could you explain that word, please?"
    },
    {
      "id": "option-3",
      "text": "Reception must diagnose from the timetable."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "询问词义与复述理解是沟通动作，符合本题准备问题。假装懂会掩盖信息缺口，前台时间表也不能提供诊断，服务角色需分清。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Jo身份回信，复述周三十一电话由诊所来电，请说明语言支持可否安排及状态，准备两问题并会询问不懂词，不把支持写成已经确定或要求前台诊断。",
  "successCriteria": [
    "时点形式角色",
    "支持待确认",
    "理解提问非诊断"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you for confirming Wednesday at eleven as a phone appointment, with the clinic calling through our agreed contact method. Could you explain whether language support can be arranged and confirm its status? I will prepare two questions for the health professional. If I don't understand a word, I would like to ask for an explanation and check my understanding.",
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
  "prompt": "看表模拟预约确认，再礼貌提出语言支持请求和一次不懂词的澄清。",
  "successCriteria": [
    "已确认待定分开",
    "不假装已理解",
    "只用虚构资料"
  ],
  "referenceTurnIds": []
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：法律资料图书馆周四两点视频介绍由工作人员发链接，手语支持已问未确认，服务只是资料导览非法律咨询。写确认和沟通请求，不给真实法律结论。",
  "successCriteria": [
    "周四两点视频链接",
    "支持待定",
    "导览非法律建议"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please confirm Thursday at two for the video introduction, with your staff sending the link. I understand it is a guide to library resources, not legal advice. Could you confirm the status of my sign-language support request? If I don't understand a term, I'd like to ask for an explanation rather than pretend it is clear.",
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
  "markdown": "合上表回答：预约确认是否自动确认语言支持？接待流程能否代替临床判断？核对不是、不能。把时间、形式、联络方与支持状态分别复述。明天换资料导览，用Could you explain练词义澄清；本课不规定真实服务资格或医疗紧急程度，实际健康需求应向合适现实服务说明，语言练习可以一直用合成资料。"
}
```
