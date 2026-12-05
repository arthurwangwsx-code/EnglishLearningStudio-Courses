# 策划聚餐综合挑战 · A Group Meal With a Contingency

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-020",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "策划聚餐综合挑战",
  "titleEnglish": "A Group Meal With a Contingency",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "illustrated",
  "objectives": [
    "综合预算、时间和来宾条件制定方案",
    "识别总费用缺项并安排确认与退路"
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
  "markdown": "你安排四人虚构聚餐，预算80英镑。金额与服务安排仅为本题数据；任何未列费用都应提问，不推断现实餐厅通用规则。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## The plan is conditional until details are checked\n\nFour colleagues want dinner on Friday, with a total budget of £80 for the group. One colleague needs to leave by eight, and another does not eat meat or fish. They compare three set-menu options. Cedar offers four meals and water for £72, with a six o'clock table; the vegetable option's ingredients still need checking. Birch offers a later table at seven and lists food at £68, but drinks and any additional charges are not included in that figure. Willow lists a known group total of £84, above the agreed budget. The organiser provisionally prefers Cedar because its listed total fits and the earlier table gives more time. However, she will confirm the ingredients, ask whether £72 is the complete payable total, and check the expected meal timing before booking. If Cedar cannot meet the stated needs, she will discuss a simpler alternative with the group rather than exceed the budget or quietly assume a guest can change their plans. A request for a quiet table will be recorded separately from any confirmed booking condition.\n\n四位同事周五聚餐总预算80，一位八点前离开，一位不吃肉鱼。Cedar四餐加水72，六点有桌，但蔬菜选项成分待查；Birch七点桌，食物68，饮品及其他费用未含；Willow已知总计84超预算。组织者暂偏Cedar，但订前核实成分、72是否完整应付总额和用餐时间。若不符合就与全组谈更简单替代，不暗自超预算或假设某人能改变安排。安静桌请求与已确认条件另列。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/food-dining-020.png",
  "alt": "四人聚餐比较：Cedar六点、餐水72但成分及完整总额待确认；Birch七点、仅餐68另查饮品及费用；Willow六点已知84高于80预算。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "综合方案用provisionally prefer表达暂定，provided that引出成立条件，otherwise引出备选。listed amount不一定是complete payable total，要核对费用包含范围。needs to leave by eight是来宾明确条件，不能改成可以延后；request与confirmed condition也要分开。汇报应同时列推荐理由、待确认信息、负责人和失败时的退路。",
  "examples": [
    {
      "english": "We provisionally prefer Cedar, provided the details are confirmed.",
      "chinese": "若细节确认，我们暂时偏好Cedar。"
    },
    {
      "english": "Does that amount include all payable charges?",
      "chinese": "这个金额包括全部应付费用吗？"
    },
    {
      "english": "Otherwise, we'll agree on a simpler alternative.",
      "chinese": "否则我们会商定更简单的替代方案。"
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
  "prompt": "为什么不能直接说Birch总费用最低？",
  "choices": [
    {
      "id": "option-1",
      "text": "Its food figure excludes drinks and possible additional charges"
    },
    {
      "id": "option-2",
      "text": "Its listed food price is already £84"
    },
    {
      "id": "option-3",
      "text": "The group has unlimited funds"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Birch的68仅指食物，饮品与额外费用范围未知，不能与完整总额直接比较。材料也没说无限预算，84是Willow的金额，不是Birch。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项是最忠实的下一步？",
  "choices": [
    {
      "id": "option-1",
      "text": "Book Cedar and assume all needs are met"
    },
    {
      "id": "option-2",
      "text": "Ask the early-leaving guest to stay later without discussion"
    },
    {
      "id": "option-3",
      "text": "Confirm Cedar's ingredients, total and timing before booking"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Cedar只是暂定偏好，还需确认成分、完整总额与用餐节奏。不能把需求默认为已满足，更不能未经讨论改变来宾八点离开的明确安排。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给同事写决策消息，引用三项菜单费用范围与时间，说明为何暂选Cedar、订前需核实的三点、安静桌请求的独立状态，以及条件不满足时与大家商量替代。",
  "successCriteria": [
    "比较不混淆基础价和总价",
    "三项Cedar确认",
    "保留客人边界与备选"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Cedar is our provisional choice because the listed food-and-water amount is £72 and the six o'clock table allows more time before eight. I'll confirm the vegetable ingredients, the complete payable total and the expected timing before booking. Birch's £68 excludes drinks and other charges, while Willow's £84 exceeds our budget. A quieter-table request is separate from confirmed conditions. If Cedar cannot meet the group's needs, we'll agree on a simpler alternative rather than assume anyone can change their plans.",
  "minimumWords": 65,
  "maximumWords": 145
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "看表主持两分钟聚餐决策，说明推荐、限制、确认事项与失败退路，并邀请同事纠正需求。",
  "successCriteria": [
    "至少三个约束同时考虑",
    "费用范围准确",
    "请求不是保证"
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
  "prompt": "新情境：四人社区活动预算100。A基础90含材料但场地费未知，下午两点；B总价96含材料场地，三点；C总价110两点。一人四点要走，活动预计90分钟。写条件方案，指出A费用未知、B可能太晚、C超预算，并允许继续找。",
  "successCriteria": [
    "A未知不能直接合预算",
    "B三点加90分钟超四点",
    "C超预算并给核实退路"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "None of the options is ready to confirm. A starts early enough, but its £90 excludes an unknown venue fee, so we need the complete total. B's £96 fits the budget, yet a three o'clock start plus ninety minutes would run past the guest's four o'clock departure. C exceeds £100. I'll ask about A's fee and whether B has an earlier slot. If neither works, we should keep searching rather than change a participant's boundary without agreement.",
  "minimumWords": 65,
  "maximumWords": 145
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上表回答：Cedar已被确认满足全部要求了吗？Birch的68与Willow的84能直接当同一费用范围比较吗？核对仍有三项待确认、68仅基础食物金额。再用provided that和otherwise组织推荐与退路。隔一天用社区活动数据重做方案，逐项检查预算范围、开始时间加活动时长、个人离开界限和未知项；不为完成计划而隐藏未解决条件。"
}
```
