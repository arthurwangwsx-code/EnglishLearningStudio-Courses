# 询问家庭日常 · Our Morning at Home

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-004",
  "revision": 2,
  "categoryId": "home-living",
  "title": "询问家庭日常",
  "titleEnglish": "Our Morning at Home",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "询问日常活动的时间",
    "区分家人各自的习惯与共同安排"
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
  "markdown": "阅读共享家庭的早晨安排。家庭成员习惯不同，描述时不使用“所有家庭都这样”的概括。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Before we leave\n\nI live with my partner, Alex, and our son, Ben. I make breakfast at seven. Alex takes Ben to school at eight. I work at home on Mondays and Fridays. On other days, I leave at half past eight. We eat dinner together at six, but we don't watch television every evening. Ben reads after dinner.\n\n我和伴侣Alex、儿子Ben住在一起。我七点做早餐。Alex八点送Ben上学。我周一和周五在家工作，其他日子八点半出门。我们六点一起吃晚饭，但并非每天晚上都看电视。Ben晚饭后阅读。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "询问日常习惯可用What time do you…?或When do you…?主语是I、you、we时，否定通常用don't加动词原形。at后接具体钟点，on后接星期。half past eight表示八点半，不是七点半。don't…every evening表示并非每晚都做，不等于从来不做；日常频率要按原句表达。",
  "examples": [
    {
      "english": "What time do you leave?",
      "chinese": "你几点出门？"
    },
    {
      "english": "We eat dinner at six.",
      "chinese": "我们六点吃晚饭。"
    },
    {
      "english": "I work at home on Mondays.",
      "chinese": "我星期一在家工作。"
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
  "prompt": "谁八点送Ben去学校？",
  "choices": [
    {
      "id": "option-1",
      "text": "The narrator"
    },
    {
      "id": "option-2",
      "text": "Alex"
    },
    {
      "id": "option-3",
      "text": "Ben goes alone"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "材料直接说Alex takes Ben to school at eight。叙述者做早餐并有自己的出门安排，不能因为同住就认定由叙述者送孩子。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪句与原文一致？",
  "choices": [
    {
      "id": "option-1",
      "text": "They never watch television."
    },
    {
      "id": "option-2",
      "text": "They watch television every evening."
    },
    {
      "id": "option-3",
      "text": "They don't watch television every evening."
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "原文是否定every evening，意思是并非每晚看电视。never更强，every evening肯定句则意思相反，两者都超出了材料给出的频率。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "朋友想知道这家的早晨安排。写四句说明早餐时间、送孩子的人及时间、叙述者哪两天在家工作，再写一个关于对方日常时间的提问。",
  "successCriteria": [
    "早餐七点",
    "Alex八点送Ben",
    "周一周五居家并有提问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I make breakfast at seven. Alex takes Ben to school at eight. I work at home on Mondays and Fridays. What time do you leave home?",
  "minimumWords": 20,
  "maximumWords": 45
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "与同伴互问一天中的两个时间，回答后再问一个后续问题。可使用虚构作息。",
  "successCriteria": [
    "至少一个What time问题",
    "用at表达时间",
    "提问和回答对应"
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
  "prompt": "新情境：周末你和室友九点吃早饭，十点打扫，但不是每个周日都购物。写出这些安排，并问朋友通常几点吃周末早餐，保留频率的准确程度。",
  "successCriteria": [
    "九点早餐十点打扫",
    "不是每周日购物",
    "向朋友提问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We have breakfast at nine at weekends. We clean at ten. We don't go shopping every Sunday. What time do you have breakfast at weekends?",
  "minimumWords": 20,
  "maximumWords": 45
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先不看材料回答：叙述者哪两天在家工作？half past eight是几点？核对周一和周五、八点半。再解释don't watch television every evening为何不等于never watch。第二天用自己的虚构家庭或室友安排问答三轮，每轮说一个时间或星期；检查问题里的do与回答里的动词是否匹配，不需要透露真实家庭信息。"
}
```
