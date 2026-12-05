# 协商服务补救方案 · Negotiating a Service Recovery

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-018",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "协商服务补救方案",
  "titleEnglish": "Negotiating a Service Recovery",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "以实际损失的用途比较补救",
    "把提出方案与双方接受分开记录"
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
  "markdown": "虚构工作室的海报安装服务未按约完成。协商内容只属于本故事，不提供索赔权利或法律结论。"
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
      "name": "Mina"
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
      "english": "I'd like to discuss the installation visit. We booked it for Tuesday morning, but the installer arrived after our event had started, so we couldn't use the display as planned.",
      "chinese": "想聊安装。约周二上午，但安装人员在活动开始后到，没能按计划使用展示。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I'm sorry. I can offer another visit next week at no additional installation charge. Would that address the problem?",
      "chinese": "抱歉，可下周再来，不另收安装费。这样能解决吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "It might help with future use, but the event has already passed. Could we separate finishing the installation from reviewing the charge for the missed timing?",
      "chinese": "有助以后，但活动已过。能否把完成安装与复核错过时段的收费分开谈？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes. I can schedule the completion visit and ask the service manager to review the original charge. I can't promise the outcome of that review today.",
      "chinese": "可以。我安排完成安装，并请经理复核原费用，但今天不能承诺结果。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Understood. Please send the proposed visit time first, so I can confirm someone will be there. For the charge review, could you give me a response date and a written reference?",
      "chinese": "明白。先发拟到访时间，我确认有人在。费用复核能给回复日期及书面编号吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "I'll send both details through this thread. We'll record the visit as proposed until you accept it, and the charge review as pending rather than completed.",
      "chinese": "会在这里发两项细节。到访在你同意前记提议，费用复核记待处理而非完成。"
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
  "explanation": "补救协商应区分未来补做与已经错过用途。address the problem问是否回应实际问题，separate…from…把不同处理分开。at no additional charge仅说明补做不另收，不等于原费用全部取消。proposed、accepted、pending、completed表示不同状态。具体请求可包括response date和written reference，便于后续跟进而不是凭口头安慰宣告完成。",
  "examples": [
    {
      "english": "A later visit would help future use, but not the missed event.",
      "chinese": "稍后到访有助未来使用，却补不了错过的活动。"
    },
    {
      "english": "Could we review the original charge separately?",
      "chinese": "能另行复核原费用吗？"
    },
    {
      "english": "The visit is proposed and the review is pending.",
      "chinese": "到访尚属提议，复核仍待处理。"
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
  "prompt": "为什么Mina把两件事分开谈？",
  "choices": [
    {
      "id": "option-1",
      "text": "Finishing later does not undo the missed event timing"
    },
    {
      "id": "option-2",
      "text": "The installation is already fully complete"
    },
    {
      "id": "option-3",
      "text": "The coordinator guarantees every requested outcome"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "下周补做解决未来使用，不能自动恢复已错过的活动用途，因此完成服务与复核原收费是不同问题。对话没有说安装完成或费用结果已保证。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "不另收安装费能推出什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The original charge has been refunded"
    },
    {
      "id": "option-2",
      "text": "The proposed completion visit has no extra installation charge"
    },
    {
      "id": "option-3",
      "text": "Mina has accepted any visit time"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "承诺范围只是不对补做安装另收费，原费仍待经理复核，访问时间也需Mina确认。不能把单项承诺扩为退款与任何时间都接受。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Mina写协商记录，区分补安装与费用复核，说明补做不另收费但时间待同意，复核结果待定，请对方提供日期与编号，不编造已退款或已接受时段。",
  "successCriteria": [
    "两件问题分开",
    "补做条件与未接受",
    "复核待定并有跟进请求"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you for proposing a completion visit without an additional installation charge. Please send the suggested time so I can confirm availability before accepting it. Separately, the original visit missed the event's required timing, so the original charge still needs review. Please provide a response date and written reference for that review. Neither the visit time nor the financial outcome should be recorded as confirmed until the relevant agreement is reached.",
  "minimumWords": 60,
  "maximumWords": 135
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "练习回应一个只能解决部分问题的补救提议，先承认有用部分，再提出独立未解决项和跟进。",
  "successCriteria": [
    "不拒绝一切也不全盘接受",
    "承诺范围准确",
    "状态与下一日期清楚"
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
  "prompt": "新情境：活动直播剪辑晚交，已错过发布日，供应商提下周免费加字幕。你愿讨论字幕，但原交付延迟仍需复核。写条件回应，字幕范围与时间待确认、复核有日期编号，不宣称赔偿权利。",
  "successCriteria": [
    "字幕与错过发布分别讨论",
    "新增工作需范围时间同意",
    "原延迟复核待定"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Adding subtitles could improve future use of the video, but it would not undo the missed publication date. Please send the proposed subtitle scope and completion time before we agree to that work. Separately, could you review the original delivery delay and provide a response date and reference? I understand that offering additional work does not itself confirm the outcome of that review.",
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
  "markdown": "回忆：下周补做是否等于错过活动已被修复？免费补做是否等于原费用退款？核对两个问题都不同。给每个行动标proposed、accepted、pending或completed，说明标记理由。明天换视频服务写协商，保留部分有用方案与独立未解决项；真实权利或争议处理另行核实，本课只训练准确记录提议、承诺范围与结果状态。"
}
```
