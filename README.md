# TubeAlfred YouTube

Use these 15 skills to research YouTube videos, channels, playlists, comments and search results. Claude can summarize available captions with timestamps, compare recent uploads and show which evidence supports an audit.

## Try a request

- “Summarize the captions for this YouTube video and cite three timestamps.” Include a video link.
- “List the first page of this playlist in order and tell me whether more entries are available.” Include a playlist link.
- “Compare the five latest uploads from each of these channels by topic and format.” Include both channel handles.

## Connection and data use

When Claude prompts you, sign in at `tubealfred.com`, choose your team and approve read access (`youtube.read`). Claude manages OAuth. The skills use the [TubeAlfred connection](https://mcp.tubealfred.com/) for read-only lookups. They send the YouTube identifiers or URLs, search terms, filters and pagination inputs needed for your request. TubeAlfred returns the requested records and available billing information. The skills have no shell commands, background jobs or alternate HTTP client.

TubeAlfred retrieves YouTube data on its servers. Some operations, including caption discovery, can use undocumented YouTube interfaces outside the public YouTube Data API. If you require an official API source exclusively, these skills cannot meet that requirement. Signing in to TubeAlfred does not grant permission to reproduce other people’s content.

## Credits and missing results

Most lookups cost one TubeAlfred credit. Each comment or reply call requests up to 100 records and costs at least five credits for a nonempty page. Claude asks before each such call, including retries. Empty comment or reply results and unavailable captions cost zero. See the [tool catalog](skills/youtube-full/references/tool-catalog.md) for details.

If a tool is missing or access is denied, check the TubeAlfred connection and permissions in Claude. Never paste credentials into chat. If credits run out, the skills stop paid calls. If captions or other requested fields are missing, the answer identifies the gap.

[TubeAlfred](https://tubealfred.com) · [Privacy policy](https://tubealfred.com/privacy) · [Source repository](https://github.com/tubealfred/youtube-skills)
