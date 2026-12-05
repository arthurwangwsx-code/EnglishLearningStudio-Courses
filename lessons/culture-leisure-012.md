# 比较不同文化活动 · Comparing Different Cultural Experiences

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "culture-leisure-012",
  "revision": 2,
  "categoryId": "culture-leisure",
  "title": "比较不同文化活动",
  "titleEnglish": "Comparing Different Cultural Experiences",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "从参与形式与个人兴趣比较活动",
    "表达取舍并为共同参与留选择"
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
  "markdown": "两项社区文化活动均虚构，讨论形式差别，不做真实场所消费推荐。"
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
      "name": "Hana"
    },
    {
      "id": "b",
      "name": "Victor"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Would you rather attend the storytelling circle or the small exhibition on Saturday? The circle invites people to speak, while the exhibition lets visitors look at their own pace.",
      "chinese": "周六更想故事圈还是小展？故事圈邀说话，展览可按自己节奏看。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I like hearing other people's stories, but I don't want to be expected to tell one myself. Do we know whether listening only is allowed?",
      "chinese": "爱听故事但不想被要求讲，知道可否只听吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Not yet. I'd enjoy the conversation, although the exhibition's quiet pace also appeals to me.",
      "chinese": "还不知。我喜欢交流，不过展览安静节奏也吸引。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "The exhibition may give us more freedom to pause. On the other hand, the circle could offer a shared experience we wouldn't get from looking separately.",
      "chinese": "展览更自由暂停，但故事圈可有各自看展没有的共同体验。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Let's ask about listening first, then choose according to what we both want rather than assume one format is more valuable.",
      "chinese": "先问只听，再按双方意愿选，不假定一种更有价值。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Agreed. If the circle requires everyone to speak, we can choose the exhibition together and leave the circle for another time.",
      "chinese": "同意，若全员需讲就一起看展，故事圈以后再说。"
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
  "explanation": "would rather与while呈现偏好对照，at one's own pace说明自定节奏。appeals to me是吸引我，on the other hand补另一面，could offer保留可能体验。participation format不同于文化价值高低；listening only是否允许需问。共同选择可保留另一选项以后，不必把未选活动说成低价值或对所有人不适合。",
  "examples": [
    {
      "english": "The exhibition lets us move at our own pace.",
      "chinese": "展览让我们按自己节奏看。"
    },
    {
      "english": "On the other hand, the circle offers conversation.",
      "chinese": "另一方面故事圈有交流。"
    },
    {
      "english": "Let's compare the format, not assume one is more valuable.",
      "chinese": "比较形式，不预设哪种更有价值。"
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
  "prompt": "Victor关心故事圈什么条件？",
  "choices": [
    {
      "id": "option-1",
      "text": "Whether listening without telling a story is allowed"
    },
    {
      "id": "option-2",
      "text": "Whether every exhibition is worthless"
    },
    {
      "id": "option-3",
      "text": "Whether Hana dislikes all conversation"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Victor爱听但不想必须讲，因此只听是否可行直接影响选择。对展览价值或Hana所有交流偏好都没有给出那样的负面判断。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "两种体验的取舍是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Self-paced looking versus a shared conversation format"
    },
    {
      "id": "option-2",
      "text": "Guaranteed identical participation"
    },
    {
      "id": "option-3",
      "text": "A proven ranking for every visitor"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "展览可自定节奏，故事圈提供共同交流，是形式取舍而非人人价值排名。是否要求全员讲还未知，因此不能说参与条件完全相同。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替两人写比较，说明展览自由暂停与故事圈交流、Victor不愿必须讲的边界、先核只听条件，若不符选择展览。不把偏好转成文化价值优劣。",
  "successCriteria": [
    "两面形式具体",
    "边界与未知",
    "共同条件选择"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The exhibition offers a quiet, self-paced visit, while the storytelling circle may give us more shared conversation. Victor likes listening but doesn't want to be required to tell a story. We'll ask whether listening only is possible before choosing. If speaking is compulsory, we can visit the exhibition together and try the circle another time, without treating either format as more valuable for everyone.",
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
  "prompt": "比较两个原创活动，用while和on the other hand各一次，并说明一个待问参与条件。",
  "successCriteria": [
    "评价连接具体形式",
    "不对文化排序",
    "双方意愿保留"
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
  "prompt": "新情境：手工课可动手但要跟步骤，开放画室可自画但少指导；你想自由、朋友想帮助。写比较并问画室有无可选指导，别说某形式对所有人更高级。",
  "successCriteria": [
    "步骤与自由取舍",
    "双方需求",
    "可选指导核实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The craft class provides step-by-step guidance, while the open studio gives us more freedom to work independently. I prefer that freedom, but my friend wants some help. On the other hand, the class may feel too structured for me. Let's ask whether optional guidance is available in the studio and choose together, rather than rank one kind of activity as better for everyone.",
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
  "markdown": "不看对话回答：不想必须讲是否等于不想听？比较形式能否直接当价值排名？核对不能。用while列差别，再用on the other hand给另一优点。明天换手工与开放画室，先说双方需要再问条件；暂未选择一种活动不必靠贬低它来解释，具体适配比笼统“更高级”更有依据。"
}
```
