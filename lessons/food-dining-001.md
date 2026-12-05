# 看懂基础菜单 · Reading a Simple Lunch Menu

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-001",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "看懂基础菜单",
  "titleEnglish": "Reading a Simple Lunch Menu",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "识别菜单中的食物饮品与类别",
    "根据供应时间和描述找信息"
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
  "markdown": "阅读虚构小餐厅菜单说明。价格与营业时间均为本课数据，不代表真实餐厅推荐。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Lunch at Green Table\n\nGreen Table serves lunch from twelve to two. Today's soup is tomato soup. It comes with bread. The chicken sandwich comes with a small salad. Cheese sandwiches are also available. Tea, coffee and water are on the drinks menu. The apple cake is a dessert, not part of the soup. Ask at the counter for today's prices.\n\nGreen Table十二点至两点供应午餐。今日汤是番茄汤，配面包。鸡肉三明治配小份沙拉，也供应芝士三明治。饮品有茶、咖啡和水。苹果蛋糕是甜点，不是汤套餐的一部分。今日价格请到柜台询问。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "看菜单先区分类别：soup汤、sandwich三明治、drinks饮品、dessert甜点。comes with表示随餐配有，不意味着其他菜也全包含。from twelve to two是供应时段；available表示有供应，不能推出任何时间都能点。today's指今日信息，价格未写明时应询问，而非根据熟悉的餐厅猜数字。",
  "examples": [
    {
      "english": "The soup comes with bread.",
      "chinese": "汤配面包。"
    },
    {
      "english": "Tea is on the drinks menu.",
      "chinese": "茶在饮品菜单上。"
    },
    {
      "english": "Is the cake included?",
      "chinese": "包含蛋糕吗？"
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
  "prompt": "番茄汤配什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Apple cake"
    },
    {
      "id": "option-2",
      "text": "Bread"
    },
    {
      "id": "option-3",
      "text": "Chicken"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "正文明确说汤comes with bread。苹果蛋糕是另列的甜点，鸡肉属于另一道三明治，不能把菜单中的所有食物都理解为汤的配餐。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "想知道今日价格应该怎么办？",
  "choices": [
    {
      "id": "option-1",
      "text": "Ask at the counter"
    },
    {
      "id": "option-2",
      "text": "Assume every item is free"
    },
    {
      "id": "option-3",
      "text": "Use the lunch time as the price"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "材料没有给出数字价格，而是要求到柜台询问。十二至两点是供应时段，不是金额；缺少价格也不等于免费，信息类型需要区分。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "朋友问午餐有什么，你根据材料写简短说明，提到汤及配餐、一种三明治、一种饮品，再提醒价格需询问；不要把蛋糕写成免费附送。",
  "successCriteria": [
    "汤配面包",
    "三明治饮品各一",
    "价格未知需询问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Today's tomato soup comes with bread. You can also have a cheese sandwich. Tea is on the drinks menu. Please ask at the counter for today's prices.",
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
  "prompt": "按主食、饮品、甜点三个类别介绍菜单，再问一个缺失信息。",
  "successCriteria": [
    "类别准确",
    "不虚构套餐包含项",
    "有一个具体问题"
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
  "prompt": "新情境：社区早餐供应八至十点，粥配水果，另有鸡蛋吐司，饮品有牛奶和茶。写给朋友的介绍，区分配餐与单独项目，并询问价格。",
  "successCriteria": [
    "八至十点",
    "粥配水果",
    "价格提问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Breakfast is from eight to ten. The porridge comes with fruit. Egg toast is also available. You can have milk or tea. How much is the porridge, please?",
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
  "markdown": "遮住材料回答：番茄汤是否配苹果蛋糕？十二至两点是价格还是时间？核对汤配面包、数字描述供应时间。再把三个食物分入主食、饮品、甜点类别。明天读一份虚构新菜单，用comes with解释一项配餐，并提出一个菜单未写明的问题；遇到未知价格就询问，不把别的餐厅经验当成这份菜单的事实。"
}
```
