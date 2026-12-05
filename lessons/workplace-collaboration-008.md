# 礼貌打断与追问 · Interrupting Politely to Clarify

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "workplace-collaboration-008",
  "revision": 2,
  "categoryId": "workplace-collaboration",
  "title": "礼貌打断与追问",
  "titleEnglish": "Interrupting Politely to Clarify",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "在需要理解时简短礼貌打断",
    "核实词义后交还话轮"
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
  "markdown": "虚构同事讨论新预约表试行，练习澄清而不抢走整个话题。"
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
      "name": "Manager"
    },
    {
      "id": "b",
      "name": "Eden"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "We'll try the new room-booking form with the first batch, then collect comments before using it more widely.",
      "chinese": "先第一批试新房间预约表，收意见再广用。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Sorry to interrupt. When you say 'the first batch', do you mean the three teams on this floor or all the offices?",
      "chinese": "抱歉打断，第一批指本层三组还是所有办公室？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "The three teams on this floor only. I should have made that clearer.",
      "chinese": "仅本层三组，应说清。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Thanks. And just to check, are comments due on Friday, or does the trial begin on Friday?",
      "chinese": "谢谢，再核周五是交意见还是试行开始？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "The trial starts Monday, and comments are due Friday afternoon. The dates will be in the message after this meeting.",
      "chinese": "周一开始，周五下午交意见，会后消息有日期。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Understood: three teams, Monday start, Friday feedback. Please go on; I just needed those details to follow the plan.",
      "chinese": "明白，三组周一开始周五反馈，请继续，只需这些细节理解计划。"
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
  "explanation": "Sorry to interrupt简短取得话轮，When you say…do you mean…?核术语指代，just to check引关键确认。start与due是开始和截止，不同事件。结束可用Thanks, please go on把话轮交回，不把一次澄清变成另起长话题。复述三要点可让说话者及时纠正，同时保持会议推进。",
  "examples": [
    {
      "english": "Sorry to interrupt—could I check what you mean by the first batch?",
      "chinese": "抱歉打断，可核第一批含义吗？"
    },
    {
      "english": "Is Friday the start or the feedback deadline?",
      "chinese": "周五是开始还是反馈截止？"
    },
    {
      "english": "Thanks, please go on.",
      "chinese": "谢谢，请继续。"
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
  "prompt": "first batch实际指什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "All offices everywhere"
    },
    {
      "id": "option-2",
      "text": "The three teams on this floor"
    },
    {
      "id": "option-3",
      "text": "Only Eden's family"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "经理澄清仅本层三组，原词第一批本身未提供全部范围。Eden通过选项式问题核实，不能把其问句中的所有办公室当成最终确认。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "周五下午是什么事件？",
  "choices": [
    {
      "id": "option-1",
      "text": "Feedback due"
    },
    {
      "id": "option-2",
      "text": "Trial starts"
    },
    {
      "id": "option-3",
      "text": "Every form is already approved"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "试行周一开始，意见周五下午到期。日期需连事件，不只是记Friday；试用与收反馈也没有自动表示已经广泛采用或最终批准。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Eden可以使用的打断、澄清、复述及交回话轮，核第一批三组、周一开始周五下午意见，别写成周五才开始，也不趁机换话题。",
  "successCriteria": [
    "礼貌简短打断",
    "范围日期事件准确",
    "交回话轮"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Sorry to interrupt. Could I check that the first batch means the three teams on this floor? And is Friday afternoon the feedback deadline rather than the start? So we begin Monday and send comments Friday. Thank you, that is clear. Please go on with the rest of the plan.",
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
  "prompt": "演练一次简短澄清，最多问两个相关问题，再复述并交回话轮。",
  "successCriteria": [
    "问题与当前话题相关",
    "不把问句选项当答案",
    "确认后让对方继续"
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
  "prompt": "新情境：志愿说明会说“早组下周交”，你不清是两位布置员还是全队、下周一开始还是交清单。拟礼貌打断与澄清，未给答案就不要自行替负责人确认。",
  "successCriteria": [
    "范围问题",
    "开始截止问题",
    "等答案再复述交回"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Sorry to interrupt. When you say the early group, do you mean the two setup volunteers or the whole team? Could I also check whether next Monday is the start date or the deadline for the list? I'll wait for those details, then summarise them. Thank you; please continue once that is clear.",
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
  "markdown": "不看对话回答：Eden提出all offices就是确认全部吗？due Friday与starts Friday相同吗？核对问句选项非答案、事件不同。练Sorry to interrupt、just to check和please go on三步。明天换志愿说明情境，未知答案就保留提问，不替对方编确认；礼貌澄清能帮助理解，不必变成抢走整场会议。"
}
```
