# 星辰影视源规则仓库

星辰一起看网络片源规则（Kazumi Plugin JSON 格式），影视向，补官方动漫源之外的空白。

## 导入

在星辰「片源 → 网络片源 → 从规则仓库 / 链接导入」粘贴：

```
https://raw.githubusercontent.com/Xinzhikab/xingchen-source-rules/main/index.json
```

## 规则清单

| 名称 | 版本 | 类型 | 状态 |
|---|---|---|---|
| 红牛资源 | 1.0 | 苹果CMS API | 2027-01-01 实测搜片/选集/m3u8 起播全通 |
| 爱坤资源 | 1.0 | 苹果CMS API | 2027-01-01 实测搜片/选集/m3u8 起播全通 |
| 魔都资源 | 1.0 | 苹果CMS API | 2027-01-01 实测搜片/选集/m3u8 起播全通 |
| 量子资源 | 1.0 | 苹果CMS API | 搜片/选集通，播放 CDN 拦境外出口，待真机验证 |
| 暴风资源 | 1.0 | 苹果CMS API | 搜片/选集通，播放 CDN 拦境外出口，待真机验证 |
| 极速资源 | 1.0 | 苹果CMS API | 搜片/选集通，播放 CDN 拦境外出口，待真机验证 |

## 制作新规则

- `templates/` 三套模板：纯 XPath、苹果 CMS API、联想搜索+XPath 选集混合
- `scripts/validate_rule.py` 离线校验（复刻星辰导入边界：api≤10、公网 URL、必填字段、5 MiB/200 条上限）
- 新规则文件放仓库根目录，文件名必须与规则 `name` 一致（`<name>.json`），并在 `index.json` 加一条目录
- 改规则升 `version`，同步更新 index 里的 version 与 lastUpdate
