# mock-server

极简 Mock 服务，用于前后端分离或依赖未就绪时的测试。

> 个人练习项目。测试常常卡在“后端没好”“第三方接口调不通”，Mock 能让你先把用例跑起来。

## 能做什么

- 按 JSON 配置返回固定响应
- 模拟异常：500、超时、空数据
- 记录所有请求，便于核对前端有没有发对参数

## 用法

```bash
pip install fastapi uvicorn
python mock_server.py
# 访问 http://127.0.0.1:9000/docs 查看接口
```

配置在 `mocks/routes.json`：

```json
{
  "/api/qa": {
    "status": 200,
    "delay": 0.5,
    "body": {"answer": "mock answer", "references": []}
  }
}
```

## 测试场景

| 场景 | 配置方式 |
|---|---|
| 正常返回 | status 200 + body |
| 服务异常 | status 500 |
| 慢接口 | delay 设为 5 |
| 空数据 | body 里数组置空 |

## 待完成

- [ ] 支持按请求参数返回不同结果
- [ ] 支持请求录制回放
