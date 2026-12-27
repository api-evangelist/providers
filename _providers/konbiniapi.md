---
access_model:
  confidence: high
  label: Freemium · Self-serve signup · 100 free credits
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - https://konbiniapi.com/pricing
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KonbiniAPI Agentic Access
  operation_count: 84
  slug: konbiniapi-agentic-access
  summary_line: 84 operations
api_count: 2
apis:
- baseURL: https://api.konbiniapi.com/v1
  baseurl_source: declared
  description: Ten Instagram endpoints covering profiles, posts, reels, tagged media, story highlights, post comments, location feeds and trending media search, normalized to ActivityStreams 2.0.
  name: KonbiniAPI Instagram API
  phrasing_intents:
  - id: instagramGetUser
    intent: Get an Instagram user's profile
    question: What bio and follower count does a public Instagram account have?
  - id: instagramGetUserPosts
    intent: List an Instagram user's posts
    question: How do I see the photos and videos a public Instagram account has posted?
  - id: instagramGetUserReels
    intent: List an Instagram user's reels
    question: Where can I see the reels a public Instagram account has posted?
  - id: instagramGetUserTagged
    intent: List posts where a user is tagged
    question: Which posts have a public Instagram account been tagged in?
  - id: instagramGetUserHighlights
    intent: List a user's story highlights
    question: What story highlights does a public Instagram account have?
  - id: instagramGetPost
    intent: Get an Instagram post
    question: How do I see the media, caption and engagement on a single Instagram post?
  - id: instagramGetPostComments
    intent: Get comments on an Instagram post
    question: How many comments does an Instagram post have, and who wrote them?
  - id: instagramSearchMedia
    intent: Search trending Instagram reels and videos
    question: What trending reels and videos are currently popular on Instagram?
  phrasing_ops: 10
  slug: konbiniapi-instagram-api
- baseURL: https://api.konbiniapi.com/v1
  baseurl_source: declared
  description: Twenty-one TikTok endpoints covering profiles, videos, likes, reposts, collections, stories, following and follower lists, live streams, comments and replies, WebVTT transcripts, hashtags, audio track
  name: KonbiniAPI TikTok API
  phrasing_intents:
  - id: tiktokGetUser
    intent: Get a TikTok user profile
    question: What is the bio, follower count and verification status of a TikTok user?
  - id: tiktokGetUserVideos
    intent: List a TikTok user's videos
    question: How do I get the latest videos from a TikTok user?
  - id: tiktokGetUserLikes
    intent: List videos a TikTok user liked
    question: What videos has a TikTok user liked?
  - id: tiktokGetUserReposts
    intent: List videos a TikTok user reposted
    question: Which videos has a TikTok user reposted?
  - id: tiktokGetUserCollections
    intent: List a TikTok user's video collections
    question: What playlists and mixes does a TikTok user have?
  - id: tiktokGetUserStories
    intent: List a TikTok user's active stories
    question: What stories are currently active for a TikTok user?
  - id: tiktokGetUserFollowing
    intent: List accounts a TikTok user follows
    question: Who is a TikTok user following?
  - id: tiktokGetUserFollowers
    intent: List the followers of a TikTok user
    question: Who are the followers of a TikTok account?
  phrasing_ops: 21
  slug: konbiniapi-tiktok-api
- baseURL: https://api.konbiniapi.com/v1
  baseurl_source: declared
  description: Seven X (Twitter) endpoints covering public profiles, user post timelines, the Highlights tab, single posts, and X Communities including community metadata, posts and media — all as visible to a logge
  name: KonbiniAPI X API
  phrasing_intents:
  - id: xGetUser
    intent: Get an X user's profile
    question: How do I see the bio and follower count of an X account?
  - id: xGetUserPosts
    intent: Get a user's public X posts
    question: How do I pull the public posts from an X profile as an unauthenticated visitor?
  - id: xGetUserHighlights
    intent: Get an X user's highlights
    question: What posts has an X user pinned in their highlights?
  - id: xGetPost
    intent: Get an X post
    question: How do I read the text, author and engagement of a public X post?
  - id: xGetCommunity
    intent: Get an X community
    question: How do I see the description, topic and member count of an X community?
  - id: xGetCommunityPosts
    intent: Get public posts from an X community
    question: What public posts are on an X community's timeline?
  - id: xGetCommunityMedia
    intent: Get an X community's media tab
    question: What media posts are on an X community's media tab?
  phrasing_ops: 7
  slug: konbiniapi-x-api
