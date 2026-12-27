---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: UnifAPI Agentic Access
  operation_count: 345
  slug: unifapi-com-agentic-access
  summary_line: 345 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: 'Amazon creator storefronts: the creator''s profile, social links, lists, curations and trending picks with prices. Look up a storefront by its id.'
  name: UnifAPI Amazon API
  slug: unifapi-com-amazon-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Apple Music catalog search, plus artists, albums and songs by their Apple Music id.
  name: UnifAPI Apple Music API
  slug: unifapi-com-apple-music-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Bluesky profiles, a profile's posts, and single posts. Profiles are keyed by `username` (the handle).
  name: UnifAPI Bluesky API
  slug: unifapi-com-bluesky-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Headless browser rendering. Render any URL with JavaScript executed and get it back as Markdown, fully rendered HTML, a screenshot, or the page's link graph.
  name: UnifAPI Browser API
  slug: unifapi-com-browser-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Free email filter endpoints. Classify addresses and domains as business, free-provider, or invalid against a bundled free email provider list, flag role mailboxes, and sync the list itself. Every oper
  name: UnifAPI Email API
  slug: unifapi-com-email-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Live events search. Responses include individual events with title, dates, venue location, ticket links, and a description.
  name: UnifAPI Events API
  slug: unifapi-com-events-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Facebook pages and their posts, reels and events, post comments and transcripts, public groups, Marketplace listings, events and the Meta Ad Library.
  name: UnifAPI Facebook API
  slug: unifapi-com-facebook-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: 'AI answer visibility: live ChatGPT and Gemini answers, LLM mentions of a domain or keyword, the domains and pages AI answers cite most, and AI search volume.'
  name: UnifAPI Geo API
  slug: unifapi-com-geo-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: GitHub users and organizations with their repositories, pull requests, activity, followers and contribution graphs, plus trending repositories and developers. Users are keyed by `username`; repositori
  name: UnifAPI GitHub API
  slug: unifapi-com-github-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: 'Google Ads Transparency Center records: search advertisers, list the ads an advertiser runs, and look up a single ad.'
  name: UnifAPI Google Ads API
  slug: unifapi-com-google-ads-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Public-data Hacker News endpoints. Item, user, story-list, max-item, and update resources follow the official Hacker News API shape. Full-text search, comment threads, user submissions, comments and f
  name: UnifAPI Hacker News API
  slug: unifapi-com-hacker-news-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Live hotel search and detail. Responses include ranked hotel listings and full hotel profiles with class rating, guest reviews, images, and nightly prices.
  name: UnifAPI Hotels API
  slug: unifapi-com-hotels-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Public-data Instagram endpoints. Path keys use URL-visible slugs (`username` for users, `shortcode` for posts). `media_id` and `user_id` are surfaced on responses so callers can cache the mapping.
  name: UnifAPI Instagram API
  slug: unifapi-com-instagram-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Linktree pages with their links and social profiles. Pages are keyed by `username`.
  name: UnifAPI Linktree API
  slug: unifapi-com-linktree-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Live Local Finder search — the expanded local-pack listing. Responses include ranked local places with address, rating, phone, and booking links.
  name: UnifAPI Local API
  slug: unifapi-com-local-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Live local business search. Responses include ranked place listings with address, rating, category, phone, coordinates, and place id.
  name: UnifAPI Maps API
  slug: unifapi-com-maps-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Live news search. Responses include ranked news articles and top-stories blocks with publisher domain, snippet, image, and publish time.
  name: UnifAPI News API
  slug: unifapi-com-news-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Pinterest pins, pin search, a user's boards and the pins on a board.
  name: UnifAPI Pinterest API
  slug: unifapi-com-pinterest-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Reddit posts, comments, subreddits, users, feeds, trending searches and keyword search. Path keys use `username` for users, `subreddit_name` for subreddits, and `post_id` (the `t3_*` fullname) for pos
  name: UnifAPI Reddit API
  slug: unifapi-com-reddit-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Rumble channel videos, video search, video details, captions and comments.
  name: UnifAPI Rumble API
  slug: unifapi-com-rumble-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Live SEO optimization evidence endpoints. SERP and AI SERP responses include ranked result elements, target visibility, competitor domains, rich search features, People Also Ask context, AI answer cit
  name: UnifAPI Seo API
  slug: unifapi-com-seo-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Snapchat public profiles, Spotlight videos and their comments. Profiles are keyed by `username`.
  name: UnifAPI Snapchat API
  slug: unifapi-com-snapchat-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: SoundCloud profiles, a profile's tracks, and single tracks. Profiles are keyed by `username`.
  name: UnifAPI Soundcloud API
  slug: unifapi-com-soundcloud-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Spotify artists, albums and tracks by Spotify id, with followers, monthly listeners and play counts.
  name: UnifAPI Spotify API
  slug: unifapi-com-spotify-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Public Telegram channels and groups, a channel's posts, and single posts. Channels are keyed by `username`.
  name: UnifAPI Telegram API
  slug: unifapi-com-telegram-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Threads profiles, posts, replies and reposts, plus user and keyword search. Path keys use `username` for users and `post_id` for posts.
  name: UnifAPI Threads API
  slug: unifapi-com-threads-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Public-data TikTok endpoints. All identity-shaped responses use the canonical Video / User / Comment / Music / Hashtag / LiveRoom shapes.
  name: UnifAPI Tiktok API
  slug: unifapi-com-tiktok-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Truth Social profiles, a profile's posts, and single posts by URL. Profiles are keyed by `username`.
  name: UnifAPI Truth Social API
  slug: unifapi-com-truth-social-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Twitch channels with their videos and stream schedule, and clips by URL. Channels are keyed by `username`.
  name: UnifAPI Twitch API
  slug: unifapi-com-twitch-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Public-data Twitter / X endpoints. Public paths follow X-style `/x/...` semantics; use `username` for handle lookups, numeric X user `id` for user sub-resources, and tweet `id` for post lookups.
  name: UnifAPI X API
  slug: unifapi-com-x-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Yelp business search, business details, reviews and photos.
  name: UnifAPI Yelp API
  slug: unifapi-com-yelp-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Public-data YouTube endpoints (Web surface). Path keys use `channel_id` for channels and `video_id` for videos.
  name: UnifAPI YouTube API
  slug: unifapi-com-youtube-api
