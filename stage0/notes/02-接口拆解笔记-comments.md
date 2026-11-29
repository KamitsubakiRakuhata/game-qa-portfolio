# 接口拆解笔记

## 一、接口的信息

| 项 | 内容 |
|---|---|
| URL | https://jsonplaceholder.typicode.com/comments?postId=1 |
| 方法 | GET |
| 状态码 | 200 |
| 返回格式 | json |

## 二、返回的结构

```json
{
  "postId": 1,
  "id": 1,
  "name": "id labore ex et quam laborum",
  "email": "Eliseo@gardner.biz",
  "body": "laudantium enim quasi est quidem magnam voluptate ipsam eos\ntempora quo necessitatibus\ndolor quam autem quasi\nreiciendis et nam sapiente accusantium"
}
```

## 三、路径说明

| 字段 | 路径 | 类型 | 是否为空 |
|---|---|---|---|
| postId | `[0].postId` | 数字 | 否 |
| id | `[0].id` | 数字 | 否 |
| name | `[0].name` | 字符串 | 否 |
| email | `[0].email` | 字符串 | 可能 |
| body | `[0].body` | 字符串 | 可能 |

一共 2 层：第 0 层是数组 `[]`，第 1 层是每个元素对象里的 5 个字段。第一条的 `name` 是 `[0].name`。

## 四、测试要点和可疑的地方

**第 1 步：查参数**

- **不传参数**：`postId` 不传时，返回全部还是直接报错？
- **异常值**：`postId=0` / `-1` / `99999`（不存在），返回空数组还是 404？
- **类型错误**：`postId=abc`，如果返回 400 说明后端校验良好，返回 500 就是没做参数校验。

**第 2 步：查字段**

- **数据串没串**：`postId` 是否每条都为 1，防止混入其他人的数据。
- **唯一性**：`id` 有没有重复。
- **格式校验**：`email` 是否规范，会不会缺少 `@`。
- **大文本与极值**：`body` 里塞上千字、换行、`<script>`，看前端会不会执行文本，看后端是否对特殊字符转义、emoji 会不会报错。

**第 3 步：查一致性**

> - `postId=1` 返回 5 条，换成 `postId=2` 是不是另一批？数量对不对得上？
> - 同一请求连发 10 次，结果是否一致（有没有随机性）？

**第 4 步：查边界**

> - 返回 0 条时，前端显示"暂无评论"还是白屏？
> - 返回 1 条、500 条时，加载和分页是否正常？

> 结论：这个接口我最担心的风险是 **postId 过滤失效**——返回里混入别的文章评论，页面不报错，但内容全错。
