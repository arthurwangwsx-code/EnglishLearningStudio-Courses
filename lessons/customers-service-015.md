# 解决客户误会任务 · Resolve a Misunderstanding About What Is Included

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-015",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "解决客户误会任务",
  "titleEnglish": "Resolve a Misunderstanding About What Is Included",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "共查资料中包含内容并承认歧义来源",
    "提出与实际需要相关的解决下一步"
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
  "markdown": "虚构成人交流工作坊材料包说明，record一词造成误会；仅作服务沟通，不决定真实销售权利。"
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
      "name": "Customer — Leila"
    },
    {
      "id": "s",
      "name": "Staff — Finn"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "The invitation said we'd receive a session record. I expected a video replay, but the email only contains written notes. I missed part of the session and wanted to hear the explanation.",
      "chinese": "邀请说session record，我以为视频回放，邮件只有笔记；漏一段想听讲解。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "I can see how record could suggest a replay. Let me check the invitation and the materials description with you before assuming what was included.",
      "chinese": "理解record易让人想到回放，一起查邀请与材料说明。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "The longer description says written session summary, but the short invitation only says record. I didn't see the longer version when I booked.",
      "chinese": "长说明写书面总结，短邀只写record，报名时没见长版。"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "Thank you for explaining. The package was prepared as written notes, and no video was recorded. I shouldn't promise a replay that doesn't exist. We should also make the short invitation clearer.",
      "chinese": "谢谢解释，包是笔记，未录视频，不能许不存在回放；短邀也应改清。"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "What can help me with the part I missed, then?",
      "chinese": "漏的部分怎么办？"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "If you tell us which explanation you need, I can ask the tutor whether a short clarification is available. I'll update you tomorrow by noon. That is a request to check, not a promise of a new recording.",
      "chinese": "说哪段可问导师有无简短解释，明午前更新；只是询问不保证新录制。"
    },
    {
      "id": "turn-07",
      "roleId": "c",
      "english": "Please ask about the comparison task. A clear explanation of that part would be more useful than simply sending the same notes again.",
      "chinese": "问比较任务，清楚解释比重复同笔记有用。"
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
  "explanation": "I can see how…承认词可能歧义，不责怪顾客没看到长版。prepared as written notes/no video recorded说明现有事实，不凭空许回放。which explanation…?聚焦实际缺口，ask whether clarification is available探索可行帮助。update tomorrow by noon限定信息回复；内容描述改清也是服务改进，但不在本课断言合同或赔付结论。",
  "examples": [
    {
      "english": "I can see how record could suggest a replay.",
      "chinese": "理解record可能让你想到回放。"
    },
    {
      "english": "No video was recorded, so I can't promise an existing replay.",
      "chinese": "未录视频，不能承诺现成回放。"
    },
    {
      "english": "I'll ask about a clarification of the comparison task.",
      "chinese": "会问比较任务可否补解释。"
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
  "prompt": "误会主要从哪里来？",
  "choices": [
    {
      "id": "option-1",
      "text": "The customer was promised a live video in every document"
    },
    {
      "id": "option-2",
      "text": "The short invitation used record while the longer text specified written summary"
    },
    {
      "id": "option-3",
      "text": "The tutor already sent a replay that nobody opened"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "顾客看到短邀record未看长版written summary，词可能引发回放预期。材料没有明确全文件承诺视频，更没录视频或发回放事实，应共查实际措辞。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "员工提出什么有针对性的下一步？",
  "choices": [
    {
      "id": "option-1",
      "text": "Send the same notes repeatedly without asking what was missed"
    },
    {
      "id": "option-2",
      "text": "Promise a recording exists despite no video being made"
    },
    {
      "id": "option-3",
      "text": "Ask about clarification of the missed comparison task and update by tomorrow noon"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "顾客真实需要听懂漏掉比较任务，员工可问导师是否有简短解释并按时更新。重复同笔记没回应缺口，许不存在或未定的新录制则不真实。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Finn的服务总结，承认record歧义，说明包为笔记且未录视频、短邀应清楚，问比较任务可否补解释、明午前更新但非保证新录制；别责备顾客或下法律结论。",
  "successCriteria": [
    "误会来源与事实齐",
    "针对漏内容帮助",
    "更新范围诚实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I understand why the short word record suggested a replay, although the longer description said written summary. The pack contains notes and no video was recorded, so I can't promise a replay. We should clarify the short invitation. I'll ask the tutor whether the comparison task can receive a brief explanation and update you by tomorrow noon. That checks a relevant way to help without promising a new recording or blaming you for the misunderstanding.",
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
  "prompt": "扮顾客与员工完整解决误会，员工要先共查词义和事实，再问真正缺什么帮助，不只纠正定义。",
  "successCriteria": [
    "同理不虚构承诺",
    "实际需要被问",
    "可行下一步具体"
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
  "prompt": "新情境：成人艺术课写materials pack，顾客以为邮寄工具但长说明是数字练习页，未寄工具。写服务回应，承认短语含糊、问其练习需什么，可查本地领取可用性但不保证有工具，明三点前更新。",
  "successCriteria": [
    "短长说明差异",
    "未寄工具不虚称",
    "查选项更新时间"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I can see why materials pack suggested physical tools, while the longer description specified digital practice sheets. No tools were sent, so I shouldn't claim a parcel exists. We should make the short wording clearer. Could you tell me which practice task you need help preparing for? I'll check whether a local collection option is available and update you by three tomorrow, without promising tools before availability is confirmed.",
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
  "markdown": "闭书回答：承认record歧义是否需要假称已有视频？顾客真正想解决什么？核对不需要，想补懂漏掉比较任务。明天用材料包误会做共查、承认、事实、需求、下一步五步，别停在解释定义。服务帮助应对实际学习障碍，不能靠重复原材料或许一个不存在包裹来假装已解决。"
}
```
