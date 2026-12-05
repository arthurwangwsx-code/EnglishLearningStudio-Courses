# 寻找公告中的时间 · Locate Times in a Notice

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-002",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "寻找公告中的时间",
  "titleEnglish": "Locate Times in a Notice",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "区分活动开始与入场时间",
    "根据日期和例外定位公告事实"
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
  "markdown": "阅读虚构成人绘画活动公告。先找要参加的日期，再核入场、开始与结束，不只挑见到的第一个时间。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Thursday Drawing Evening\n\nDrawing evening: Thursday, 14 May, in the Green Room. Doors open at six fifteen. The activity starts at six thirty and ends at eight. New visitors can ask questions at the desk before the start. Please bring a pencil. Paper is provided. This notice is for 14 May only; next week's time will be posted later. If you arrive after six thirty, enter quietly.\n\n五月十四日周四绿室绘画夜，六点十五开门，六点半开始，八点结束。新客可活动前总台提问；带铅笔，纸现场给。仅十四日适用，下周时间另发；六点半后静入。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "公告常把doors open、starts、ends列相近位置，时间须连动作读。at用于具体点，before/after表示相对先后；for 14 May only限制适用日期，不能自动当每周固定。provided表示现场提供，区别please bring要自带。扫描关键词先确认问题问入场还是活动开始，再找相应数字。",
  "examples": [
    {
      "english": "Doors open at six fifteen.",
      "chinese": "六点十五开门。"
    },
    {
      "english": "The activity starts at six thirty.",
      "chinese": "活动六点半开始。"
    },
    {
      "english": "Next week's time will be posted later.",
      "chinese": "下周时间稍后公布。"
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
  "prompt": "想在开始前入场提问，哪一到达时间符合公告？",
  "choices": [
    {
      "id": "option-1",
      "text": "Six twenty"
    },
    {
      "id": "option-2",
      "text": "Eight thirty"
    },
    {
      "id": "option-3",
      "text": "Six forty-five as before the start"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "六点二十在开门六点十五与开始六点半之间，可开始前提问。八点半已结束，六点四十五是开始后，不能只看到six就不看分钟关系。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "下周一定同样时间吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, all Thursday events must start then"
    },
    {
      "id": "option-2",
      "text": "No, next week's time is not given yet"
    },
    {
      "id": "option-3",
      "text": "Yes, doors open at eight next week"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "公告限定五月十四且下周另发，没有提供下一周时段。日期范围是事实的一部分，不能把单次活动擅自延展成每周固定安排。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写给同伴的到场建议，说明十四日地点、开门和开始时间、带铅笔纸已提供，并说明下周未知。建议一个开始前到达时刻，不把开门当开课。",
  "successCriteria": [
    "三时间用途不混",
    "用品要求准确",
    "日期范围保留"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Let's meet at six twenty in the Green Room on 14 May. Doors open at six fifteen, and drawing starts at six thirty, so we can ask questions first. Bring a pencil; paper is provided. Next week's time hasn't been posted yet.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "口头给同伴报活动时间，并明确哪个是开门哪个是开始。补一句下周是否已知。",
  "successCriteria": [
    "时间连动作",
    "日期明确",
    "未给不延伸"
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
  "prompt": "新情境：周日六月七日修理活动十点开门十点半开始十二点结束，自带旧物，工具提供，仅该日。写到场提醒与开始前建议，不复用绘画晚间时段。",
  "successCriteria": [
    "新公告时间正确",
    "入场开始区分",
    "单次范围清楚"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the repair event on 7 June, doors open at ten and the session starts at ten thirty. Arrive at ten fifteen if you want time to ask questions. Bring your old item; tools are provided. The event ends at twelve and this notice covers that Sunday only.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合文回答：开门是否就是开始？for one date only能否推出下周相同？核对不是与不能。明天自制一则三时间公告，请同伴问入场、开始、结束再定位。也问若迟到该做什么；原文要求静入。数字旁的动作与日期限制同样重要，先确认问题再取值，避免记对一个数却回答了另一件事。"
}
```
