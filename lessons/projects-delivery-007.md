# 确认需求变更 · Confirm a Requested Change Before Editing

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-007",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "确认需求变更",
  "titleEnglish": "Confirm a Requested Change Before Editing",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "明确新请求改变了哪部分需求",
    "区分接收变更请求与确认可按原计划交付"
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
  "markdown": "虚构成人活动传单由单语改双语的项目沟通。"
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
      "id": "r",
      "name": "Requester — Tia"
    },
    {
      "id": "p",
      "name": "Project worker — Ken"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "r",
      "english": "Could we add a second language to the adult art-event flyer? The first version only has English, but some guests would find a bilingual version easier to use.",
      "chinese": "传单加第二语言可吗？现英文，有访客双语更好用。"
    },
    {
      "id": "turn-02",
      "roleId": "p",
      "english": "Let me check the change. Do you want both languages on the same page, or two separate versions? That affects the space and layout.",
      "chinese": "核改动：同页双语或两版？影响空间排版。"
    },
    {
      "id": "turn-03",
      "roleId": "r",
      "english": "Both on one page, please. Keep the event date, venue and contact details unchanged.",
      "chinese": "同页，日期地点联系不变。"
    },
    {
      "id": "turn-04",
      "roleId": "p",
      "english": "Understood. The change is a bilingual page, with those facts unchanged. Who will provide and check the second-language text?",
      "chinese": "明白双语同页事实不变，谁供并核第二语言？"
    },
    {
      "id": "turn-05",
      "roleId": "r",
      "english": "Mina can provide it tomorrow. We still need to agree who checks it.",
      "chinese": "Mina明天供，谁核未定。"
    },
    {
      "id": "turn-06",
      "roleId": "p",
      "english": "I'll record the request and assess layout after the text arrives. I can't confirm the original delivery time until we know the text length and checking arrangement.",
      "chinese": "记请求，文本到再估排版，长度核查安排未明不能确认原交期。"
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
  "explanation": "Do you want A or B?澄清变更形态，keep…unchanged保留原事实。record the request只是接收，不等于已确认实现时间。Who will provide and check…?分别问输入与质量责任，until we know…说明评估还缺信息。确认需求可减少返工，不必把所有变化都当成无需时间资源的随手编辑。",
  "examples": [
    {
      "english": "Do you want one bilingual page or two separate versions?",
      "chinese": "同页双语还是分两版？"
    },
    {
      "english": "Please keep the date and venue unchanged.",
      "chinese": "日期地点请不变。"
    },
    {
      "english": "I'll assess the impact before confirming the delivery time.",
      "chinese": "确认交期前评估影响。"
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
  "prompt": "已明确的变更是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Two separate versions with new event dates"
    },
    {
      "id": "option-2",
      "text": "One bilingual page, with date, venue and contacts unchanged"
    },
    {
      "id": "option-3",
      "text": "A cancellation of the whole event"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Tia选择同页双语并保留三类事实，不是两版或改日期，更没取消活动。变更摘要需记新范围和没变部分，避免听到加语言就扩成任意重设计。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么还不能确认原交期？",
  "choices": [
    {
      "id": "option-1",
      "text": "The worker refuses all changes"
    },
    {
      "id": "option-2",
      "text": "The new text length and checking arrangement are not yet known"
    },
    {
      "id": "option-3",
      "text": "The second language is already fully checked"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "文本明天由Mina供但核者未定，长度与核查影响排版和时间。不能从记录请求推出交期不受影响，也不能把尚未有的输入说成已经完整检查。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Ken写变更确认，说明同页双语、事实不变，Mina明供核者待定，文本到评布局长度影响后再确认交期。不把收到请求写成已按原时间保证完成。",
  "successCriteria": [
    "新旧范围明确",
    "供稿核查不同",
    "评估后确认时间"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I understand the request is for one bilingual page, with the event date, venue and contacts unchanged. Mina will provide the second-language text tomorrow, but the checker still needs to be agreed. I'll assess the text length and layout impact when it arrives. This records the change request; it doesn't yet confirm that the original delivery time can stay the same.",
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
  "prompt": "伙伴临时说多加一种语言很简单，你澄清同页还是分版、谁供谁核，再说会评估而不立刻保证交期。",
  "successCriteria": [
    "问题针对影响",
    "请求与承诺分开",
    "不过度拒绝"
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
  "prompt": "新情境：成人课程简介想加音频说明，需确认每课一段还是合集一段，原文本日期不变，Jo周四供录稿、谁核待定。写接收变更与影响评估消息，不承诺已录好。",
  "successCriteria": [
    "音频范围需澄清",
    "Jo稿核者待定",
    "原日期事实与交期分开"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you confirm whether you want one audio introduction per course or one for the whole collection? The written dates will remain unchanged. Jo can provide a script on Thursday, but we still need to agree who checks it. I'll assess the scope and production time after those points are clear. Recording the request doesn't mean the audio is already made or the delivery impact is confirmed.",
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
  "markdown": "闭书回答：收到加双语请求是否等于承诺原交期？供文字的人是否自动是核文字的人？核对不等，也不自动。明天用音频说明变更先澄清范围，再输入责任与评估。变更确认不是一味拒新需求，也不是说好就忽略影响，应让双方知道哪些确定、哪些还需信息才能安排。"
}
```
