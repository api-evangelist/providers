---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 251
  human_in_the_loop: 10
  name: Wowza Agentic Access
  operation_count: 491
  slug: wowza-agentic-access
  summary_line: 491 operations · 251 acting · 10 human-in-the-loop
api_count: 2
apis:
- description: Native Java API for extending and customizing the Wowza Streaming Engine media server via server listeners, application modules, HTTP providers, and Media Reader/Writer plugins. The Java API is the fo
  name: Wowza Streaming Engine Java API
  slug: wowza-streaming-engine-java-api
- description: Commercial-grade HTML5 video player with iOS, tvOS, and Android SDKs, DRM (Widevine, FairPlay, PlayReady), ad insertion, real-time streaming at scale plugin support, and 30+ modular plugins. Ships sta
  name: Wowza Flowplayer
  slug: wowza-flowplayer
- description: Wowza GoCoder broadcasting SDK for iOS and Android — capture, encode, and stream live video and audio from mobile devices directly to Wowza Streaming Engine or Wowza Video. Official sample repositorie
  name: Wowza GoCoder SDK
  slug: wowza-gocoder-sdk
- description: WebRTC-based SDK for delivering sub-second-latency live streams at scale through the Wowza Real-Time Streaming service. Public documentation repo and WebRTC sample applications are hosted in the Wowza
  name: Wowza Real-Time Streaming SDK
  slug: wowza-real-time-streaming-sdk
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to using advanced token authentication, known in Wowza Video as a default playback token behavior option, with videos. Use token authentication when distributing valuable or sensiti
  name: Wowza Advanced Token Authentication API
  slug: wowza-advanced-token-authentication-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to engagement analytics for a VOD stream.
  name: Wowza Analytics Engagement API
  slug: wowza-analytics-engagement-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to ingest analytics for a live stream.
  name: Wowza Analytics Ingest API
  slug: wowza-analytics-ingest-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to popularity analytics.
  name: Wowza Analytics Popularity API
  slug: wowza-analytics-popularity-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to viewer analytics.
  name: Wowza Analytics Viewers API
  slug: wowza-analytics-viewers-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Applications API from Wowza — 69 operation(s) for applications.
  name: Wowza Applications API
  slug: wowza-applications-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>assets</strong> operations are deprecated in 2.0. Use the <strong>/videos</strong> endpoints instead.</blockquote> Operations related to assets, which are created through the `
  name: Wowza Assets API
  slug: wowza-assets-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to categorizing videos.
  name: Wowza Categories API
  slug: wowza-categories-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to clipping and stitching videos and live streams.
  name: Wowza Clipping API
  slug: wowza-clipping-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to live streams. A live stream is a single, linear video broadcast. You broadcast a live stream by receiving encoded source video into the Wowza Video service and letting Wowza Vide
  name: Wowza Live Streams API
  slug: wowza-live-streams-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Machine Stats API from Wowza — 2 operation(s) for machine stats.
  name: Wowza Machine Stats API
  slug: wowza-machine-stats-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>player</strong> operations are deprecated in 2.0. Create and update player configurations in the user interface. Any values you send using the <strong>player</strong> operation
  name: Wowza Players API
  slug: wowza-players-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to quality of experience metrics.
  name: Wowza Quality Of Experience API
  slug: wowza-quality-of-experience-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>recordings</strong> operations are deprecated in 2.0. Use the <strong>/videos</strong> endpoints instead.</blockquote> Operations related to recordings, which are created throu
  name: Wowza Recordings API
  slug: wowza-recordings-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The REST information API from Wowza — 1 operation(s) for rest information.
  name: Wowza REST information API
  slug: wowza-rest-information-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to schedules. Schedules allow you to automatically start or stop a live stream or transcoder at a predetermined date and time. You can configure a schedule to start and/or stop a li
  name: Wowza Schedules API
  slug: wowza-schedules-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Licenses API from Wowza — 1 operation(s) for server licenses.
  name: Wowza Server Licenses API
  slug: wowza-server-licenses-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Listeners API from Wowza — 1 operation(s) for server listeners.
  name: Wowza Server Listeners API
  slug: wowza-server-listeners-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server log4j system API from Wowza — 3 operation(s) for server log4j system.
  name: Wowza Server log4j system API
  slug: wowza-server-log4j-system-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server MediaCache API from Wowza — 8 operation(s) for server mediacache.
  name: Wowza Server MediaCache API
  slug: wowza-server-mediacache-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server MediaCache Version 3 API from Wowza — 6 operation(s) for server mediacache version 3.
  name: Wowza Server MediaCache Version 3 API
  slug: wowza-server-mediacache-version-3-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server MediaCasters API from Wowza — 2 operation(s) for server mediacasters.
  name: Wowza Server MediaCasters API
  slug: wowza-server-mediacasters-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Monitoring API from Wowza — 2 operation(s) for server monitoring.
  name: Wowza Server Monitoring API
  slug: wowza-server-monitoring-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Publishers API from Wowza — 2 operation(s) for server publishers.
  name: Wowza Server Publishers API
  slug: wowza-server-publishers-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Publishers Version 3 API from Wowza — 2 operation(s) for server publishers version 3.
  name: Wowza Server Publishers Version 3 API
  slug: wowza-server-publishers-version-3-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Status API from Wowza — 1 operation(s) for server status.
  name: Wowza Server Status API
  slug: wowza-server-status-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Transcoder API from Wowza — 1 operation(s) for server transcoder.
  name: Wowza Server Transcoder API
  slug: wowza-server-transcoder-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Tuning API from Wowza — 1 operation(s) for server tuning.
  name: Wowza Server Tuning API
  slug: wowza-server-tuning-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Users API from Wowza — 2 operation(s) for server users.
  name: Wowza Server Users API
  slug: wowza-server-users-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Servers Configuration API from Wowza — 12 operation(s) for servers configuration.
  name: Wowza Servers Configuration API
  slug: wowza-servers-configuration-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>storage</strong> operations are deprecated in 2.0. Operations related to peak and current storage for an account.
  name: Wowza Storage API
  slug: wowza-storage-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: 'Operations related to stream sources. You can create a Wowza stream source and associate it to a live stream or transcoder. ### Wowza Stream Sources When you set up a Wowza stream source with a live s'
  name: Wowza Stream Sources API
  slug: wowza-stream-sources-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: 'Operations related to stream targets. A stream target is a destination for a stream. Stream targets can be Wowza Video edge resources; custom, external destinations, target destinations. ### Wowza CDN'
  name: Wowza Stream Targets API
  slug: wowza-stream-targets-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: 'Operations related to transcoders, output renditions, and output stream targets. ### Transcoders Wowza Video transcoders allow you to customize transcoding processes by creating transcoders that are o'
  name: Wowza Transcoders API
  slug: wowza-transcoders-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to stream analytics for an account.
  name: Wowza Usage Account API
  slug: wowza-usage-account-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to stream target analytics, including CDN usage and viewer data.
  name: Wowza Usage API
  slug: wowza-usage-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to real-time streams analytics.
  name: Wowza Usage Real Time Streams API
  slug: wowza-usage-real-time-streams-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to transcoder analytics.
  name: Wowza Usage Transcoders API
  slug: wowza-usage-transcoders-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>VOD stream</strong> operations are deprecated in 2.0. Operations related to video on demand (VOD) stream analytics.
  name: Wowza Usage Vod Streams API
  slug: wowza-usage-vod-streams-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to uploading and categorizing videos.
  name: Wowza Videos API
  slug: wowza-videos-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Virtual Hosts API from Wowza — 42 operation(s) for virtual hosts.
  name: Wowza Virtual Hosts API
  slug: wowza-virtual-hosts-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>VOD stream</strong> operations are deprecated in 2.0. Use the <strong>/videos</strong> endpoints instead.</blockquote> Operations related to video on demand (VOD) streams, whic
  name: Wowza Vod Streams API
  slug: wowza-vod-streams-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Webhooks API from Wowza — 6 operation(s) for webhooks.
  name: Wowza Webhooks API
  slug: wowza-webhooks-api
- baseURL: https://www.wowza.com/video/player
  baseurl_source: declared
  description: Operations related to Real-Time Streaming at Scale. If your audience is fewer than 300 viewers or you want to deliver a stream in near real time alongside other delivery protocols, use our WebRTC solu
  name: Wowza Realtime API
  slug: wowza-realtime-api
artifact_total: 145
collections:
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication API
  slug: open-wowza-advanced-token-authentication-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication analytics_engagement API
  slug: open-wowza-analytics-engagement-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication analytics_ingest API
  slug: open-wowza-analytics-ingest-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication analytics_popularity API
  slug: open-wowza-analytics-popularity-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication analytics_viewers API
  slug: open-wowza-analytics-viewers-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Applications API
  slug: open-wowza-applications-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication assets API
  slug: open-wowza-assets-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication categories API
  slug: open-wowza-categories-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication clipping API
  slug: open-wowza-clipping-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication live_streams API
  slug: open-wowza-live-streams-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Machine Stats API
  slug: open-wowza-machine-stats-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication players API
  slug: open-wowza-players-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication quality_of_experience API
  slug: open-wowza-quality-of-experience-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication real_time API
  slug: open-wowza-real-time-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication recordings API
  slug: open-wowza-recordings-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication REST information API
  slug: open-wowza-rest-information-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication schedules API
  slug: open-wowza-schedules-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Licenses API
  slug: open-wowza-server-licenses-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Listeners API
  slug: open-wowza-server-listeners-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server log4j system API
  slug: open-wowza-server-log4j-system-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server MediaCache API
  slug: open-wowza-server-mediacache-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server MediaCache Version 3 API
  slug: open-wowza-server-mediacache-version-3-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server MediaCasters API
  slug: open-wowza-server-mediacasters-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Monitoring API
  slug: open-wowza-server-monitoring-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Publishers API
  slug: open-wowza-server-publishers-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Publishers Version 3 API
  slug: open-wowza-server-publishers-version-3-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Status API
  slug: open-wowza-server-status-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Transcoder API
  slug: open-wowza-server-transcoder-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Tuning API
  slug: open-wowza-server-tuning-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Users API
  slug: open-wowza-server-users-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Servers Configuration API
  slug: open-wowza-servers-configuration-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication storage API
  slug: open-wowza-storage-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication stream_sources API
  slug: open-wowza-stream-sources-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication stream_targets API
  slug: open-wowza-stream-targets-api
- collection_type: open
  name: Wowza Streaming Engine REST API
  slug: open-wowza-streaming-engine
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication transcoders API
  slug: open-wowza-transcoders-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication usage_account API
  slug: open-wowza-usage-account-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication usage API
  slug: open-wowza-usage-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication usage_real_time_streams API
  slug: open-wowza-usage-real-time-streams-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication usage_transcoders API
  slug: open-wowza-usage-transcoders-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication usage_vod_streams API
  slug: open-wowza-usage-vod-streams-api
- collection_type: open
  name: Wowza Video REST API Reference Documentation
  slug: open-wowza-video
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication videos API
  slug: open-wowza-videos-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Virtual Hosts API
  slug: open-wowza-virtual-hosts-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication vod_streams API
  slug: open-wowza-vod-streams-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Webhooks API
  slug: open-wowza-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/wowza/rate-limits/wowza-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wowza-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wowza.com/pricing
- group: commercial
  href: https://artifacts.apis.io/wowza/plans/wowza-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wowza-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.wowza.com/
- group: other
  href: https://artifacts.apis.io/wowza/capabilities/wowza-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/wowza-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wowza/agentic-access/wowza-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wowza-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wowza/security/wowza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wowza-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wowza/authentication/wowza-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wowza-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.wowza.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wowza.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wowza.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.wowza.com/docs/wowza-developer-apis-and-sdks
- group: docs
  title: ''
  type: APIReference
  url: https://developer.wowza.com/docs/wowza-video/api/video/openapi
- group: start
  title: ''
  type: Signup
  url: https://www.wowza.com/free-trial
- group: start
  title: ''
  type: Console
  url: https://cloud.wowza.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wowza.com/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wowza.com/pricing/video
- group: commercial
  title: ''
  type: Pricing
  url: https://store.wowza.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wowza.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wowza.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wowza.com
- group: operate
  title: ''
  type: Support
  url: https://support.wowza.com/hc
- group: operate
  title: ''
  type: Forums
  url: https://www.wowza.com/community/index.html
- group: company
  title: ''
  type: Blog
  url: https://www.wowza.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.wowza.com/docs/wowza-video-release-notes
- group: company
  title: ''
  type: About
  url: https://www.wowza.com/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WowzaMediaSystems
- group: build
  title: ''
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wowza-video-api-demos-postman
- group: build
  title: ''
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wse-rest-library-php
- group: build
  title: ''
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wsc-sdk-java
- group: build
  title: ''
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wsc-sdk-ruby
- group: build
  title: ''
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wsc-api-examples-ruby
- group: build
  title: ''
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wowza-streaming-engine-mcp
- group: build
  title: ''
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wowza-video-intelligence-framework
- group: build
  title: ''
  type: SDKs
  url: https://github.com/WowzaMediaSystems/dev-guides
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wowza-media-systems
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wowzamedia
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/WowzaMediaSystems
- group: commercial
  href: https://artifacts.apis.io/wowza/terms/wowza-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wowza-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wowza/privacy/wowza-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wowza-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wowza/eligibility/wowza-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wowza-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wowza/data-license/wowza-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wowza-data-license.yml
created: '2026-05-25'
description: Wowza is a Denver, Colorado-based video streaming infrastructure provider that has been simplifying live and on-demand streaming since 2007. The platform spans three flagship products — Wowza Streaming Engine (a self-hosted, on-prem/cloud/edge media server supporting RTMP, RTSP, SRT, WebRTC, HLS, and MPEG-DASH), Wowza Video (a fully managed, cloud-based streaming platform with a v2.0 REST API for live streams, transcoders, stream sources, stream targets, schedules, real-time streams, videos, categories, viewer analytics, ingest data, engagement, popularity, and quality-of-experience monitoring), and Wowza Flowplayer (a commercial-grade HTML5 video player with iOS, tvOS, and Android SDKs, DRM, ad insertion, and 30+ modular plugins). Wowza powers over 200,000 streaming instances across 140 countries, serving security and surveillance, law enforcement, government and defense, sports and live events, smart cities, industrial monitoring, healthcare, and OTT customers. Developer surface
  includes a public OpenAPI 3.0 specification for Wowza Video, a Swagger-derived OpenAPI 3.0 specification for Wowza Streaming Engine's REST API (default base http://localhost:8087), a Java API for extending Streaming Engine via plugins, a Wowza IDE, Postman collections, and a large public WowzaMediaSystems GitHub organization of plugins, modules, sample apps, and language SDKs.
features:
- description: Wowza Streaming Engine runs on prem, in the cloud, hybrid, or at the edge with full operator control.
  name: Self-Hosted Media Server
- description: Wowza Video is a fully managed live and VOD streaming platform with REST API control.
  name: Managed Cloud Streaming
- description: RTMP, RTSP, SRT, WebRTC, HLS, MPEG-DASH ingest and delivery across both Engine and Video products.
  name: Broad Protocol Support
- description: WebRTC-based Wowza Real-Time Streaming delivers sub-second latency at scale.
  name: Sub-Second Real-Time Streaming
- description: GPU-accelerated transcoding for ABR ladders, format conversion, and packaging into HLS and MPEG-DASH.
  name: Live and On-Demand Transcoding
- description: Restream to YouTube, Facebook, Twitch, Akamai, AWS Elemental MediaStore, custom CDNs, and SRT endpoints.
  name: Stream Targets and Push Publishing
- description: Commercial-grade HTML5 player with iOS, tvOS, and Android SDKs, DRM, ads, and 30+ plugins.
  name: Wowza Flowplayer HTML5 Player
- description: Live DVR window plus automatic live-to-VOD archiving for replays and clipping workflows.
  name: nDVR and Live-to-VOD
- description: First-class webhook events from both Wowza Streaming Engine and Wowza Video for stream lifecycle, transcoder, and analytics signals.
  name: Webhooks
- description: Wowza Video exposes ingest, engagement, popularity, viewer, and quality-of-experience analytics via REST.
  name: Viewer and QoE Analytics
- description: Streaming Engine Java API plus a Wowza IDE for building custom server listeners, application modules, HTTP providers, and media reader/writer plugins.
  name: Java Plugin Framework
- description: Wowza ships official Postman collections, a public OpenAPI 3.0 spec for Wowza Video, and a Swagger-derived OpenAPI 3.0 spec for the Streaming Engine REST API.
  name: Postman and Swagger Tooling
- description: Open-source MCP server enabling AI agents to control Wowza Streaming Engine via the Model Context Protocol.
  name: Wowza Streaming Engine MCP
- description: Plugin framework for integrating AI/ML inference (ASR, captions, object detection, ONVIF) into the streaming pipeline.
  name: Video Intelligence Framework
finops:
- has_sources: true
  method: derived
  name: Wowza Finops
  primary_unit: instance
  service_category: ''
  slug: wowza-finops
  template: false
image: https://www.wowza.com/wp-content/themes/wowza/assets/img/wowza-favicon.svg
integrations:
- description: Push Publishing profiles, signed token validation, and HLS Akamai targets are first-class.
  name: Akamai
- description: Streaming Engine S3 upload plugin and AWS-region Wowza Video deployments.
  name: AWS S3
- description: Standard CDN target for Wowza Video and Streaming Engine output.
  name: Amazon CloudFront
- description: Native restreaming/push-publishing target.
  name: YouTube Live
- description: Native restreaming/push-publishing target.
  name: Facebook Live
- description: Native restreaming/push-publishing target.
  name: Twitch
- description: Official Postman collections for both Wowza Video and Streaming Engine REST APIs.
  name: Postman
- description: Official OpenAPI 3.0 specs published for Wowza Video and Wowza Streaming Engine.
  name: Swagger / OpenAPI
- description: First-class SRT ingest and egress support for low-latency contribution.
  name: SRT Alliance
- description: WSE plugin for ingesting ONVIF IP camera streams in surveillance deployments.
  name: ONVIF
- description: WSE caption handler plugins that generate captions via Azure Speech Services or OpenAI Whisper.
  name: Azure Speech and OpenAI Whisper
- description: Official Wowza Streaming Engine MCP server lets AI agents drive Engine via MCP.
  name: Model Context Protocol (MCP)
- description: WSE analytics plugin reports streaming statistics into Google Analytics.
  name: Google Analytics
layout: provider
modified: '2026-05-25'
name: Wowza
nav: Providers
network: true
overview: 'Wowza publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Advanced Token Authentication API, Analytics Engagement API, Analytics Ingest API, and 45 more. Tagged areas include Video, Streaming, Live Streaming, Video-on-Demand, and Transcoding.


  The Wowza catalog on APIs.io includes 1 Spectral governance ruleset.


  Wowza''s developer surface includes pricing, authentication, developer portal, documentation, API reference, signup flow, developer console, and 35 more developer resources.'
plans:
- name: Wowza Plans Pricing
  plan_count: 3
  slug: wowza-plans-pricing
- name: Wowza Price Estimates
  plan_count: 0
  slug: wowza-price-estimates
random_paper: 22
rate_limits:
- limit_count: 0
  name: Wowza Rate Limits
  slug: wowza-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Wowza API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 13
  slug: wowza-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.03
  coverage:
    artifact_dirs: 26
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 81.0
    discoverability: 64.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 56.8
      total: 44
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wowza/wowza-2026-06-20T201630.png
security:
- kind: authentication
  name: Wowza Authentication
  slug: wowza-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Wowza Domain Security
  slug: wowza-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wowza
solutions:
- description: Self-hosted media server licensed monthly, annually, or as a one-time perpetual purchase for on-prem, cloud, hybrid, and edge deployment.
  name: Wowza Streaming Engine
- description: Fully managed cloud streaming platform with REST API, hosted Flowplayer, transcoders, stream targets, real-time streaming, and analytics.
  name: Wowza Video
- description: Combined Wowza Streaming Engine and Wowza Video deployment for flexible hybrid topologies.
  name: Wowza Hybrid Cloud
- description: Standalone HTML5 video player with SDKs, DRM, ads, and plugins — bundled with Wowza Video or sold separately.
  name: Wowza Flowplayer
- description: WebRTC-based sub-second latency live streaming service for interactive applications.
  name: Wowza Real-Time Streaming
- description: Custom deployment, integration, and Wowza Streaming Engine plugin development engagements.
  name: Professional Services
tags:
- Video
- Streaming
- Live Streaming
- Video-on-Demand
- Transcoding
- Media Server
- RTMP
- RTSP
- SRT
- WebRTC
- HLS
- MPEG-DASH
- Real-Time Streaming
- Low Latency
- Video Player
- HTML5 Player
- DRM
- CDN
- Video Analytics
- QoE
- Webhook
- Edge
- Surveillance
- OTT
use_cases:
- description: 24/7 live monitoring for security operations, law enforcement, and physical security with RTSP ingest.
  name: Security and Video Surveillance
- description: Mission-critical streaming for defense, intelligence, and government agencies — including tactical and ISR workflows.
  name: Government and Defense
- description: Low-latency live event production and distribution, including auction, betting, and interactive sports use cases.
  name: Sports and Live Events
- description: VOD and live OTT services with ABR delivery, DRM, and analytics.
  name: OTT Streaming
- description: Edge-deployed media servers for traffic, infrastructure, and industrial IoT camera feeds.
  name: Smart Cities and Industrial Monitoring
- description: Secure live and recorded video for telemedicine, surgical observation, and medical education.
  name: Healthcare and Telemedicine
- description: WebRTC-powered sub-second video for auctions, gaming, fitness, and two-way interactive experiences.
  name: Interactive and Real-Time Apps
- description: SRT contribution feeds, contribution-to-CDN workflows, and live-to-VOD archiving for broadcasters.
  name: Broadcasting and Media
- description: Live lectures, recorded course content, and interactive classroom video.
  name: Education and E-Learning
- description: Multi-platform restreaming and on-prem capture for religious organizations.
  name: Houses of Worship
website: https://www.wowza.com/
---