- baseURL: https://api.konbiniapi.com/v1
  baseurl_source: declared
  description: Twenty-two Reddit endpoints — the provider's deepest surface — covering users, subreddits and their structured rules, posts, comments and reply threads, duplicates and crossposts, site-wide feeds, thr
  name: KonbiniAPI Reddit API
  phrasing_intents:
  - id: redditGetUser
    intent: Get a Reddit user's profile
    question: What's the bio and verification status of a Reddit user?
  - id: redditGetUserPosts
    intent: List a Reddit user's posts
    question: What has a Reddit user posted publicly?
  - id: redditGetUserComments
    intent: List a Reddit user's comments
    question: What has a Reddit user commented on?
  - id: redditGetUserOverview
    intent: Get a Reddit user's mixed activity feed
    question: What has a Reddit user posted and commented on in one feed?
  - id: redditGetSubreddit
    intent: Get a subreddit's metadata
    question: What is the title, description and subscriber count of a subreddit?
  - id: redditGetSubredditPosts
    intent: List a subreddit's posts
    question: What posts are in a subreddit right now?
  - id: redditGetSubredditComments
    intent: List a subreddit's comments
    question: What comments are in a subreddit right now?
  - id: redditGetSubredditSticky
    intent: Get a subreddit's sticky posts
    question: Which posts are pinned to the top of a subreddit?
  phrasing_ops: 22
  slug: konbiniapi-reddit-api
- description: Hosted remote MCP server exposing one typed tool for every one of the 67 REST operations, over streamable HTTP with OAuth 2.1 (authorization code + PKCE) or a Bearer API key. Adds three MCP-only proje
  name: KonbiniAPI MCP Server
  slug: konbiniapi-mcp
- baseURL: https://api.konbiniapi.com/v1
  baseurl_source: declared
  description: LinkedIn data endpoints
  name: KonbiniAPI Linked In API
  phrasing_intents:
  - id: linkedinGetUser
    intent: Get a public LinkedIn profile
    question: What headline and job titles does a public LinkedIn member have?
  - id: linkedinGetUserArticles
    intent: Get a public LinkedIn member's articles
    question: What articles has a public LinkedIn member published?
  - id: linkedinGetUserPosts
    intent: Get a public LinkedIn member's posts
    question: What recent posts and shares has a public LinkedIn member made?
  - id: linkedinGetCompany
    intent: Get a public LinkedIn company page
    question: What is the description and employee count of a public LinkedIn company page?
  - id: linkedinGetCompanyPosts
    intent: Get recent posts from a company page
    question: What are the most recent posts from a public company page?
  - id: linkedinGetPost
    intent: Get a public LinkedIn post
    question: Who posted a given LinkedIn post and how many likes did it get?
  - id: linkedinGetPostTranscript
    intent: Get the caption transcript of a video post
    question: Where can I get the captions for a video post on LinkedIn?
  phrasing_ops: 7
  slug: konbiniapi-linked-in-api
- baseURL: https://api.konbiniapi.com
  baseurl_source: declared
  description: YouTube data endpoints
  name: KonbiniAPI YouTube API
  phrasing_intents:
  - id: youtubeGetChannel
    intent: Get a YouTube channel's profile
    question: What are the name, handle and subscriber count of a YouTube channel?
  - id: youtubeGetChannelAbout
    intent: Get a YouTube channel's About page
    question: What is the full description and country of a YouTube channel?
  - id: youtubeGetChannelVideos
    intent: List a YouTube channel's uploaded videos
    question: What videos has a YouTube channel uploaded?
  - id: youtubeGetChannelShorts
    intent: List a YouTube channel's Shorts
    question: What Shorts has a YouTube channel posted?
  - id: youtubeGetChannelStreams
    intent: List a YouTube channel's live and past streams
    question: Is a YouTube channel currently live?
  - id: youtubeGetChannelPlaylists
    intent: List a YouTube channel's playlists
    question: What playlists has a YouTube channel created?
  - id: youtubeGetChannelPosts
    intent: List a YouTube channel's community posts
    question: What community posts has a YouTube channel shared?
  - id: youtubeGetPlaylist
    intent: List the videos in a YouTube playlist
    question: What videos are in a YouTube playlist?
  phrasing_ops: 17
  slug: konbiniapi-youtube-api
