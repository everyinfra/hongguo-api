# Hongguo Short Drama API（红果短剧 API）

[English](#english) · [中文](#中文)

## English

This repo reads public Hongguo Short Drama data with Python or curl. You can search short dramas by keyword and read a series' details, the platform's charts, and search suggestions. You need one EveryInfra API key. You do not need a Hongguo Short Drama account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $1.60 to $16.00 per 1,000 calls. Failed calls and empty results are not charged. The EveryInfra Hongguo Short Drama API has 4 capabilities, all listed on the platform page: <https://everyinfra.com/en/hongguo-api?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

### Quick start

```bash
git clone https://github.com/everyinfra/hongguo-api.git
cd hongguo-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 重生 --out series.csv
python main.py series "<series id>" --out series.json
python main.py toplist hot --out toplist.csv
python main.py suggest 总裁
```

- For `series`, pass a series id (the `id` of a `search` or `toplist` row); a Hongguo series link or an app share link also works.
- Charts for `toplist`: hot, prestige, subscribe, new, hot_search, must_watch and followed, top 100 each.
- Hongguo only publishes a heat value, `hot_score`; the numbers here are the platform's heat, likes, bookmarks and ratings.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"hongguo","action":"search","params":{"keyword":"重生"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `series_detail`, `toplist`, and `search_suggest` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $16.00 |
| `series_detail` | $1.60 |
| `toplist` | $8.00 |
| `search_suggest` | $1.60 |

- Billing is per call, about $0.0016 to $0.016 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- Each page fetched with `--pages` counts as one call.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (search)

| Field | Meaning |
|---|---|
| `id` | Series ID, a digit string, on `search`, `toplist` and `series_detail`; it can be passed as `url` to `series_detail`. |
| `url` | Link to the series page on the Hongguo website. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `cover_url` | Link to the cover image. |
| `description` | Summary or description, usually shorter than text. |
| `episode_count` | Total number of episodes; absent for series not yet released. |
| `tags` | Array of tags. |
| `hot_score` | Heat value, the popularity figure Hongguo publishes (an integer). |
| `hot_score_label` | The heat value as written on the page, in Chinese number units. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `bookmark_count` | Number of bookmarks. |
| `bookmark_count_label` | The bookmark count as written on the page, in Chinese number units. |
| `bookmark_count_estimated` | True when the bookmark count was converted from the rounded figure the platform shows (19.9 wan becomes 199000); absent when `exact` returned the exact figure. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `like_count_label` | The like count as written on the page, in Chinese number units. |
| `like_count_estimated` | True when the like count was converted from the rounded figure the platform shows (19.9 wan becomes 199000); absent when `exact` returned the exact figure. |
| `is_finished` | Whether the series has finished releasing; absent on `toplist` without `exact`. |
| `status_label` | Release status as written on the page, such as all 119 episodes or updated to episode 30. |
| `created_at` | When the series was created on the platform (ISO 8601, UTC). |
| `search_total_count` | How many series the keyword matched (`search`), the same on every row. |
| `rank` | Position: the place on the chart on `toplist`, the position in the results on `search` and `search_suggest`; from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/hongguo-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

#### `series_detail` (short-drama details)

| Field | Meaning |
|---|---|
| `id` | Series ID, a digit string, on `search`, `toplist` and `series_detail`; it can be passed as `url` to `series_detail`. |
| `url` | Link to the series page on the Hongguo website. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `cover_url` | Link to the cover image. |
| `description` | Summary or description, usually shorter than text. |
| `episode_count` | Total number of episodes; absent for series not yet released. |
| `updated_episode_count` | Number of episodes released so far (`series_detail`). |
| `accessible_episode_count` | Number of episodes anyone can watch on the Hongguo website (`series_detail`), usually the first 5. |
| `tags` | Array of tags. |
| `hot_score` | Heat value, the popularity figure Hongguo publishes (an integer). |
| `hot_score_label` | The heat value as written on the page, in Chinese number units. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `rating_count` | Number of people who rated the series. |
| `bookmark_count` | Number of bookmarks. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `review_count` | Number of reviews on the whole series, not per-episode comments (`series_detail`, and `search` with `exact`). |
| `is_finished` | Whether the series has finished releasing; absent on `toplist` without `exact`. |
| `status_label` | Release status as written on the page, such as all 119 episodes or updated to episode 30. |
| `cast` | Cast (`series_detail`): each entry has name (the performer), role (the character played), id (performer ID) and avatar_url; animated and AI dramas usually have an empty list. |
| `license_no` | Registration number of the series, with the platform's bracketed prefix kept as written. |
| `rank_labels` | The chart positions the series holds now (`series_detail`), such as first on the Hongguo hot chart; an empty list when it is on no chart. |
| `season_id` | ID of the series group the seasons belong to; present only for series split into seasons. |
| `released_at` | When the series was released (ISO 8601, UTC). |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

In this test `cast` and `rank_labels` were empty. Not every record has a value for them.

All parameters and fields: <https://everyinfra.com/en/hongguo-api/series_detail?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

#### `toplist` (music charts)

| Field | Meaning |
|---|---|
| `id` | Series ID, a digit string, on `search`, `toplist` and `series_detail`; it can be passed as `url` to `series_detail`. |
| `url` | Link to the series page on the Hongguo website. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `cover_url` | Link to the cover image. |
| `description` | Summary or description, usually shorter than text. |
| `episode_count` | Total number of episodes; absent for series not yet released. |
| `tags` | Array of tags. |
| `hot_score` | Heat value, the popularity figure Hongguo publishes (an integer). |
| `hot_score_label` | The heat value as written on the page, in Chinese number units. |
| `hot_score_estimated` | True when the heat value was converted from the rounded figure the platform shows (19.9 wan becomes 199000); absent when `exact` returned the exact figure. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `rating_count` | Number of people who rated the series. |
| `rating_count_label` | The rating count as written on the page. |
| `rating_count_estimated` | True when the rating count was converted from the rounded figure the platform shows (19.9 wan becomes 199000); absent when `exact` returned the exact figure. |
| `bookmark_count` | Number of bookmarks. |
| `bookmark_count_label` | The bookmark count as written on the page, in Chinese number units. |
| `bookmark_count_estimated` | True when the bookmark count was converted from the rounded figure the platform shows (19.9 wan becomes 199000); absent when `exact` returned the exact figure. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `like_count_label` | The like count as written on the page, in Chinese number units. |
| `like_count_estimated` | True when the like count was converted from the rounded figure the platform shows (19.9 wan becomes 199000); absent when `exact` returned the exact figure. |
| `share_count` | Shares. null means not disclosed, not 0. |
| `share_count_label` | The share count as written on the page. |
| `share_count_estimated` | True when the share count was converted from the rounded figure the platform shows (19.9 wan becomes 199000); absent when `exact` returned the exact figure. |
| `is_paid` | Whether the series is paid (`toplist`). |
| `metric_label` | The figure the chart sorts by, as written on the page (`toplist`), such as the heat or the number of people waiting for the series. |
| `board` | The chart requested (`toplist`): one of hot, prestige, subscribe, new, hot_search, must_watch or followed, the same on every row. |
| `board_updated_label` | The platform's note on when the chart was updated and how it is sorted (`toplist`). |
| `rank` | Position: the place on the chart on `toplist`, the position in the results on `search` and `search_suggest`; from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |
| `status_tags` | Status badges the platform puts on the card, such as new or exclusive; present only when the series has them. |

All parameters and fields: <https://everyinfra.com/en/hongguo-api/toplist?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

#### `search_suggest` (search suggestions)

| Field | Meaning |
|---|---|
| `text` | The suggestion text (`search_suggest`). |
| `type` | Kind of suggestion (`search_suggest`): series is a series title, query a plain search term, category a category and performer a performer; the platform may add other values. |
| `series_id` | ID of the suggested series (`search_suggest`, when type is series). |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `cover_url` | Link to the cover image. |
| `episode_count` | Total number of episodes; absent for series not yet released. |
| `hot_score` | Heat value, the popularity figure Hongguo publishes (an integer). |
| `hot_score_label` | The heat value as written on the page, in Chinese number units. |
| `is_finished` | Whether the series has finished releasing; absent on `toplist` without `exact`. |
| `rank` | Position: the place on the chart on `toplist`, the position in the results on `search` and `search_suggest`; from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/hongguo-api/search_suggest?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

### FAQ

**Do I need a Hongguo Short Drama account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.60 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

**Can I connect the Hongguo Short Drama API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>.

**What legal points apply when I use Hongguo Short Drama data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Hongguo Short Drama data can I get?**

The EveryInfra Hongguo Short Drama API has 4 capabilities:

- search
- short-drama details
- music charts
- search suggestions

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/hongguo-api?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search 重生 --out series.csv` | 2026-12-06 00:31 | 10 | $0.016000 |
| `python main.py series "<series id>" --out series.json` | 2026-12-06 00:31 | 1 | $0.001597 |
| `python main.py toplist hot --out toplist.csv` | 2026-12-06 00:32 | 20 | $0.008000 |
| `python main.py suggest 总裁` | 2026-12-06 00:32 | 20 | $0.001597 |

## 中文

本仓库用 Python 或 curl 读红果短剧公开数据：按关键词搜短剧，读短剧详情、平台榜单和搜索联想词。只需一把 EveryInfra API Key，不用红果短剧账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $1.60 到 $16.00，失败和空结果不收费。红果短剧共 4 个能力：<https://everyinfra.com/hongguo-api?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

### 快速开始

```bash
git clone https://github.com/everyinfra/hongguo-api.git
cd hongguo-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 重生 --out series.csv
python main.py series "<剧 ID>" --out series.json
python main.py toplist hot --out toplist.csv
python main.py suggest 总裁
```

- `series` 传剧 ID（`search`、`toplist` 每行的 `id`），也可以传红果网站的剧链接或 App 分享链接。
- `toplist` 的榜单：hot 热播榜、prestige 臻果榜、subscribe 预约榜、new 新剧榜、hot_search 热搜榜、must_watch 必看榜、followed 收藏榜，每个榜前 100 名。
- 红果只公开热度值 `hot_score`，表里的数都是平台给的热度、点赞、收藏和评分。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"hongguo","action":"search","params":{"keyword":"重生"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`series_detail`、`toplist`、`search_suggest` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 搜短剧 | `search` | $16.00 |
| 短剧详情 | `series_detail` | $1.60 |
| 短剧榜单 | `toplist` | $8.00 |
| 搜索联想词 | `search_suggest` | $1.60 |

- 按调用次数计费，每次约 $0.0016 到 $0.016；失败、空结果、参数错误和鉴权失败都不收费。
- `--pages` 翻的每一页算一次调用。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（搜短剧）

| 字段 | 含义 |
|---|---|
| `id` | 剧 ID，一串数字（search、toplist、series_detail）；可以直接当 series_detail 的 url 用。 |
| `url` | 这部剧在红果网站上的详情页链接。 |
| `title` | 标题。 |
| `cover_url` | 封面图链接。 |
| `description` | 简介或描述，通常比 text 短。 |
| `episode_count` | 总集数；还没上线的预约剧没有。 |
| `tags` | 标签数组。 |
| `hot_score` | 热度值，红果公开的热度指标（整数）。 |
| `hot_score_label` | 热度值在页面上的原文，如 5574万热度。 |
| `rating` | 评分。 |
| `bookmark_count` | 收藏数。 |
| `bookmark_count_label` | 收藏数在页面上的原文，如 12万收藏。 |
| `bookmark_count_estimated` | 为 true 表示收藏数是平台给的约数（如 19.9万）换算成的整数；带 exact 取到准数时没有这个字段。 |
| `like_count` | 点赞数。 |
| `like_count_label` | 点赞数在页面上的原文，如 19.9万点赞。 |
| `like_count_estimated` | 为 true 表示点赞数是平台给的约数（如 19.9万）换算成的整数；带 exact 取到准数时没有这个字段。 |
| `is_finished` | 是否完结；toplist 不带 exact 时没有。 |
| `status_label` | 更新状态在页面上的原文，如 全119集、更新至30集。 |
| `created_at` | 这部剧在平台建档的时间（ISO 8601，UTC）。 |
| `search_total_count` | 这个搜索词一共搜到几部（search），每行相同。 |
| `rank` | 名次：toplist 是榜上第几名，search、search_suggest 是这一行在结果里的位置；从 1 开始。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/hongguo-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

#### `series_detail`（短剧详情）

| 字段 | 含义 |
|---|---|
| `id` | 剧 ID，一串数字（search、toplist、series_detail）；可以直接当 series_detail 的 url 用。 |
| `url` | 这部剧在红果网站上的详情页链接。 |
| `title` | 标题。 |
| `cover_url` | 封面图链接。 |
| `description` | 简介或描述，通常比 text 短。 |
| `episode_count` | 总集数；还没上线的预约剧没有。 |
| `updated_episode_count` | 已经更新到第几集（series_detail）。 |
| `accessible_episode_count` | 平台网站上公开能看的集数（series_detail），一般是前 5 集。 |
| `tags` | 标签数组。 |
| `hot_score` | 热度值，红果公开的热度指标（整数）。 |
| `hot_score_label` | 热度值在页面上的原文，如 5574万热度。 |
| `rating` | 评分。 |
| `rating_count` | 评分人数。 |
| `bookmark_count` | 收藏数。 |
| `like_count` | 点赞数。 |
| `review_count` | 剧评数，整部剧下面的评论条数，不含单集评论（series_detail；search 带 exact 时也有）。 |
| `is_finished` | 是否完结；toplist 不带 exact 时没有。 |
| `status_label` | 更新状态在页面上的原文，如 全119集、更新至30集。 |
| `cast` | 演员表（series_detail）：每项有 name（演员名）、role（饰演的角色）、id（演员 ID）、avatar_url（头像）；漫剧、AI 剧一般是空数组。 |
| `license_no` | 备案号，平台写的括号前缀原样保留，如（番茄）微短剧备字（2026）第412420号。 |
| `rank_labels` | 这部剧现在的榜单名次标签（series_detail），如 红果热播榜第1名；不在榜上是空数组。 |
| `season_id` | 这部剧所属系列（各季）的 ID；分季的剧才有。 |
| `released_at` | 上线时间（ISO 8601，UTC）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

这次实测里 `cast`、`rank_labels` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/hongguo-api/series_detail?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

#### `toplist`（短剧榜单）

| 字段 | 含义 |
|---|---|
| `id` | 剧 ID，一串数字（search、toplist、series_detail）；可以直接当 series_detail 的 url 用。 |
| `url` | 这部剧在红果网站上的详情页链接。 |
| `title` | 标题。 |
| `cover_url` | 封面图链接。 |
| `description` | 简介或描述，通常比 text 短。 |
| `episode_count` | 总集数；还没上线的预约剧没有。 |
| `tags` | 标签数组。 |
| `hot_score` | 热度值，红果公开的热度指标（整数）。 |
| `hot_score_label` | 热度值在页面上的原文，如 5574万热度。 |
| `hot_score_estimated` | 为 true 表示热度值是平台给的约数（如 19.9万）换算成的整数；带 exact 取到准数时没有这个字段。 |
| `rating` | 评分。 |
| `rating_count` | 评分人数。 |
| `rating_count_label` | 评分人数在页面上的原文。 |
| `rating_count_estimated` | 为 true 表示评分人数是平台给的约数（如 19.9万）换算成的整数；带 exact 取到准数时没有这个字段。 |
| `bookmark_count` | 收藏数。 |
| `bookmark_count_label` | 收藏数在页面上的原文，如 12万收藏。 |
| `bookmark_count_estimated` | 为 true 表示收藏数是平台给的约数（如 19.9万）换算成的整数；带 exact 取到准数时没有这个字段。 |
| `like_count` | 点赞数。 |
| `like_count_label` | 点赞数在页面上的原文，如 19.9万点赞。 |
| `like_count_estimated` | 为 true 表示点赞数是平台给的约数（如 19.9万）换算成的整数；带 exact 取到准数时没有这个字段。 |
| `share_count` | 分享/转发数。 |
| `share_count_label` | 分享数在页面上的原文。 |
| `share_count_estimated` | 为 true 表示分享数是平台给的约数（如 19.9万）换算成的整数；带 exact 取到准数时没有这个字段。 |
| `is_paid` | 是不是付费剧（toplist）。 |
| `metric_label` | 这个榜排序用的那个数在页面上的原文（toplist），如 5574万热度、2123.5万期待。 |
| `board` | 这次查的榜（toplist）：hot、prestige、subscribe、new、hot_search、must_watch、followed 之一，每行相同。 |
| `board_updated_label` | 平台写的榜单更新和排序说明（toplist），如 12月05日已更新·基于红果内观看/互动等综合热度排序。 |
| `rank` | 名次：toplist 是榜上第几名，search、search_suggest 是这一行在结果里的位置；从 1 开始。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |
| `status_tags` | 平台在卡片上打的状态标签（如新剧、独家）；这部剧有才出现。 |

完整参数和字段：<https://everyinfra.com/hongguo-api/toplist?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

#### `search_suggest`（搜索联想词）

| 字段 | 含义 |
|---|---|
| `text` | 联想词的文字（search_suggest）。 |
| `type` | 联想词的种类（search_suggest）：series 是剧名、query 是普通搜索词、category 是分类、performer 是演员，平台还会给别的值。 |
| `series_id` | 联想到的那部剧的 ID（search_suggest，type 是 series 时有）。 |
| `title` | 标题。 |
| `cover_url` | 封面图链接。 |
| `episode_count` | 总集数；还没上线的预约剧没有。 |
| `hot_score` | 热度值，红果公开的热度指标（整数）。 |
| `hot_score_label` | 热度值在页面上的原文，如 5574万热度。 |
| `is_finished` | 是否完结；toplist 不带 exact 时没有。 |
| `rank` | 名次：toplist 是榜上第几名，search、search_suggest 是这一行在结果里的位置；从 1 开始。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/hongguo-api/search_suggest?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

### 常见问题

**调用时要不要提供红果短剧账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.60 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

**能把红果短剧接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>。

**用红果短剧数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到红果短剧的哪些数据？**

红果短剧有 4 个能力：搜短剧、短剧详情、短剧榜单、搜索联想词。每个能力的参数和返回字段见平台页 <https://everyinfra.com/hongguo-api?utm_source=github&utm_medium=example_repo&utm_campaign=hongguo-api>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search 重生 --out series.csv` | 2026-12-06 00:31 | 10 | $0.016000 |
| `python main.py series "<剧 ID>" --out series.json` | 2026-12-06 00:31 | 1 | $0.001597 |
| `python main.py toplist hot --out toplist.csv` | 2026-12-06 00:32 | 20 | $0.008000 |
| `python main.py suggest 总裁` | 2026-12-06 00:32 | 20 | $0.001597 |

`series_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "7713932101447322649",
  "title": "他只做创一代第五季",
  "episode_count": 119,
  "updated_episode_count": 119,
  "accessible_episode_count": 5,
  "tags": [
    "轻松搞笑",
    "反转",
    "大男主",
    "现代",
    "商界",
    "创业成长"
  ],
  "rating": 8.8,
  "rating_count": 1303,
  "bookmark_count": 132000,
  "like_count": 216000,
  "review_count": 281,
  "rating_scale": 10
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
