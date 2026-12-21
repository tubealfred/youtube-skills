# TubeAlfred tools for Claude

These 34 read-only tools reflect the 2026-08-18 TubeAlfred catalog. Use only tools available on this plugin's connection. Inputs ending in `?` are optional.

| Tool | Inputs | Cost |
| --- | --- | --- |
| `youtube_channel_about` | `channel_id`, `fields?` | 1 credit per call |
| `youtube_channel_community` | `channel_id`, `continuation_token?` | 1 credit per call |
| `youtube_channel_community_page` | `channel_id`, `continuation_token` | 1 credit per call |
| `youtube_channel_get` | `channel_id`, `fields?` | 1 credit per call |
| `youtube_channel_playlists` | `channel_id`, `continuation_token?` | 1 credit per call |
| `youtube_channel_playlists_page` | `channel_id`, `continuation_token` | 1 credit per call |
| `youtube_channel_shorts` | `channel_id`, `continuation_token?` | 1 credit per call |
| `youtube_channel_shorts_page` | `channel_id`, `continuation_token` | 1 credit per call |
| `youtube_channel_streams` | `channel_id`, `continuation_token?` | 1 credit per call |
| `youtube_channel_streams_page` | `channel_id`, `continuation_token` | 1 credit per call |
| `youtube_channel_videos` | `channel_id`, `continuation_token?` | 1 credit per call |
| `youtube_channel_videos_page` | `channel_id`, `continuation_token` | 1 credit per call |
| `youtube_channels_batch` | `ids`, `fields?` | 1 credit per successfully resolved ID (up to 50 IDs per call) |
| `youtube_comments_list` | `video_id`, `count?` (1–100), `sort?` (`top`, `newest`) | 0 credits when empty; otherwise 1 credit per 20 comments (100 comment minimum, ≥ 5 credits per call) |
| `youtube_comments_page` | `video_id`, `continuation_token`, `count?` (1–100) | 0 credits when empty; otherwise 1 credit per 20 comments (100 comment minimum, ≥ 5 credits per call) |
| `youtube_playlist_get` | `playlist_id`, `continuation_token?` | 1 credit per call |
| `youtube_playlist_metadata` | `playlist_id` | 1 credit per call |
| `youtube_playlist_page` | `playlist_id`, `continuation_token` | 1 credit per call |
| `youtube_related_videos` | `video_id`, `continuation_token?` | 1 credit per call |
| `youtube_related_videos_page` | `video_id`, `continuation_token` | 1 credit per call |
| `youtube_replies_list` | `video_id`, `comment_id`, `count?` (1–100), `sort?` (`top`, `newest`) | 0 credits when empty; otherwise 1 credit per 20 comments (100 comment minimum, ≥ 5 credits per call) |
| `youtube_replies_page` | `video_id`, `comment_id`, `continuation_token`, `count?` (1–100) | 0 credits when empty; otherwise 1 credit per 20 comments (100 comment minimum, ≥ 5 credits per call) |
| `youtube_search_hashtag` | `hashtag`, `continuation_token?` | 1 credit per call |
| `youtube_search_hashtag_page` | `hashtag`, `continuation_token` | 1 credit per call |
| `youtube_search_page` | `query`, `continuation_token`, `channel_id?`, `upload_date?` (`all`, `today`, `week`, `month`, `year`), `duration?` (`all`, `under_three_mins`, `three_to_twenty_mins`, `over_twenty_mins`), `sort?` (`relevance`, `popularity`), `type?` (`all`, `video`, `shorts`, `channel`, `playlist`, `movie`), `features?`, `live?`, `shorts?` | 1 credit per call |
| `youtube_search_query` | `query`, `continuation_token?`, `channel_id?`, `upload_date?` (`all`, `today`, `week`, `month`, `year`), `duration?` (`all`, `under_three_mins`, `three_to_twenty_mins`, `over_twenty_mins`), `sort?` (`relevance`, `popularity`), `type?` (`all`, `video`, `shorts`, `channel`, `playlist`, `movie`), `features?`, `live?`, `shorts?` | 1 credit per call |
| `youtube_search_suggest` | `q`, `prev?` | 1 credit per call |
| `youtube_trending` | — | 1 credit per call |
| `youtube_trending_shorts` | — | 1 credit per call |
| `youtube_url_resolve` | `url` | 1 credit per call |
| `youtube_video_enhanced` | `video_id`, `fields?` | 1 credit per call |
| `youtube_video_get` | `video_id`, `fields?` | 1 credit per call |
| `youtube_video_transcript` | `video_id`, `language?`, `kind?` (`manual`, `auto`, `any`) | 0 credits when captions are unavailable; otherwise 1 credit per call |
| `youtube_videos_batch` | `ids`, `fields?` | 1 credit per successfully resolved ID (up to 50 IDs per call) |

Each additional page is a separate call. Keep the original filters and use the returned continuation token only for its original query or resource. Stop at the agreed limit.

Before each comment or reply call, including pages and retries, state the minimum charge for a nonempty result and ask for confirmation. Keep successful batch items and report any unresolved IDs separately.
