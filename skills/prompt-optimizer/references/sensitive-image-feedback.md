# 图片敏感信息反馈：诊断与最小改写

## 适用范围

用户已有生成提示词，反馈“图片带敏感信息”“提示敏感但不知道原因”，要求修订。本流程解决反馈分类、未知项说明与暂定文字修改，不承担新视觉设计、平台政策判定或绕过审核。涉及人物参考校准、新产品视觉设计、可见图像解释或已确认的专业保护字段变化时，交给对应专业 Skill。

## 1. 分类，不猜原因

只问一个最阻塞的问题：你说的是图片内出现了不想要的文字、符号或隐私，还是平台弹出了敏感/审核报错？

- 图片内文字/标注：针对实际可见内容或用户明确描述处理，不能据此推断平台拒绝。
- 图片内隐私：不复述敏感内容，删除不必要的个人信息输入及刻印要求；不要自行编造姓名、编号或联系方式替代。
- 平台报错：如有原文，区分审核提示、参数问题和一般执行错误；没有原文不能把所有失败归为敏感审核。
- 图片内符号/装饰：只有可见证据或明确反馈才能判断对应问题；国别、文化身份或普通装饰图案本身不是敏感结论。
- 两种现象可能同时存在，分别记录；修复图片内文字不等于平台会接受。
- 用户已说暂无图片或报错：明确未知，直接给暂定修订，不反复索取材料。

## 2. 锁定产品硬约束

先列内部保留项：产品种类、材质、颜色、比例、背景、同一物体身份、指定视图、视图排列、已有细节窗及其展示目的、用户必须保留的设计元素。原提示词要求三视图、两处细节窗或指定布局时不得随意减掉；视图是“顶视或背视”时不能据截断证据臆造用户已锁定哪一种。

从真实输入提取，不补造尺寸、刻字、资产或品牌。只对疑似项进行最小调整；文化身份、刻字或尺寸若属于必保项，先确认范围或转交专业负责人，不能以“敏感”为由自动删除。

## 3. 暂定改写顺序

1. 优先暂去非必要刻字、标签、尺寸标注等文字输出要求，加入明确的无文字要求。
2. 若用户没有指定触发项而需要一份保守试稿，可暂将非必需的徽记式细节中性化为简单装饰，同时保留已确认的形状与产品身份；这是隔离疑似细节的试稿，不是认定某种文化或图案敏感。
3. 不泛化成“删除所有文化元素”，不随意更换产品材质或身份，也不把同一产品的多视图改成多个不同产品。
4. 交付完整修订 Prompt，只给一个版本；必要说明放在代码块外。
5. 不能承诺通过审核。多个疑似项同时删除只能称为降噪试稿，不能宣称已找到触发原因。

用户给出的片段不足以恢复完整原稿时，使用已提供约束形成完整可用修订，不声称恢复了不可见部分；不从别的任务补入人物、故事或产品细节。

## 4. 无图片/报错的通用产品示例

输入：Product photography on a 9:16 plain background. Show the same product in front, side and rear views, with a decorative mark, optional engraved text and dimension labels. 用户暂时没有生成图或具体报错。

可交付：

```text
Product photography on a 9:16 vertical canvas with a clean plain background.

Show the same single product in three consistent views: front view, side view and rear view. Preserve its confirmed identity, silhouette, materials, details and scale across all three views. Keep the views clearly separated and arranged for easy comparison.

Use only the decorative details confirmed in the source. If an optional mark is the suspected issue, temporarily render it as a simple neutral accent while preserving the product's identity.

No engraved text, letters, numbers, captions, dimension labels or measurement annotations anywhere in the image.
```

未见生成图或具体报错，无法确定你指的是图片内文字/隐私还是平台审核提示；这里暂去非必要文字和尺寸标注，并中性化可选装饰，这份试稿不能定位原因或保证通过审核。

此例保留输入中确认的比例、背景、同一产品身份与多视图；没有凭空添加材料或产品细节。真实输入若指定排列、细节窗、背景色或照明，继续保留那些约束，不照抄示例覆盖它们。

## 5. 验证边界

- 文字检查：完整 Prompt 是否保留每条硬约束？是否只有被允许的疑似元素变化？是否可直接复制？
- 图片检查：后续真实图片中是否仍有无关文字、隐私或不想要的符号？材质和三视图是否一致？没见图片时只能标为未验证。
- 平台检查：用户实际重试后是否获得明确接受或报错？无回执时不能称通过；一次成功也不能证明某一文化元素就是此前原因。
- 原因定位：有用户授权、工具条件和测试额度时，一次改变一类疑似元素，比较实际结果；不自动上传、生成、消耗额度或无限重试。
- 若报错指向明确的安全限制，不做绕过；若更像工具或参数错误，停止删视觉元素，转向有证据的错误诊断。
