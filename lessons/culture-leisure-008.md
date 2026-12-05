# 邀请别人参与活动 · An Invitation That Leaves a Choice

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "culture-leisure-008",
  "revision": 2,
  "categoryId": "culture-leisure",
  "title": "邀请别人参与活动",
  "titleEnglish": "An Invitation That Leaves a Choice",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "发出包含时间内容的活动邀请",
    "回应犹豫并给替代而不施压"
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
  "markdown": "虚构朋友邀请参加社区拼贴活动。是否参与和是否展示作品均由本人选择。"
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
      "name": "Lena"
    },
    {
      "id": "b",
      "name": "Max"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Would you like to join the collage afternoon with me on Sunday? It starts at two in the community room.",
      "chinese": "周日想一起拼贴吗？两点社区活动室。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Maybe. I haven't tried collage before, and I'm not sure I'd want to show my work to everyone.",
      "chinese": "也许，没做过，不确定愿给所有人看作品。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "You can ask the organiser about observing first. I don't think sharing work is required, but I'll check rather than promise.",
      "chinese": "可问组织者先旁观。我想不必展示，但先查不保证。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "That would help. I can stay until three, though, not for the whole afternoon.",
      "chinese": "有帮助，但只能待到三点。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "I'll ask whether joining for that hour is possible. If not, we could just meet for a walk another day.",
      "chinese": "我问可否只参加那小时，不行另一天散步也可。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Thanks for keeping it flexible. Let me know the details, and I'll decide after that.",
      "chinese": "谢谢灵活，细节告我后再决定。"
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
  "explanation": "Would you like to…?是邀请，Maybe表示考虑不是已同意。not sure I'd want…表达偏好不确定，can stay until three给时间边界。I'll check whether…承认组织规则未知，If not…提供替代而不逼迫。回应邀请可感谢并说明决定条件；朋友的推测不应变成对活动方的保证或替对方报名。",
  "examples": [
    {
      "english": "Would you like to join me on Sunday?",
      "chinese": "周日愿一起吗？"
    },
    {
      "english": "I can stay until three, but not all afternoon.",
      "chinese": "可到三点但非整下午。"
    },
    {
      "english": "I'll check the details, and you can decide then.",
      "chinese": "查细节后你再决定。"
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
  "prompt": "Max目前已经接受邀请了吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, for the whole afternoon"
    },
    {
      "id": "option-2",
      "text": "Not yet; he wants details before deciding"
    },
    {
      "id": "option-3",
      "text": "He has forbidden all future invitations"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Max说Maybe并等观察、展示和时间信息后决定。能待到三点是边界，不是已经同意整下午，更不能把犹豫解释成永久拒绝朋友。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Lena对展示作品要求怎么处理？",
  "choices": [
    {
      "id": "option-1",
      "text": "Guarantees a rule she has not checked"
    },
    {
      "id": "option-2",
      "text": "Checks with the organiser instead of promising"
    },
    {
      "id": "option-3",
      "text": "Publishes Max's work without asking"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Lena有初步印象但明确会查，不把猜测承诺给Max。是否展示属于实际活动条件，未经查证或同意公开作品都不符合这次邀请。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Lena写邀请后消息，包含周日两点、Max只到三点、会查旁观与展示和短时参与，之后由Max决定；若不适合可另约散步，不替他直接报名。",
  "successCriteria": [
    "时间边界",
    "具体三项核实",
    "决定与替代无压力"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The collage afternoon starts at two on Sunday. I know you can stay only until three. I'll ask about observing, whether showing work is required and whether joining for one hour is possible. Once those details are clear, you can decide. If it doesn't suit you, we can meet for a walk another day instead.",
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
  "prompt": "邀请一项虚构活动，听到Maybe后问对方需要什么信息并接受时间限制。",
  "successCriteria": [
    "不把犹豫当接受",
    "边界不谈判施压",
    "替代真实可选"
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
  "prompt": "新情境：你邀朋友周六四点读诗会，他只能到五点且不想朗读。你要查是否可旁听及提前离开，不适合可另约喝茶。写消息，不保证未查的规则。",
  "successCriteria": [
    "四至五点边界",
    "旁听离开需问",
    "喝茶替代与本人决定"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The poetry gathering starts at four on Saturday. I understand you can stay until five and don't want to read aloud. I'll check whether listening only and leaving early are possible before you decide. If the format doesn't suit you, we could have tea together another time. You don't need to accept just because I invited you.",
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
  "markdown": "回忆：Maybe是不是已经报名？不确定展示规则时能否直接保证？核对不是、应问组织者。练习邀请、听限制、查细节、留选择四步。明天换读诗会场景，保留不朗读和提前离开需求；邀请的目的是提供选择，不把友好理解成必须答应，也不让朋友为拒绝提供一整套私人解释。"
}
```
