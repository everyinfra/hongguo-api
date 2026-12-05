#!/usr/bin/env bash
# 红果短剧 API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Hongguo Short Drama API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search 重生
#   bash examples/curl.sh series_detail "<series id>" # search 结果里的 id / the id from a search result
#   bash examples/curl.sh toplist hot                 # 榜单名 / a chart name
#   bash examples/curl.sh search_suggest 总裁
#
# 翻页：把响应里的 next_page_token 放进 params.page_token 再调一次，每页算一次调用。
# Next page: send the response's next_page_token back as params.page_token. Each page is one call.
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|series_detail|toplist|search_suggest> <value>"}
value=${2:?"value: a keyword, a series id or a chart name"}

case "$action" in
  search | search_suggest) params="{\"keyword\":\"$value\"}" ;;
  series_detail)           params="{\"url\":\"$value\"}" ;;
  toplist)                 params="{\"board\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, series_detail, toplist or search_suggest)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"hongguo\",\"action\":\"$action\",\"params\":$params}"
echo
