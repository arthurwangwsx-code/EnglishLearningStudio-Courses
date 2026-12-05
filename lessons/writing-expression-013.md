# 改写重复与含糊表达 · Replace Repetition and Vague References

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "writing-expression-013",
  "revision": 2,
  "categoryId": "writing-expression",
  "title": "改写重复与含糊表达",
  "titleEnglish": "Replace Repetition and Vague References",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "用具体名词动词修订含糊表达",
    "在减少重复时保持所指清楚"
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
  "markdown": "阅读虚构同事修改活动通知的记录。不是所有重复都要删，关键信息可明确重述。"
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
      "name": "Writer — Sol"
    },
    {
      "id": "b",
      "name": "Editor — Mae"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "My draft says: 'Please send the thing to them soon. It is important because the important thing needs it.' I can see it is vague, but I don't want the message to become long.",
      "chinese": "草稿thing/them/soon重复含糊，想清楚不长。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Start by naming the object, receiver and time. What exactly should be sent, to whom and by when? Clear nouns may add a few words but save a second message.",
      "chinese": "先具体对象接收者截止，名词多几字省追问。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "I mean the revised seating plan. It should go to the event volunteers by Thursday at noon, so they can arrange twenty chairs before Friday's workshop.",
      "chinese": "修订座位图周四中午给志愿者，周五活动前排二十椅。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Then write that. You can use they after you name the volunteers, but don't put two possible groups before the pronoun if it would confuse the reader.",
      "chinese": "就写；点名后可they，别两组前置难分。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "So I should remove empty repetition, not every repeated key term. The seating plan may need its full name again in the final request.",
      "chinese": "删空重复非所有关键词，末请求可重复图名。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Exactly. A shorter message is useful only if its action and references stay clear. Read it once from the receiver's point of view before sending.",
      "chinese": "短前提行动所指清楚，发前换读者看。"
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
  "explanation": "thing/it/them/soon在缺前文时信息不足，改成revised seating plan、event volunteers、by Thursday noon能行动。删重复important不等于删所有名词，关键术语重复可防含糊。代词需清楚先行对象，尤其两个复数组同现后they可能歧义。修订应问谁做什么何时为何，优先意义，再追求简洁，不把句子削成电报式谜语。",
  "examples": [
    {
      "english": "Send the revised seating plan to the volunteers by Thursday noon.",
      "chinese": "周四中午前发修订座位图给志愿者。"
    },
    {
      "english": "They need it to arrange twenty chairs.",
      "chinese": "他们用它排二十椅。"
    },
    {
      "english": "Repeat the key term if the pronoun would be unclear.",
      "chinese": "代词不清时重复术语。"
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
  "prompt": "哪个修订最清楚？",
  "choices": [
    {
      "id": "option-1",
      "text": "Send it to them soon for the thing"
    },
    {
      "id": "option-2",
      "text": "Send the revised seating plan to the event volunteers by Thursday noon"
    },
    {
      "id": "option-3",
      "text": "Important importance is very important"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "明确对象接收者和截止，能执行。删到只剩it/them/soon仍需读者猜，形容重要的重复也不能替代实际请求信息。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "是否必须删每个重复名词？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, any repeated noun is always wrong"
    },
    {
      "id": "option-2",
      "text": "Yes, replace every noun with it"
    },
    {
      "id": "option-3",
      "text": "No, repeating a key term can prevent ambiguity"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "有时明确重复座位图比代词更清楚，尤其多对象同现。目标是去空泛重复并保意义，不是机械统计重复词或把所有名词改it。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "将含糊草稿重写为给同事的具体请求，含修订座位图、志愿者、周四中午、周五前二十椅用途。可以用清楚代词，但不能牺牲对象或截止只求短。",
  "successCriteria": [
    "动作对象接收者齐",
    "具体截止用途",
    "代词清楚"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please send the revised seating plan to the event volunteers by Thursday at noon. They need the plan to arrange twenty chairs before Friday's workshop. Use the revised version rather than the earlier layout in the folder. If any part of the seating plan is unclear, please ask before forwarding it so the volunteers receive a usable instruction.",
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
  "prompt": "先口述含糊请求，再用谁、什么、何时、用途四问补清，录前后比较所需追问。",
  "successCriteria": [
    "修订意义明确",
    "重复有判断",
    "代词可识别"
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
  "prompt": "新情境草稿“Bring the stuff there later; they need it”。已知是三副练习耳机、周二九点B室、十二人培训主持人收。写具体消息，保数量对象不自行增加地点。",
  "successCriteria": [
    "新物件三副",
    "时间地点明确",
    "接收者用途"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please bring three practice headsets to Room B by nine on Tuesday. The host of the twelve-person training session will collect them there before the activity begins. Label the headsets as practice equipment so they are not mixed with visitors' own devices. This version names the objects, destination, deadline and receiver instead of relying on stuff, there and later.",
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
  "markdown": "合记录回答：删词越多一定越清楚吗？关键名词重复有时能防什么？核对不一定与歧义。明天给新请求圈thing/it/they/soon，逐项问读者是否知道所指和时间，再补必要名词。也问是否空泛强调important而不说行动；用具体对象和期限替代。修订的完成是接收者少猜且能做，不是单看字数减少。"
}
```