artifact_total: 111
collections:
- collection_type: open
  name: Konbini Instagram API
  slug: open-konbiniapi-instagram-api
- collection_type: open
  name: Konbini LinkedIn API
  slug: open-konbiniapi-linkedin-api
- collection_type: open
  name: Konbini TikTok API
  slug: open-konbiniapi-tiktok-api
- collection_type: open
  name: Konbini X API
  slug: open-konbiniapi-x-api
- collection_type: open
  name: KonbiniAPI
  slug: open-konbiniapi
common:
- group: other
  href: https://artifacts.apis.io/konbiniapi/overlays/konbiniapi-linkedin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/konbiniapi-linkedin-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://konbiniapi.com/
- group: docs
  href: https://artifacts.apis.io/konbiniapi/openapi/_original/konbiniapi-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/konbiniapi-openapi.json
- group: agent
  href: https://artifacts.apis.io/konbiniapi/mcp/konbiniapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/konbiniapi-mcp.yml
- group: build
  href: https://artifacts.apis.io/konbiniapi/mcp/konbiniapi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/konbiniapi-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/konbiniapi/a2a/konbiniapi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/konbiniapi-a2a.yml
- group: agent
  href: https://artifacts.apis.io/konbiniapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/konbiniapi/llms/konbiniapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/konbiniapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/konbiniapi/well-known/konbiniapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/konbiniapi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/konbiniapi/well-known/konbiniapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/konbiniapi-security.txt
- group: auth
  href: https://artifacts.apis.io/konbiniapi/security/konbiniapi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/konbiniapi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/konbiniapi/security/konbiniapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/konbiniapi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/konbiniapi/security/konbiniapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/konbiniapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/konbiniapi/authentication/konbiniapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/konbiniapi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/konbiniapi/scopes/konbiniapi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/konbiniapi-scopes.yml
- group: design
  href: https://artifacts.apis.io/konbiniapi/conventions/konbiniapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/konbiniapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/konbiniapi/conformance/konbiniapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/konbiniapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/konbiniapi/errors/konbiniapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/konbiniapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/konbiniapi/lifecycle/konbiniapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/konbiniapi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/konbiniapi/changelog/konbiniapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/konbiniapi-changelog.yml
- group: design
  href: https://artifacts.apis.io/konbiniapi/data-model/konbiniapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/konbiniapi-data-model.yml
- group: build
  href: https://artifacts.apis.io/konbiniapi/packages/konbiniapi-packages.yml
  title: ''
  type: Packages
  url: packages/konbiniapi-packages.yml
- group: commercial
  href: https://artifacts.apis.io/konbiniapi/plans/konbiniapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/konbiniapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/konbiniapi/rate-limits/konbiniapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/konbiniapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/konbiniapi/finops/konbiniapi-finops.yml
  title: ''
  type: FinOps
  url: finops/konbiniapi-finops.yml
- group: agent
  href: https://artifacts.apis.io/konbiniapi/agentic-access/konbiniapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/konbiniapi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/konbiniapi/vocabulary/konbiniapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/konbiniapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/konbiniapi/rules/konbiniapi-rules.yml
  title: ''
  type: SpectralRules
  url: rules/konbiniapi-rules.yml
- group: design
  href: https://artifacts.apis.io/konbiniapi/json-ld/konbiniapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/konbiniapi-context.jsonld
- group: build
  href: https://artifacts.apis.io/konbiniapi/collections/konbiniapi.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/konbiniapi.postman_collection.json
- group: build
  href: https://artifacts.apis.io/konbiniapi/collections/konbiniapi.opencollection.json
  title: ''
  type: OpenCollection
  url: collections/konbiniapi.opencollection.json
