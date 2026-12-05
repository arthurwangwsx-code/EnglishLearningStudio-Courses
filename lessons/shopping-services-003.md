# 询问价格与折扣 · Is the Discount for This Item?

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-003",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "询问价格与折扣",
  "titleEnglish": "Is the Discount for This Item?",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "询问价格并核对折扣适用范围",
    "区分原价、减价与最终价"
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
  "markdown": "阅读虚构商店标签。折扣规则仅适用于本题，不描述真实商店政策。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Two labels, two prices\n\nA small bag has a price label of £20. A sign says, '£5 off blue bags today.' The assistant explains that the blue small bag is £15 today, but the black small bag is still £20. Mara likes the black one, so she asks about its price before paying. She does not assume the discount is for every colour.\n\n小包标价20英镑。牌子写今日蓝包减5。店员解释蓝色小包今日15，黑色仍20。Mara喜欢黑色，付款前询问价格，不把折扣当成适用于所有颜色。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "How much is…?询问价格，£5 off表示减五英镑，不是最终只卖五英镑。on sale可表示减价，但需要看适用颜色、时间和商品范围。still £20表示仍是二十，not included in the offer表示不在活动范围。本题20减5等于15，黑包不满足颜色条件，不能把同尺寸当作同折扣。",
  "examples": [
    {
      "english": "How much is the black bag?",
      "chinese": "黑包多少钱？"
    },
    {
      "english": "There is five pounds off the blue one.",
      "chinese": "蓝色那款减五英镑。"
    },
    {
      "english": "Is this colour included in the offer?",
      "chinese": "这个颜色参加优惠吗？"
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
  "prompt": "蓝色小包今日多少钱？",
  "choices": [
    {
      "id": "option-1",
      "text": "£5"
    },
    {
      "id": "option-2",
      "text": "£15"
    },
    {
      "id": "option-3",
      "text": "£20"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "原价20减5得到15；£5 off指减去的金额，不是最终价。题目还明确区分蓝包参与活动、黑包仍20，所以不能全用同一个优惠价。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Mara选黑色时应按什么理解？",
  "choices": [
    {
      "id": "option-1",
      "text": "It is automatically £15"
    },
    {
      "id": "option-2",
      "text": "It is free today"
    },
    {
      "id": "option-3",
      "text": "It is still £20 under this offer"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "店员已说明黑色仍20，活动只限蓝色。相同大小不使黑色也符合颜色条件；实际付款前询问最终价仍是合理核对。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Mara写付款前的两三个问题，询问黑包价格、黑色是否参与减五活动及最终应付金额。不要把蓝色优惠当作黑包已经确定可用的折扣。",
  "successCriteria": [
    "黑色商品明确",
    "询问活动范围",
    "最终价核对"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "How much is this small black bag, please? Is black included in the five-pounds-off offer, or is the offer only for blue bags? Could you confirm the final price?",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用自定虚构数字问原价和优惠适用范围，再口头计算满足条件时的最终价。",
  "successCriteria": [
    "减价与最终价分开",
    "至少一个范围问题",
    "计算与数字一致"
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
  "prompt": "新情境：本子原价8，周六仅绿色减2，蓝色不参加。你要蓝色一本。写向店员的核对，说明看到绿色活动，但想确认蓝色最终价格，不擅自要求优惠。",
  "successCriteria": [
    "绿色活动",
    "蓝色请求确认",
    "原价8与减2范围分开"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I saw the sign for two pounds off green notebooks on Saturday. I'd like one blue notebook instead. Is the blue one still eight pounds? Could you confirm its final price before I pay?",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看标签回答：£5 off是否表示售价五英镑？黑包为什么不减价？核对减五是差额、活动限定蓝色。用一个新数字例子说明原价、减价、最终价。第二天换颜色和日期条件练习提问，检查自己是否把一个优惠的范围扩大到所有商品；看到不明确标签时先询问，而不是用最有利的想象替代确认。"
}
```
