# 检查常见语法错误 · Correct Common Errors without Changing Meaning

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "writing-expression-009",
  "revision": 2,
  "categoryId": "writing-expression",
  "title": "检查常见语法错误",
  "titleEnglish": "Correct Common Errors without Changing Meaning",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "检查主语动词冠词和时间搭配",
    "修订后核事实没有被改写"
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
  "markdown": "阅读有意保留错误的虚构草稿，再看修订。错误句不是可照用范文，任务是解释为什么改。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A Draft and a Careful Edit\n\nDraft with deliberate errors: 'Yesterday I go to a small art class. My friend bring two pencil. We is new members. I enjoy the session, but I don't knows the next date.'\nEdited message: 'Yesterday I went to a small art class. My friend brought two pencils. We are new members. I enjoyed the session, but I don't know the next date.'\nThe editor keeps the same event and uncertainty. Past verbs describe yesterday's class, while don't know describes the writer's current lack of information. Two requires a plural noun. An edit should improve the language without inventing the next date or changing who brought the pencils.\n\n故意错误草稿含go/bring/two pencil/we is/don't knows，修成went/brought/pencils/we are/don't know。过去动作与当前不知日期不同，改语言不编日期不换带笔者。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/writing-expression-009.png",
  "alt": "刻意草稿错误对照：yesterday go改went，two pencil改pencils，we is改are，don't knows改know；修形式保留事实。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "校订可分两遍：先核信息是否完整与一致，再看时态、主谓、数量冠词、否定结构。yesterday动作过去式，但现在仍不知道日期可don't know，不需把全段每个词都改过去。don't后用原形，two要求pencils复数。修订不是重新编故事，不能顺手填未知日期或把朋友带物改成自己带；解释修改帮助下次独立检查。",
  "examples": [
    {
      "english": "Yesterday I went to a class.",
      "chinese": "昨天去一堂课。"
    },
    {
      "english": "My friend brought two pencils.",
      "chinese": "朋友带两铅笔。"
    },
    {
      "english": "I don't know the next date.",
      "chinese": "现在不知下次日期。"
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
  "prompt": "为什么don't knows应改don't know？",
  "choices": [
    {
      "id": "option-1",
      "text": "Don't is followed by the base verb here"
    },
    {
      "id": "option-2",
      "text": "Every English verb must end in s"
    },
    {
      "id": "option-3",
      "text": "Know cannot describe a current state"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "don't已承担否定助动词功能，后用know原形，不能再加-s。know可表当前状态，所以不需因前文昨天活动就改成不知道的过去而改变时间意义。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪种修订应避免？",
  "choices": [
    {
      "id": "option-1",
      "text": "Adding s to pencils after two"
    },
    {
      "id": "option-2",
      "text": "Changing we is to we are"
    },
    {
      "id": "option-3",
      "text": "Inventing the next date because the draft doesn't know it"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "未知日期应保未知或提问，不能为消息完整自编事实。另两项是根据现有主语数量修形式，不改变事件；修辞与事实修改需区分。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "把错误草稿改写成可发消息，保昨天上课、朋友带两铅笔、新成员、喜欢活动与当前不知下次日期。再加一个询问，不编日期。改完自己解释两处修订。",
  "successCriteria": [
    "常见错误修正",
    "事实角色不变",
    "未知用问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Yesterday I went to a small art class. My friend brought two pencils, and we are new members of the group. I enjoyed the session, but I don't know the next date. Could you tell me when we meet again? I'll add it to my calendar after you confirm.",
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
  "prompt": "先口头解释两处错误，再录修订消息。听是否因改语法而把人物、数量或未知状态改了。",
  "successCriteria": [
    "能解释修改",
    "事实保留",
    "问题自然"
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
  "prompt": "新情境草稿：Last Sunday we visit a garden. My neighbour bring three seed. She don't know the next meeting. 写正确消息，保过去访问与她现在不知日期，补问但不造答案。",
  "successCriteria": [
    "visited brought正确",
    "three seeds与doesn't know",
    "原事实不改"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Last Sunday we visited a garden. My neighbour brought three seeds, and we enjoyed talking with the group. She doesn't know the date of the next meeting yet. Could you send it to us when it is confirmed? We'll check the information before adding a new visit to our plans.",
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
  "markdown": "不看表回答：two后pencil怎样写？过去故事里现在仍不知道是否也必须写过去？核对pencils与不必。明天自写五句后按信息、时态、主谓、数量、否定五步改，再说每一修改的理由。也问我是否无意换了人物或填未知事实；好修订保留原意并提高可读性，不是为了全句同形而改变真实时间关系。"
}
```
