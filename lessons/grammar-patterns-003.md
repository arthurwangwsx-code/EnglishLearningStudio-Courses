# 名词单复数与冠词 · Count Objects and Choose Articles

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "grammar-patterns-003",
  "revision": 2,
  "categoryId": "grammar-patterns",
  "title": "名词单复数与冠词",
  "titleEnglish": "Count Objects and Choose Articles",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "用a an与复数描述可数物品",
    "区分首次提及和已知特定物品"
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
  "markdown": "为社区绘画活动整理物品。图中数量是本次虚构库存，用来练冠词与名词，不要求购买。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## At the Art Table\n\nThere is a notebook on the art table. The notebook is for visitors. Beside it, there are two pencils and three brushes. I also have an orange bag. The bag is under my chair. Please take a pencil and write your name in the notebook. The brushes are for the next activity, so leave them on the table for now.\n\n美术桌上有一本给访客用的本子，旁边两支铅笔、三把画笔。我有一个橙色包，在椅子下。请拿一支铅笔在那本本子写姓名，画笔留待下一活动。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/grammar-patterns-003.png",
  "alt": "美术桌物品：一本本子、两支铅笔、三把画笔、一个橙色包；首次提及用a或an，明确所指后用the，数量大于一使用复数。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "单数可数名词首次泛指常用a/an，选择看后面紧接的发音：an orange bag中orange以元音音素开头，并非只看bag的首字母。已经明确的同一本本子可说the notebook。复数常加-s，brush变brushes；不要说two pencil或a pencils。the可配单数和复数，表达特定所指，不单表示数量一。",
  "examples": [
    {
      "english": "There is a notebook on the table.",
      "chinese": "桌上有一本本子。"
    },
    {
      "english": "I have an orange bag.",
      "chinese": "我有一个橙色包。"
    },
    {
      "english": "The brushes are for the next activity.",
      "chinese": "那些画笔用于下一活动。"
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
  "prompt": "哪句正确描述三把画笔？",
  "choices": [
    {
      "id": "option-1",
      "text": "There are three brush."
    },
    {
      "id": "option-2",
      "text": "There is a brushes."
    },
    {
      "id": "option-3",
      "text": "There are three brushes."
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "three要求复数brushes，并与are搭配；brush词尾加-es。a不能直接修饰复数，把数量、名词和be一起检查才能得到完整正确句。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么第二次可说the notebook？",
  "choices": [
    {
      "id": "option-1",
      "text": "The speaker refers to the already introduced notebook"
    },
    {
      "id": "option-2",
      "text": "The always means more than one notebook"
    },
    {
      "id": "option-3",
      "text": "Every noun beginning with n requires the"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "已介绍桌上那一本，双方能识别所指，所以the自然。它不是复数标记，也不由n字母决定；a/an的发音选择和the的特指功能需分开。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写桌上物品说明，首次介绍一本本子、一个橙色包、两支铅笔与三把画笔，再指回本子用途。冠词、复数与数量都要对应，不能只写购物清单。",
  "successCriteria": [
    "a/an首次提及正确",
    "数量复数一致",
    "the指回明确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "There is a notebook and an orange bag beside our art table. We have two pencils and three brushes. The notebook is for visitors' names. Please use a pencil first and leave the brushes for the painting activity later.",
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
  "prompt": "看图口头介绍物品，然后遮图再次指回其中两项。注意冠词不是每次都随机换，听者应知道你说哪一件。",
  "successCriteria": [
    "数量说对",
    "冠词用途清楚",
    "复数可辨"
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
  "prompt": "新情境：布置阅读角，有一把椅子、一个空盒和四本书。写初次介绍并再指回空盒装书用途，注意an empty box与four books，不沿用绘画库存。",
  "successCriteria": [
    "阅读角新物品",
    "empty前an",
    "特定盒子可识别"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "There is a chair in our reading corner. An empty box is beside it, and four books are on the floor. Please put the books in the box after the reading session. The chair is for our guest today.",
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
  "markdown": "关图回答：three之后brush怎样变？an orange bag为什么用an？核对brushes与紧接发音。明天用新房间物品做首次提及和再次指回，不只背a、an、the顺序。再问：the能配复数吗？可以，the brushes表示特定那些画笔。数量词、复数和所指一起检查，避免句子词形正确却不知道在说哪一组。"
}
```
