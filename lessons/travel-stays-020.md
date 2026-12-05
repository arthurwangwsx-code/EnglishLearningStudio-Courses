# 旅行问题综合挑战 · Replanning Without Counting an Unconfirmed Refund

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-020",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "旅行问题综合挑战",
  "titleEnglish": "Replanning Without Counting an Unconfirmed Refund",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "illustrated",
  "objectives": [
    "在活动取消后保留不变行程并比较替代",
    "同时核对预算、返程和退款状态"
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
  "markdown": "虚构两人旅行综合任务，费用、规则和退款状态仅为本故事信息，不作现实索赔或财务建议。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## One cancelled activity, several remaining commitments\n\nTwo travellers learn that tomorrow's guided walk has been cancelled by the provider. Their guesthouse stay and fourteen-thirty return train are unchanged. A possible refund for the walk is still under review, so they do not count it as money already available. They have a separate £60 budget for a replacement activity and its local transport. An indoor workshop costs £48 for both, starts at eleven thirty and lasts ninety minutes, but the transport cost and booking availability are unknown. A small gallery has an available ten-thirty session lasting one hour; entry for both is £30 and the listed return local bus fare is £8. After either activity, the group still needs to confirm the route and allow thirty minutes from the town centre to the station, aiming to be there by fourteen ten. They provisionally favour the gallery because the known £38 fits and its timing leaves more room, but they will verify the booking and current bus details before accepting. They ask about the cancelled walk's response separately and do not let that enquiry change the guesthouse or train. If the replacement cannot be confirmed, a quiet unbooked morning remains an option rather than a failure to fill the day.\n\n两人明天导览被提供方取消，旅馆与14:30返程火车不变，退款仍复核不算已可用款。另有60用于替代活动及当地交通。室内工作坊两人48、11:30起90分钟，交通费名额未知；画廊10:30有位一小时，两人30加本题往返公交8。还需核路线，市中心到站留30分钟，目标14:10到。暂偏画廊已知38且余量多，接受前核预订与当前公交。导览处理单独问不改住宿火车；无法订替代也可留安静自由上午。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/travel-stays-020.png",
  "alt": "取消导览重规划表：住宿与14:30火车不变，14:10到站目标；退款复核非现款；工作坊48于11:30九十分钟但交通名额未知；画廊30加公交8于10:30一小时需核预订公交；替代预算单独60。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "综合变更用unchanged保留原安排，under review标退款状态，不把possible refund算成received funds。replacement budget明确新支出范围，provisionally favour说明暂定。starts at与lasts结合算结束：11:30加90分钟为13:00；station arrival target不同于train departure。核实替代不应自动取消其他项目，空白时间也可成为有效选择。",
  "examples": [
    {
      "english": "The guesthouse and return train remain unchanged.",
      "chinese": "旅馆与返程火车不变。"
    },
    {
      "english": "The refund is under review, not money already received.",
      "chinese": "退款仍复核，不是已到账款。"
    },
    {
      "english": "The gallery is provisional until booking and transport are checked.",
      "chinese": "画廊在预订交通核实前是暂定。"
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
  "prompt": "画廊和本题当地往返公交的已知合计是多少？",
  "choices": [
    {
      "id": "option-1",
      "text": "£38"
    },
    {
      "id": "option-2",
      "text": "£48 plus an assumed free bus"
    },
    {
      "id": "option-3",
      "text": "£60 plus a guaranteed refund"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "画廊30加列出的往返公交8共38，未超过独立60预算。48是工作坊基础，交通未知；退款未确定，不能为任何方案加进可用金额。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪种下一步保留了整体约束？",
  "choices": [
    {
      "id": "option-1",
      "text": "Cancel the unchanged hotel automatically"
    },
    {
      "id": "option-2",
      "text": "Confirm gallery and bus details while keeping the 14:30 train and separate refund enquiry"
    },
    {
      "id": "option-3",
      "text": "Assume arriving at the station at 14:30 meets the 14:10 target"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "应核活动公交，保留既定住宿火车与14:10到站目标，退款另问。自动取消住宿越出范围，发车时刻也不等于预留二十分钟到站目标。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给同伴写重新安排方案，说明不变项、退款未到账、60范围、两替代费用时间与未知、暂选画廊38及14:10到站，并保留无法确认时自由上午，不强行填满。",
  "successCriteria": [
    "保留旅馆火车退款独立",
    "比较费用时间不猜未知",
    "核实与到站余量及退路"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The guesthouse and fourteen-thirty train stay unchanged. The walk refund is still under review, so our replacement budget remains the separate £60. The workshop is £48 before unknown transport and finishes at one; places also need checking. The gallery plus listed return bus is £38, with a ten-thirty hour-long session, so it is our provisional choice. We'll confirm the booking and current route, allow thirty minutes to the station and aim to arrive by fourteen ten. If it cannot be confirmed, we can keep a quiet free morning instead.",
  "minimumWords": 75,
  "maximumWords": 160
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "看表主持旅行调整，先说哪些不改，再比较替代与退款状态，最后确认返程目标和行动。",
  "successCriteria": [
    "范围与预算不混合",
    "退款未确认不当现款",
    "没有合适活动也可接受"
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
  "prompt": "新情境：社区学习日的一课取消，其余场地与16:00接车不变，15:40需到门口。退款待查，替代预算40；绘画30加公交6、13:00一小时，手作35但交通名额未知、14:00九十分钟。写条件建议与保留项。",
  "successCriteria": [
    "独立40不加退款",
    "绘画36时间比手作留余量",
    "15:40门口目标保留"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Keep the venue booking and four o'clock pickup unchanged, with our agreed fifteen-forty meeting at the entrance. The cancelled class refund is pending, so the separate replacement budget is £40. Drawing plus the listed bus is £36 and runs from one to two. The craft session runs from two to three thirty, with transport and places unknown. I'd provisionally check drawing first, including the return route to meet the entrance target. If no alternative is confirmed, we can leave the time free rather than alter everyone's pickup without agreement.",
  "minimumWords": 70,
  "maximumWords": 155
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上表回答：退款待复核能否当成已到账预算？14:30发车和14:10到站为何不同？核对不能，后者保留预留时间。算画廊38与工作坊13:00结束，再列各自未知。明天换学习日综合数据，先写不变项再改一项，费用与时间范围同时检查；没有确认可行替代时允许留白，不把咨询、申请或希望写成已完成结果。"
}
```