- group: other
  href: https://artifacts.apis.io/konbiniapi/well-known/konbiniapi-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/konbiniapi-api-catalog.json
- group: build
  href: https://artifacts.apis.io/konbiniapi/well-known/konbiniapi-ai-plugin.json
  title: ''
  type: OpenAIPluginManifest
  url: well-known/konbiniapi-ai-plugin.json
- group: auth
  title: ''
  type: Authentication
  url: https://docs.konbiniapi.com/getting-started/authentication
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.konbiniapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.konbiniapi.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.konbiniapi.com/reference/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.konbiniapi.com/getting-started/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.konbiniapi.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://app.konbiniapi.com
- group: commercial
  title: ''
  type: Pricing
  url: https://konbiniapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://konbiniapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://konbiniapi.com/privacy
- group: other
  title: ''
  type: DPA
  url: https://konbiniapi.com/dpa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/konbiniapi
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/konbiniapi
- group: agent
  title: ''
  type: X-llms-txt
  url: https://docs.konbiniapi.com/llms.txt
- group: agent
  title: ''
  type: X-llms-full-txt
  url: https://docs.konbiniapi.com/llms-full.txt
- group: agent
  title: ''
  type: X-mcp
  url: https://mcp.konbiniapi.com
- group: operate
  title: ''
  type: Support
  url: mailto:hello@konbiniapi.com
- group: operate
  title: ''
  type: Contact
  url: mailto:hello@konbiniapi.com
- group: commercial
  href: https://artifacts.apis.io/konbiniapi/terms/konbiniapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/konbiniapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/konbiniapi/privacy/konbiniapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/konbiniapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/konbiniapi/eligibility/konbiniapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/konbiniapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/konbiniapi/ai-preferences/konbiniapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/konbiniapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/konbiniapi/data-license/konbiniapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/konbiniapi-data-license.yml
created: '2026-05-06'
description: KonbiniAPI is the social data layer for Instagram, TikTok, X, Reddit and LinkedIn, normalizing real-time public profile, post, video, comment, audio, community, subreddit, location and search data into a single consistent ActivityStreams 2.0 (W3C) shape. Sixty-seven endpoints are exposed through one Bearer-authenticated REST API and, one-for-one, through a hosted remote MCP (Model Context Protocol) server at mcp.konbiniapi.com with OAuth 2.1, so developers, AI agents and automation platforms can fetch normalized social data without managing platform-specific JSON quirks, TLS fingerprinting, sessions or pagination internals. Billing is a flat credit model — one successful request costs one credit, failed and upstream-error requests are refunded, and the provider publishes no rate limits at all.
examples:
- key_count: 4
  name: KonbiniAPI Instagramgethighlightstories Example
  slug: konbiniapi-instagramGetHighlightStories-example
- key_count: 4
  name: KonbiniAPI Instagramgetlocationposts Example
  slug: konbiniapi-instagramGetLocationPosts-example
- key_count: 4
  name: KonbiniAPI Instagramgetpost Example
  slug: konbiniapi-instagramGetPost-example
- key_count: 4
  name: KonbiniAPI Instagramgetpostcomments Example
  slug: konbiniapi-instagramGetPostComments-example
- key_count: 4
  name: KonbiniAPI Instagramgetuser Example
  slug: konbiniapi-instagramGetUser-example
- key_count: 4
  name: KonbiniAPI Instagramgetuserhighlights Example
  slug: konbiniapi-instagramGetUserHighlights-example
- key_count: 4
  name: KonbiniAPI Instagramgetuserposts Example
  slug: konbiniapi-instagramGetUserPosts-example
- key_count: 4
  name: KonbiniAPI Instagramgetuserreels Example
  slug: konbiniapi-instagramGetUserReels-example
- key_count: 4
  name: KonbiniAPI Instagramgetusertagged Example
  slug: konbiniapi-instagramGetUserTagged-example
- key_count: 4
  name: KonbiniAPI Instagramsearchmedia Example
  slug: konbiniapi-instagramSearchMedia-example
- key_count: 4
  name: KonbiniAPI Tiktokgetaudio Example
  slug: konbiniapi-tiktokGetAudio-example
