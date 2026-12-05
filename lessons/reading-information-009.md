# 理解代词所指 · Track What Pronouns Refer To

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-009",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "理解代词所指",
  "titleEnglish": "Track What Pronouns Refer To",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "根据上下文找代词所指",
    "区分it they this的不同范围"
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
  "markdown": "虚构社区活动物品留言。不要总把代词指向最近一个名词，要检查数量与意义。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## The Box and the Message\n\nRosa brought a box of name cards to the welcome desk. She put it under the table so the entrance stayed clear. The cards were arranged by first name. They will be used when visitors arrive, so please don't mix them with the old cards in the drawer. Sam checked the list and noticed that two names were missing. He sent Rosa a message about the problem. This helped her prepare two extra cards before the doors opened. Here, this refers to Sam sending the message, not to the table or a single card.\n\nRosa带一盒姓名卡，把盒放桌下保入口畅通。卡按名字排，访客到时用，勿混抽屉旧卡。Sam查名单发现缺两名并发消息，帮助补两卡。this指发消息这件事，不是桌或单卡。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "代词所指需看前文、单复数与语义：she/her指Rosa，it在put it under…指box，they/them指cards。this可指整个前述行为，如发送消息，而不是一定最近的单个名词。回读时替换成候选对象，看句义是否通，再检查动作执行者。仅按距离选最近名词可能把“它”误配桌子而改变实际放置动作。",
  "examples": [
    {
      "english": "She put it under the table: it means the box.",
      "chinese": "她把它放桌下，it为盒。"
    },
    {
      "english": "They will be used: they means the cards.",
      "chinese": "它们将使用，they为卡。"
    },
    {
      "english": "This helped: sending the message helped.",
      "chinese": "这帮了忙，即发送消息。"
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
  "prompt": "She put it under the table中的it是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The box of name cards"
    },
    {
      "id": "option-2",
      "text": "The welcome desk"
    },
    {
      "id": "option-3",
      "text": "The entrance"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Rosa带来盒子并把盒放桌下，动作和单数一致。不是把桌子放自己下面，也不是搬入口；代词所指要结合物体与动作意义。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "This helped her prepare two extra cards中的this指什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The table alone"
    },
    {
      "id": "option-2",
      "text": "Sam sending a message about the missing names"
    },
    {
      "id": "option-3",
      "text": "The old cards automatically becoming new"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "前句Sam发送问题消息，使Rosa能补卡，this回指整个行为。最近词problem只是消息内容的一部分，不能忽略完整事件与帮助结果的因果联系。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给同伴写不含糊的事件摘要，明确谁带盒、放哪、哪些卡要用、Sam做什么帮助Rosa。可重复名词替代代词，但不能把they指旧卡或把this指桌子。",
  "successCriteria": [
    "所指数量正确",
    "执行者明确",
    "因果事件完整"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Rosa brought a box of name cards and put the box under the table. The new cards are for arriving visitors, not the old ones in the drawer. Sam found two missing names and messaged Rosa. Sending that message helped Rosa prepare two extra cards before opening.",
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
  "prompt": "口头解释it、they、this各指什么，然后不用这些代词再说一遍原事件。",
  "successCriteria": [
    "回指有依据",
    "替换后意义不变",
    "人物不混"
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
  "prompt": "新情境：Lea带一袋工具，把袋放门旁；工具要明天用；Ben发现少锤子发消息，这使她补齐。写清楚摘要，并说明it、they与this可分别指谁或什么。",
  "successCriteria": [
    "工具新事件",
    "袋与工具数一致",
    "整事回指清楚"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Lea brought a bag of tools and put it beside the door. Here, it means the bag. The tools are needed tomorrow, so they must stay together. Ben messaged Lea about a missing hammer. This means his message helped her complete the set, rather than the door itself helping.",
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
  "markdown": "合文回答：it是否总指最近名词？this能否回指整件事？核对不是与可以。明天读一小段圈代词，画箭头回前文，再以完整名词替换检意义。也问they是否与复数一致；数量是线索但不够，动作语义也要通。回指清楚能避免资料读懂单词却把人物、物件和行动关系全串错。"
}
```
