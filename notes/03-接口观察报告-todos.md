# 接口观察报告

## 1.接口信息
|题|URL|方法|状态码|返回格式|
|---|---|---|---|---|
|第一题|https://jsonplaceholder.typicode.com/todos?userId=1|GET|200|json|



## 2.返回结构
[
  {
    "userId": 1,
    "id": 1,
    "title": "delectus aut autem",
    "completed": false
  },
  {
    "userId": 1,
    "id": 2,
    "title": "quis ut nam facilis et officia qui",
    "completed": false
  }
]


 第0层数组，第1层元素对象
 ## 3.字段路径表
 
 | 字段名 | 路径 | 类型 | 是否为空 | 依据 |
|---|---|---|---|---|
| userId | `[0].userId` | number | 否 | 外键，待办必属于某用户 |
| id | `[0].id` | number | 否 | 主键，唯一 |
| title | `[0].title` | string | 可能 | 用户输入，理论上可能为空 |
| completed | `[0].completed` | boolean | 否 | 只有 true / false 两种值 |

## 4.测试要点

userId=adf  返回值应该是400，而返回的是空数组

userId=null 返回值应该是空数组，返回的是空数组

userId=9999 返回值应该是空数组，返回的是空数组 （若 500，说明没做边界保护）

不传 userId	返回全部 / 或 400	  若静默返回全部，等于开放全量数据

id的数据类型应该是number，如果是别的就是错了

title 长度上限：塞 1000 字应被截断或报错；若原样存储，前端列表会撑破




## 5.改参数
|改前|改后|发生什么|
|---|---|---|
|https://jsonplaceholder.typicode.com/todos?userId=1|https://jsonplaceholder.typicode.com/todos?userId=80|只返回空数组，没有内容|
|https://jsonplaceholder.typicode.com/todos?userId=1|https://jsonplaceholder.typicode.com/todos?userId=adf|返回空数组|

## 6.结论
结论：最担心的风险是 userId 参数未做类型校验——传非数字时返回空数组而非 400，前端无法区分"没有数据"和"参数错误"，问题会被静默吞掉