- key_count: 4
  name: KonbiniAPI Tiktokgetaudiovideos Example
  slug: konbiniapi-tiktokGetAudioVideos-example
- key_count: 4
  name: KonbiniAPI Tiktokgetcollectionvideos Example
  slug: konbiniapi-tiktokGetCollectionVideos-example
- key_count: 4
  name: KonbiniAPI Tiktokgetcommentreplies Example
  slug: konbiniapi-tiktokGetCommentReplies-example
- key_count: 4
  name: KonbiniAPI Tiktokgettagvideos Example
  slug: konbiniapi-tiktokGetTagVideos-example
- key_count: 4
  name: KonbiniAPI Tiktokgetuser Example
  slug: konbiniapi-tiktokGetUser-example
- key_count: 4
  name: KonbiniAPI Tiktokgetusercollections Example
  slug: konbiniapi-tiktokGetUserCollections-example
- key_count: 4
  name: KonbiniAPI Tiktokgetuserfollowers Example
  slug: konbiniapi-tiktokGetUserFollowers-example
- key_count: 4
  name: KonbiniAPI Tiktokgetuserfollowing Example
  slug: konbiniapi-tiktokGetUserFollowing-example
- key_count: 4
  name: KonbiniAPI Tiktokgetuserlikes Example
  slug: konbiniapi-tiktokGetUserLikes-example
- key_count: 4
  name: KonbiniAPI Tiktokgetuserlive Example
  slug: konbiniapi-tiktokGetUserLive-example
- key_count: 4
  name: KonbiniAPI Tiktokgetuserreposts Example
  slug: konbiniapi-tiktokGetUserReposts-example
- key_count: 4
  name: KonbiniAPI Tiktokgetuserstories Example
  slug: konbiniapi-tiktokGetUserStories-example
- key_count: 4
  name: KonbiniAPI Tiktokgetuservideos Example
  slug: konbiniapi-tiktokGetUserVideos-example
- key_count: 4
  name: KonbiniAPI Tiktokgetvideo Example
  slug: konbiniapi-tiktokGetVideo-example
- key_count: 4
  name: KonbiniAPI Tiktokgetvideocomments Example
  slug: konbiniapi-tiktokGetVideoComments-example
- key_count: 4
  name: KonbiniAPI Tiktokgetvideotranscript Example
  slug: konbiniapi-tiktokGetVideoTranscript-example
- key_count: 4
  name: KonbiniAPI Tiktoksearchcontent Example
  slug: konbiniapi-tiktokSearchContent-example
- key_count: 4
  name: KonbiniAPI Tiktoksearchusers Example
  slug: konbiniapi-tiktokSearchUsers-example
- key_count: 4
  name: KonbiniAPI Tiktoksearchvideos Example
  slug: konbiniapi-tiktokSearchVideos-example
finops:
- has_sources: true
  method: searched
  name: KonbiniAPI Finops
  primary_unit: ''
  service_category: ''
  slug: konbiniapi-finops
  template: false
image: https://konbiniapi.com/konbini-logo.svg
json_schemas:
- name: InstagramAttachment
  property_count: 5
  slug: konbiniapi-instagram-attachment
- name: InstagramAudio
  property_count: 7
  slug: konbiniapi-instagram-audio
- name: InstagramCarouselItem
  property_count: 5
  slug: konbiniapi-instagram-carousel-item
- name: InstagramComment
  property_count: 9
  slug: konbiniapi-instagram-comment
- name: InstagramEmbeddedUser
  property_count: 8
  slug: konbiniapi-instagram-embedded-user
- name: InstagramHighlight
  property_count: 6
  slug: konbiniapi-instagram-highlight
- name: InstagramImage
  property_count: 2
  slug: konbiniapi-instagram-image
- name: InstagramImageWithDimensions
  property_count: 4
  slug: konbiniapi-instagram-image-with-dimensions
- name: InstagramLink
  property_count: 3
  slug: konbiniapi-instagram-link
- name: InstagramLocation
  property_count: 6
  slug: konbiniapi-instagram-location
- name: InstagramPost
  property_count: 23
  slug: konbiniapi-instagram-post
- name: InstagramStoryItem
  property_count: 10
  slug: konbiniapi-instagram-story-item
