# 听懂非诊疗预约说明 · Understanding a Non-Clinical Appointment

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "wellbeing-fitness-007",
  "revision": 2,
  "categoryId": "wellbeing-fitness",
  "title": "听懂非诊疗预约说明",
  "titleEnglish": "Understanding a Non-Clinical Appointment",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "核对普通支持服务的形式与范围",
    "询问准备内容及隐私处理"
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
  "markdown": "虚构社区资源介绍预约，不是诊疗、分诊或心理治疗。服务规则仅在本故事内成立。"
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
      "name": "Coordinator"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "I received an appointment message for a wellbeing information session. Could you explain what happens during it?",
      "chinese": "收到健康资源说明预约消息，能讲内容吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "It's a twenty-minute phone conversation about community activities and support contacts. It doesn't assess symptoms or provide treatment.",
      "chinese": "二十分钟电话，介绍活动和支持联系，不评症状或治疗。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Thank you. Do I need to prepare personal medical details? I'd prefer to keep those for an appropriate health professional.",
      "chinese": "需准备个人医疗详情吗？想留给合适医护讨论。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "For this information session, you can simply list the services you want to ask about. Please ask us how any information is recorded before sharing details you're unsure about.",
      "chinese": "本说明可只列想问服务，分享不确定详情前可问记录方式。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "The message says Friday at ten. Is that the time you will call me, or the time I should call you?",
      "chinese": "消息周五十点，是你来电还是我拨？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "We will call at ten using the agreed contact method. I'll send a confirmation of that arrangement and explain what to do if the call doesn't arrive.",
      "chinese": "会按同意方式十点打来，发确认并说明未接到如何联系。"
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
  "explanation": "information session与clinical assessment范围不同，doesn't assess说明限制。phone conversation是形式，twenty minutes是时长，Friday at ten是开始点。will call me与I should call you区分谁主动联络。before sharing questions about recording让人先了解资料处理，不根据wellbeing标签假定任何健康信息都必须披露。",
  "examples": [
    {
      "english": "Is this information support or a clinical assessment?",
      "chinese": "这是信息支持还是临床评估？"
    },
    {
      "english": "Will you call me, or should I call you?",
      "chinese": "你来电还是我拨？"
    },
    {
      "english": "How will information from the session be recorded?",
      "chinese": "说明会信息如何记录？"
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
  "prompt": "这次服务明确不提供什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Community activity information"
    },
    {
      "id": "option-2",
      "text": "Treatment or symptom assessment"
    },
    {
      "id": "option-3",
      "text": "A phone appointment"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "协调员清楚说不评症状或治疗，范围是社区资源信息。电话是提供形式，活动是主题，不能因wellbeing一词就增加临床内容。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "谁负责周五十点发起联系？",
  "choices": [
    {
      "id": "option-1",
      "text": "The coordinator's service"
    },
    {
      "id": "option-2",
      "text": "Tessa must guess a number"
    },
    {
      "id": "option-3",
      "text": "Any unrelated organisation"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "协调员明确we will call，并会确认同意联络方式。消息只有时间时Tessa先问清角色，没有自行猜号码或联系其他机构。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Tessa回复确认，包含周五十点二十分钟电话由服务方打来、只介绍资源不诊疗、准备问题列表，并询问记录与未接来电的跟进，不上传真实健康细节。",
  "successCriteria": [
    "形式时长联系方向",
    "服务范围",
    "记录及未联系问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please confirm the Friday ten o'clock information call, lasting twenty minutes, which your service will make using our agreed contact method. I understand it covers community resources, not diagnosis or treatment. I'll prepare a list of service questions. Please explain how notes are recorded and what I should do if the call doesn't arrive.",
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
  "prompt": "听一条合成预约消息后问三件事：内容范围、谁来电、未联系怎样跟进。",
  "successCriteria": [
    "不把介绍当诊疗",
    "角色明确",
    "分享前理解记录"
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
  "prompt": "新情境：周二三点十五分钟就业资源电话由你拨服务台，不是职业资格评估。写确认，准备资源问题，询问记录方式与联络失败后的下一步，不套用健康诊疗内容。",
  "successCriteria": [
    "周二三点十五分且自己拨",
    "资源非资格评估",
    "记录和失败跟进"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please confirm Tuesday at three for a fifteen-minute employment-resource conversation. I understand I should call your desk, and that this is information support rather than a qualification assessment. I'll bring questions about available resources. Could you explain how notes are recorded and what to do if I cannot reach the service at that time?",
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
  "markdown": "不看对话回答：wellbeing信息说明一定是诊疗吗？写十点就清楚谁来电了吗？核对不是、需要问联系方向。把时间、时长、形式、范围、记录分五项确认。明天换就业资源预约，保留问题但改变服务主题；未知隐私安排先询问，不因名称看起来专业就假定必须交出所有个人资料。"
}
```
