# 表达不确定与求证 · Expressing Uncertainty and Asking for Clarification

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "wellbeing-fitness-017",
  "revision": 2,
  "categoryId": "wellbeing-fitness",
  "title": "表达不确定与求证",
  "titleEnglish": "Expressing Uncertainty and Asking for Clarification",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "区分可能解释与确认判断",
    "为个人健康问题提出专业核实问题"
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
  "markdown": "模拟与合适医护的澄清交流，不提供任何诊断或治疗选项。沟通基础参考[NHS预约问题指南](https://www.nhs.uk/nhs-services/gps/what-to-ask-your-doctor/)。"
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
      "name": "Casey"
    },
    {
      "id": "b",
      "name": "Professional"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "I want to check that I understood our conversation. You said one explanation was possible, not that it had been confirmed. Is that right?",
      "chinese": "想核对理解。你说一种解释可能，不是已确认，对吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes. In this practice conversation, the point is to distinguish a possibility from a conclusion. Please ask whenever a word or next step is unclear.",
      "chinese": "对，这次模拟重点是可能与结论的区别，不清词或下一步可以问。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "A friend read my short message and treated the possible explanation as a definite answer. I don't want to repeat it that way or search for a treatment based on that misunderstanding.",
      "chinese": "朋友看短消息把可能当确定，我不想这样传或据误解找治疗。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Then ask what is known, what remains uncertain and what information or discussion is needed next. We won't invent a diagnosis or instruction inside this language exercise.",
      "chinese": "可问已知、未知与下一步需要什么信息或讨论，练习不编诊断指令。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Could you explain the unfamiliar term in plain language and tell me how to obtain any written information? I would also like to know whom to contact with further questions.",
      "chinese": "能用简单语言解释词，并说如何获取书面信息？后续问题联系谁？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Those are clear communication questions. Before finishing, summarise what you think was said so we can identify any remaining misunderstanding.",
      "chinese": "这些是清晰沟通问题，结束前概括理解以找剩余误解。"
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
  "explanation": "possible、likely、confirmed表达不同确定程度，不应在转述时随意互换。Can I check that I understood…?邀请纠正，in plain language要求易懂解释，what remains uncertain把信息缺口具体化。obtain written information是索取资料，不代表资料能替个人专业交流。复述时可用My understanding is…is that accurate?，不为填空而自行添加诊断或指令。",
  "examples": [
    {
      "english": "Is this a possibility or a confirmed conclusion?",
      "chinese": "这是可能还是已确认结论？"
    },
    {
      "english": "Could you explain the term in plain language?",
      "chinese": "能简单解释这个词吗？"
    },
    {
      "english": "My understanding is that this remains uncertain. Is that accurate?",
      "chinese": "我理解仍未知，这准确吗？"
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
  "prompt": "Casey要纠正什么误解？",
  "choices": [
    {
      "id": "option-1",
      "text": "A possibility being retold as a definite conclusion"
    },
    {
      "id": "option-2",
      "text": "A room being called a platform"
    },
    {
      "id": "option-3",
      "text": "An already supplied treatment dose"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "朋友将可能解释当确定答案，Casey想保留专业对话中的不确定程度。本文没有治疗剂量，不能为选择题补一个看似医学具体的答案。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪类提问符合本练习？",
  "choices": [
    {
      "id": "option-1",
      "text": "Please invent a diagnosis for the missing text."
    },
    {
      "id": "option-2",
      "text": "What is known, what is uncertain and how should I ask further questions?"
    },
    {
      "id": "option-3",
      "text": "May I treat a short social message as confirmed care?"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "询问已知未知、词义、书面信息与联络能改善理解。语言课不需也不能虚构诊疗，社交短消息更不自动成为专业确认结论。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Casey身份写澄清问题，核实可能非确认、问已知未知、简单解释词和书面资料与后续联系人，最后复述请纠正，不写具体诊断治疗。",
  "successCriteria": [
    "确定程度保留",
    "澄清和跟进具体",
    "没有捏造临床内容"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Can I check that the explanation we discussed is possible rather than confirmed? Please explain what is known and what remains uncertain, using plain language for the unfamiliar term. How can I obtain written information, and whom should I contact with further questions? My understanding is that I should not retell a possibility as a definite conclusion. Please correct me if that summary is inaccurate.",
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
  "prompt": "模拟一轮专业沟通澄清，只练词义、确定程度、复述与跟进，不演示治疗方案。",
  "successCriteria": [
    "不假装懂",
    "给对方纠正机会",
    "私人问题找合适现实服务"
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
  "prompt": "新情境：技术支持说文件损坏只是可能，你同伴却说已证实。写澄清，问已知未知、术语简单解释、书面记录与后续，别自行宣布已修复。",
  "successCriteria": [
    "可能与证实分开",
    "术语记录跟进",
    "未修复状态保留"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could I check whether file damage is a possible explanation or a confirmed finding? Please explain what the logs show, what remains uncertain and the unfamiliar term in plain language. How can I get a written summary and contact support with further questions? I want to correct the message that damage was already proved, and I won't describe the issue as repaired before that is verified.",
  "minimumWords": 55,
  "maximumWords": 125
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：possible与confirmed是否能为了简洁互换？听不懂是否应假装懂？核对不能、应澄清。写一个plain language请求，再用My understanding is复述给对方纠正。明天换技术支持场景练习同样能力；真实健康问题应在合适专业交流中确认，不由社交转述或本课虚构对话决定诊断与治疗。"
}
```