- name: InstagramTag
  property_count: 3
  slug: konbiniapi-instagram-tag
- name: TikTokAudio
  property_count: 14
  slug: konbiniapi-tik-tok-audio
- name: TikTokCollection
  property_count: 7
  slug: konbiniapi-tik-tok-collection
- name: TikTokComment
  property_count: 14
  slug: konbiniapi-tik-tok-comment
- name: TikTokEmbeddedUser
  property_count: 22
  slug: konbiniapi-tik-tok-embedded-user
- name: TikTokImage
  property_count: 4
  slug: konbiniapi-tik-tok-image
- name: TikTokLink
  property_count: 3
  slug: konbiniapi-tik-tok-link
- name: TikTokLiveStreamAttachment
  property_count: 8
  slug: konbiniapi-tik-tok-live-stream-attachment
- name: TikTokStoryAttachment
  property_count: 9
  slug: konbiniapi-tik-tok-story-attachment
- name: TikTokStory
  property_count: 19
  slug: konbiniapi-tik-tok-story
- name: TikTokTag
  property_count: 5
  slug: konbiniapi-tik-tok-tag
- name: TikTokVideoAttachmentHeaders
  property_count: 2
  slug: konbiniapi-tik-tok-video-attachment-headers
- name: TikTokVideoAttachment
  property_count: 9
  slug: konbiniapi-tik-tok-video-attachment
- name: TikTokVideo
  property_count: 22
  slug: konbiniapi-tik-tok-video
json_structures:
- name: KonbiniAPI Instagram Attachment Structure
  property_count: 0
  slug: konbiniapi-instagram-attachment-structure
- name: KonbiniAPI Instagram Audio Structure
  property_count: 0
  slug: konbiniapi-instagram-audio-structure
- name: KonbiniAPI Instagram Carousel Item Structure
  property_count: 0
  slug: konbiniapi-instagram-carousel-item-structure
- name: KonbiniAPI Instagram Comment Structure
  property_count: 0
  slug: konbiniapi-instagram-comment-structure
- name: KonbiniAPI Instagram Embedded User Structure
  property_count: 0
  slug: konbiniapi-instagram-embedded-user-structure
- name: KonbiniAPI Instagram Highlight Structure
  property_count: 0
  slug: konbiniapi-instagram-highlight-structure
- name: KonbiniAPI Instagram Image Structure
  property_count: 0
  slug: konbiniapi-instagram-image-structure
- name: KonbiniAPI Instagram Image With Dimensions Structure
  property_count: 0
  slug: konbiniapi-instagram-image-with-dimensions-structure
- name: KonbiniAPI Instagram Link Structure
  property_count: 0
  slug: konbiniapi-instagram-link-structure
- name: KonbiniAPI Instagram Location Structure
  property_count: 0
  slug: konbiniapi-instagram-location-structure
- name: KonbiniAPI Instagram Post Structure
  property_count: 0
  slug: konbiniapi-instagram-post-structure
- name: KonbiniAPI Instagram Story Item Structure
  property_count: 0
  slug: konbiniapi-instagram-story-item-structure
- name: KonbiniAPI Instagram Tag Structure
  property_count: 0
  slug: konbiniapi-instagram-tag-structure
- name: KonbiniAPI Tik Tok Audio Structure
  property_count: 0
  slug: konbiniapi-tik-tok-audio-structure
- name: KonbiniAPI Tik Tok Collection Structure
  property_count: 0
  slug: konbiniapi-tik-tok-collection-structure
- name: KonbiniAPI Tik Tok Comment Structure
  property_count: 0
  slug: konbiniapi-tik-tok-comment-structure
- name: KonbiniAPI Tik Tok Embedded User Structure
  property_count: 0
  slug: konbiniapi-tik-tok-embedded-user-structure
- name: KonbiniAPI Tik Tok Image Structure
  property_count: 0
  slug: konbiniapi-tik-tok-image-structure
- name: KonbiniAPI Tik Tok Link Structure
  property_count: 0
  slug: konbiniapi-tik-tok-link-structure