- baseURL: https://api.unifapi.com
  baseurl_source: declared
  description: Public-data LinkedIn endpoints. Path keys use LinkedIn URL slugs (`public_identifier` for users, `universal_name` for companies).
  name: UnifAPI Linked In API
  slug: unifapi-com-linked-in-api
artifact_total: 45
common:
- group: other
  href: https://artifacts.apis.io/unifapi-com/capabilities/unifapi-com-capability-edges.yml
  title: UnifAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/unifapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unifapi-com/agentic-access/unifapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unifapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/unifapi-com/plans/unifapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unifapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unifapi-com/rules/unifapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unifapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/unifapi-com/json-ld/unifapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unifapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/unifapi-com/vocabulary/unifapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unifapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unifapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unifapi-com/data-model/unifapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unifapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/unifapi-com/conventions/unifapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/unifapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/unifapi-com/conventions/unifapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unifapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/unifapi-com/authentication/unifapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unifapi-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/unifapi-com/lifecycle/unifapi-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/unifapi-com-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://unifapi.com/status.md
- group: design
  href: https://artifacts.apis.io/unifapi-com/lifecycle/unifapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unifapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unifapi-com/errors/unifapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unifapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unifapi-com/conformance/unifapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unifapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unifapi-com/llms/unifapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unifapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/unifapi-com/a2a/unifapi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/unifapi-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/unifapi-com/well-known/unifapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unifapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unifapi-com/hosts/unifapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unifapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unifapi-com/vendors/unifapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unifapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unifapi.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unifapi.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://unifapi.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://unifapi.com/apis/news
- group: start
  title: ''
  type: Login
  url: https://api.unifapi.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://unifapi.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://unifapi.com/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unifapi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.unifapi.com\
- group: docs
  title: ''
  type: APIReference
  url: https://unifapi.com/developers
- group: auth
  href: https://artifacts.apis.io/unifapi-com/security/unifapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unifapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unifapi.com/
created: '2026-11-27'
description: UnifAPI provides AI marketing agents that integrate with Claude, ChatGPT, and other LLMs to deliver read‑only public data across SEO, social media, local search, and more. Their platform offers a single MCP server with per‑record pricing, no separate LLM keys, and a growing catalog of agents for content strategy, influencer marketing, competitive intelligence, and industry‑specific use cases such as real‑estate, med‑spa, and dental marketing. Users can obtain an API key from the MCP portal and access endpoints for various social and advertising platforms, all delivered via a unified API surface.
image: https://unifapi.com/og/home.png
json_schemas:
- name: SeoBacklinksAnchorsRequest
  property_count: 13
  slug: unifapi-com-seo-backlinks-anchors-request
- name: SeoBacklinksDomainIntersectionRequest
  property_count: 15
  slug: unifapi-com-seo-backlinks-domain-intersection-request
- name: SeoBacklinksDomainPagesRequest
  property_count: 12
  slug: unifapi-com-seo-backlinks-domain-pages-request
- name: SeoBacklinksDomainPagesSummaryRequest
  property_count: 13
  slug: unifapi-com-seo-backlinks-domain-pages-summary-request
- name: SeoBacklinksPageIntersectionRequest
  property_count: 14
  slug: unifapi-com-seo-backlinks-page-intersection-request
- name: SeoBacklinksReferringNetworksRequest
  property_count: 14
  slug: unifapi-com-seo-backlinks-referring-networks-request
jsonld:
- class_count: 120
  name: Unifapi Com Context
  property_count: 332
  slug: unifapi-com-context
layout: provider
modified: '2026-11-27'
name: UnifAPI
nav: Providers
network: true
overview: 'UnifAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Amazon API, Apple Music API, Bluesky API, and 30 more. Tagged areas include Artificial Intelligence, Marketing, Agents, MCP, and SEO.


  The UnifAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UnifAPI''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 27 more developer resources.'
plans:
- name: UnifAPI Plans Pricing
  plan_count: 3
  slug: unifapi-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: UnifAPI API Rules
  rule_count: 73
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 7
  slug: unifapi-com-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.5
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 52.8
    discoverability: 85.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: UnifAPI Authentication
  slug: unifapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: UnifAPI Domain Security
  slug: unifapi-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: unifapi-com
tags:
- Artificial Intelligence
- Marketing
- Agents
- MCP
- SEO
website: https://unifapi.com/
---
