# 比较两个信息来源 · Compare Two Sources by Date and Scope

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-012",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "比较两个信息来源",
  "titleEnglish": "Compare Two Sources by Date and Scope",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "illustrated",
  "objectives": [
    "比较不同来源的适用日期与信息范围",
    "识别新旧资料并据问题选来源"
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
  "markdown": "两份虚构社区影院信息，一份介绍册一份当周通知。不是看到新日期就全盘否定旧资料，须逐项比范围。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## The Brochure and the Weekly Notice\n\nSource A is the cinema's printed spring brochure, dated 1 March. It says the small screen has forty seats and that Friday films usually begin at seven. It also describes the step-free entrance beside the box office.\nSource B is the cinema's notice dated 12 March for the screening on Friday, 14 March. It says that this film begins at seven thirty because of a discussion beforehand. It confirms that the small screen is being used and asks visitors to arrive at the box office entrance. The weekly notice does not give a seat count.\nFor the exact starting time of this Friday's film, the specific weekly notice is more useful. Its silence about the seat count does not, by itself, contradict the brochure's forty-seat description.\n\nA三月一春册：小厅四十座，周五通常七点，售票处旁无台阶入口。B三月十二针对十四日：该片七点半开始，之前讨论，仍小厅，售票口入口，未写座数。精确本场用B，但未写座数不等于反驳四十座。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/reading-information-012.png",
  "alt": "来源A三月一介绍通常周五十九点；B三月十二通知仅十四日十九点半。B没座数并非反驳A四十座。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "usually给一般规律，for the screening on…给具体一次范围；对准确本场时间，针对日期的新通知较相关。not mentioned不等于contradicted，缺一个字段不能证明另一来源错。来源比较需核作者、日期、对象与问题，更新可能只改时间，不自动使座位、入口等全部失效；不同类型信息可分别引用最适来源。",
  "examples": [
    {
      "english": "The brochure gives the usual starting time.",
      "chinese": "介绍册给通常开始点。"
    },
    {
      "english": "The notice covers one specific screening.",
      "chinese": "通知针对单场放映。"
    },
    {
      "english": "No seat count is given; that isn't a contradiction.",
      "chinese": "未给座数，不等于矛盾。"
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
  "prompt": "十四日电影准确开始时间该用哪个？",
  "choices": [
    {
      "id": "option-1",
      "text": "The usual seven from A regardless of B"
    },
    {
      "id": "option-2",
      "text": "The specific seven thirty from B"
    },
    {
      "id": "option-3",
      "text": "Neither, because both must be false"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "B明确该场七点半且解释讨论原因，A只是通常周五。特定适用范围与较新通知使B更直接回答本场，不需因此宣布所有来源全错。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "B不写座数能推出什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "It proves the small screen has no seats"
    },
    {
      "id": "option-2",
      "text": "It contradicts forty seats automatically"
    },
    {
      "id": "option-3",
      "text": "It leaves that detail unstated and doesn't itself refute A"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "B缺座数字段，并非说不是四十座，也不是零座。区分缺信息与相互矛盾，才能结合多来源而不是把沉默当反证。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给同伴写出发前摘要，报十四日七点半、小厅、售票口入口，说明座数来自A而B没给。解释为何用B时间，不能把A所有字段一并作废。",
  "successCriteria": [
    "来源日期范围清楚",
    "冲突与缺省区分",
    "实际安排准确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the film on 14 March, use the weekly notice's seven-thirty start, rather than the brochure's usual seven. The notice confirms the small screen and box office entrance. The brochure describes forty seats, while the notice gives no count. That omission isn't a contradiction; the sources answer different questions at different levels of detail.",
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
  "prompt": "用一分钟比较两来源，先说问题是什么，再选相应来源，最后说明一项未知或未冲突细节。",
  "successCriteria": [
    "按问题选来源",
    "日期不混",
    "不把沉默当反证"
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
  "prompt": "新情境：一月泳池册写通常八点开四泳道，二月针对某周二通知写十点开因维护、未写泳道。写访问摘要，区分该日时间变化与泳道未给，不当现实营业建议。",
  "successCriteria": [
    "泳池新来源",
    "具体例外优先",
    "未知不夸大"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For that Tuesday, follow the specific February notice and arrive after ten, not the brochure's usual eight. The change is linked to maintenance. The January brochure describes four lanes, but the later notice doesn't mention the lane count. We should not turn that omission into a claim that the pool has no lanes or that every brochure detail is wrong.",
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
  "markdown": "关图回答：通常七点能覆盖特定七点半通知吗？未写座数是否矛盾？核对本场用特定通知与不是。明天给两份虚构资料标日期、范围、来源和字段，按不同问题各选一次。也问较新是否自动更可靠所有事实；不自动，需要相关性和具体内容。比较来源要逐项做，避免非黑即白地整份接受或整份删除。"
}
```