- name: KonbiniAPI Tik Tok Live Stream Attachment Structure
  property_count: 0
  slug: konbiniapi-tik-tok-live-stream-attachment-structure
- name: KonbiniAPI Tik Tok Story Attachment Structure
  property_count: 0
  slug: konbiniapi-tik-tok-story-attachment-structure
- name: KonbiniAPI Tik Tok Story Structure
  property_count: 0
  slug: konbiniapi-tik-tok-story-structure
- name: KonbiniAPI Tik Tok Tag Structure
  property_count: 0
  slug: konbiniapi-tik-tok-tag-structure
- name: KonbiniAPI Tik Tok Video Attachment Headers Structure
  property_count: 0
  slug: konbiniapi-tik-tok-video-attachment-headers-structure
- name: KonbiniAPI Tik Tok Video Attachment Structure
  property_count: 0
  slug: konbiniapi-tik-tok-video-attachment-structure
- name: KonbiniAPI Tik Tok Video Structure
  property_count: 0
  slug: konbiniapi-tik-tok-video-structure
jsonld:
- class_count: 25
  name: Konbiniapi Context
  property_count: 24
  slug: konbiniapi-context
layout: provider
mcp_servers:
- description: KonbiniAPI gives AI agents direct access to social media data — profiles, posts, videos, comments, and search results across Instagram, TikTok, X, Reddit and LinkedIn, normalized to ActivityStreams 2.
  name: KonbiniAPI MCP
  slug: konbiniapi-mcp
modified: '2026-08-13'
name: KonbiniAPI
nav: Providers
network: true
overview: 'KonbiniAPI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Instagram API, TikTok API, X API, and 4 more. Tagged areas include Social Media, Instagram, TikTok, X, and Reddit.


  The KonbiniAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  KonbiniAPI''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, signup flow, pricing, and 49 more developer resources.'
plans:
- name: KonbiniAPI Plans Pricing
  plan_count: 6
  slug: konbiniapi-plans-pricing
- name: KonbiniAPI Price Estimates
  plan_count: 0
  slug: konbiniapi-price-estimates
random_paper: 20
rate_limits:
- limit_count: 0
  name: KonbiniAPI Rate Limits
  slug: konbiniapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: KonbiniAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: konbiniapi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: KonbiniAPI API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 3
  slug: konbiniapi-rules
scopes:
- name: KonbiniAPI Scopes
  scope_count: 5
  slug: konbiniapi-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.04
      facet: regulatory
      mean: 13.3
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.27
  coverage:
    artifact_dirs: 41
    catalog_earned: 69.0
    catalog_earned_first_party: 12.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 79.6
    developer_ergonomics: 65.1
    discoverability: 81.7
    operational_transparency: 28.6
  previous_composite: 67.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/konbiniapi/konbiniapi-2026-06-20T184125.png
security:
- kind: authentication
  name: KonbiniAPI Authentication
  slug: konbiniapi-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: KonbiniAPI Domain Security
  slug: konbiniapi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: KonbiniAPI Vulnerability Disclosure
  slug: konbiniapi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: konbiniapi-creator-profile-lookup
  slug: konbiniapi-creator-profile-lookup
  url: https://artifacts.apis.io/konbiniapi/skills/konbiniapi-creator-profile-lookup.md
- name: Konbini Api
  slug: konbiniapi-konbini-api
  url: https://artifacts.apis.io/konbiniapi/skills/konbiniapi-konbini-api.md
- name: konbiniapi-reddit-community-listening
  slug: konbiniapi-reddit-community-listening
  url: https://artifacts.apis.io/konbiniapi/skills/konbiniapi-reddit-community-listening.md
- name: konbiniapi-tiktok-video-transcript
  slug: konbiniapi-tiktok-video-transcript
  url: https://artifacts.apis.io/konbiniapi/skills/konbiniapi-tiktok-video-transcript.md
slug: konbiniapi
tags:
- Social Media
- Instagram
- TikTok
- X
- Reddit
- LinkedIn
- ActivityStreams 2.0
- Web Scraping
- Data Extraction
- Public Data
- Influencer Marketing
- Social Listening
- Creator Tools
- MCP
- Agent Skills
- Agents
- A2A
website: https://konbiniapi.com/
---
