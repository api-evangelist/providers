---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Openhandle Agentic Access
  operation_count: 109
  slug: openhandle-agentic-access
  summary_line: 109 operations
api_count: 1
apis:
- baseURL: https://api.openhandle.dev
  baseurl_source: declared
  description: The Instagram API from Openhandle — 43 operation(s) for instagram.
  name: Openhandle Instagram API
  phrasing_intents:
  - id: Instagram_comment_likers_list
    intent: List who liked an Instagram comment
    question: Who liked a specific Instagram comment?
  - id: instagramHashtagGet
    intent: Get an Instagram hashtag
    question: What does a specific Instagram hashtag contain?
  - id: instagramHashtagPostsList
    intent: List posts for an Instagram hashtag
    question: Which Instagram posts use a given hashtag?
  - id: instagramHashtagReelsList
    intent: List reels for an Instagram hashtag
    question: Which Instagram reels use a given hashtag?
  - id: Instagram_highlight_get
    intent: Get an Instagram highlight
    question: What does a particular Instagram highlight contain?
  - id: instagramLocationGet
    intent: Get an Instagram location
    question: What does a specific Instagram location contain?
  - id: instagramLocationPostsList
    intent: List posts for an Instagram location
    question: Which Instagram posts are posted from a given location?
  - id: instagramMusicGet
    intent: Get an Instagram music track
    question: What does a specific Instagram music track contain?
  phrasing_ops: 43
  slug: openhandle-instagram-api
- baseURL: https://api.openhandle.dev
  baseurl_source: declared
  description: The Reddit API from Openhandle — 20 operation(s) for reddit.
  name: Openhandle Reddit API
  phrasing_intents:
  - id: Reddit_domain_posts_list
    intent: List posts from a subreddit
    question: How do I see the posts from a subreddit?
  - id: Reddit_post_get
    intent: Get a Reddit post
    question: How do I read the full text of a Reddit post?
  - id: Reddit_post_comments_list
    intent: List comments on a post
    question: How do I read the comments on a Reddit post?
  - id: Reddit_post_duplicates_list
    intent: Find duplicate posts
    question: How do I find posts that were cross-posted to other subreddits?
  - id: Reddit_profile_get
    intent: Get a Reddit profile
    question: How do I look up a Reddit user's profile?
  - id: Reddit_profile_comments_list
    intent: List a user's comments
    question: How do I see what a Reddit user has commented on?
  - id: Reddit_profile_moderated_list
    intent: List subreddits a user moderates
    question: Which subreddits does a given Reddit user moderate?
  - id: Reddit_profile_posts_list
    intent: List a Reddit user's posts
    question: What has a specific Redditor posted?
  phrasing_ops: 20
  slug: openhandle-reddit-api
- baseURL: https://api.openhandle.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Test Data API from Openhandle — 2 operation(s) for test data.
  name: Openhandle Test Data API
  phrasing_intents:
  - id: listTestData
    intent: Search the synthetic test data catalog
    question: What synthetic test data entries exist for a given platform or resource?
  - id: getTestData
    intent: Get one synthetic test data entry
    question: How do I fetch a single synthetic test data entry by id?
  phrasing_ops: 2
  slug: openhandle-test-data-api
- baseURL: https://api.openhandle.dev
  baseurl_source: declared
  description: The Tiktok API from Openhandle — 28 operation(s) for tiktok.
  name: Openhandle Tiktok API
  phrasing_intents:
  - id: Tiktok_effects_list
    intent: Look up TikTok effects by ID
    question: Can I fetch several TikTok effects in one call by their native IDs?
  - id: Tiktok_effect_get
    intent: Get one TikTok effect
    question: How do I look up a single TikTok effect by its native ID?
  - id: tiktokEffectPostsList
    intent: List posts using a TikTok effect
    question: Which TikTok videos use a particular effect?
  - id: tiktokHashtagGet
    intent: Get one TikTok hashtag
    question: How do I look up a single hashtag by its native ID?
  - id: tiktokHashtagPostsList
    intent: List posts for a hashtag
    question: Which TikTok videos carry a given hashtag?
  - id: tiktokLocationGet
    intent: Get one TikTok location
    question: How do I look up a single location by its native ID?
  - id: tiktokLocationPostsList
    intent: List posts from a location
    question: Which TikTok videos were posted from a particular location?
  - id: tiktokMusicGet
    intent: Get one TikTok music track
    question: How do I look up a single music track by its native ID?
  phrasing_ops: 28
  slug: openhandle-tiktok-api
- baseURL: https://api.openhandle.dev
  baseurl_source: declared
  description: The Twitter API from Openhandle — 15 operation(s) for twitter.
  name: Openhandle Twitter API
  phrasing_intents:
  - id: twitterListPostsList
    intent: List posts in a Twitter list
    question: What does a Twitter list's timeline look like?
  - id: twitterPostGet
    intent: Get a Twitter post
    question: How do I fetch one post by its canonical ID?
  - id: twitterPostCommentsList
    intent: List comments on a post
    question: Who commented on a particular post?
  - id: twitterCommentRepliesList
    intent: List replies to a comment
    question: What replies did a comment on a post get?
  - id: twitterPostRepostersList
    intent: List who reposted a post
    question: Which public profiles have reposted a given post?
  - id: twitterProfileGet
    intent: Get a Twitter profile
    question: How do I look up a public profile by username or ID?
  - id: twitterProfileFollowersList
    intent: List a profile's followers
    question: Who follows a given Twitter profile?
  - id: twitterProfileFollowingList
    intent: List who a profile follows
    question: Which profiles does a given user follow?
  phrasing_ops: 15
  slug: openhandle-twitter-api
- baseURL: https://api.openhandle.dev
  baseurl_source: declared
  description: The Utilities API from Openhandle — 1 operation(s) for utilities.
  name: Openhandle Utilities API
  phrasing_intents:
  - id: fetchSocialURL
    intent: Fetch the resource behind a social URL
    question: How do I get the canonical resource behind a TikTok short link?
  phrasing_ops: 1
  slug: openhandle-utilities-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/openhandle/capabilities/openhandle-capability-edges.yml
  title: Openhandle Business Capability Map
  type: CapabilityMap
  url: capabilities/openhandle-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openhandle/agentic-access/openhandle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openhandle-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/openhandle/rate-limits/openhandle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openhandle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openhandle/plans/openhandle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openhandle-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openhandle/rules/openhandle-rules.yml
  title: ''
  type: Spectral
  url: rules/openhandle-rules.yml
- group: design
  href: https://artifacts.apis.io/openhandle/json-ld/openhandle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openhandle-context.jsonld
- group: design
  href: https://artifacts.apis.io/openhandle/vocabulary/openhandle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openhandle-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openhandle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openhandle/data-model/openhandle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openhandle-data-model.yml
- group: design
  href: https://artifacts.apis.io/openhandle/conventions/openhandle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openhandle-conventions.yml
- group: start
  href: https://artifacts.apis.io/openhandle/sandbox/openhandle-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/openhandle-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/openhandle/security/openhandle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openhandle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openhandle/authentication/openhandle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openhandle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openhandle/scopes/openhandle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openhandle-scopes.yml
- group: design
  href: https://artifacts.apis.io/openhandle/lifecycle/openhandle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openhandle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openhandle/errors/openhandle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openhandle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openhandle/conformance/openhandle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openhandle-conformance.yml
- group: other
  href: https://artifacts.apis.io/openhandle/overlays/openhandle-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openhandle-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/openhandle/llms/openhandle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openhandle-llms.txt
- group: build
  href: https://artifacts.apis.io/openhandle/mcp/openhandle-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/openhandle-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/openhandle/mcp/openhandle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openhandle-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openhandle/well-known/openhandle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openhandle-well-known.yml
- group: build
  href: https://artifacts.apis.io/openhandle/packages/openhandle-packages.yml
  title: ''
  type: SDKs
  url: packages/openhandle-packages.yml
- group: build
  href: https://artifacts.apis.io/openhandle/packages/openhandle-packages.yml
  title: ''
  type: Packages
  url: packages/openhandle-packages.yml
- group: company
  title: ''
  type: Website
  url: https://openhandle.dev
- group: docs
  title: ''
  type: Documentation
  url: https://openhandle.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://openhandle.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.openhandle.dev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openhandlehq
- group: operate
  title: ''
  type: Support
  url: https://openhandle.dev/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openhandle.dev/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openhandle.dev/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/openhandle/terms/openhandle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openhandle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openhandle/privacy/openhandle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openhandle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openhandle/eligibility/openhandle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openhandle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openhandle/ai-preferences/openhandle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openhandle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openhandle/data-license/openhandle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openhandle-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openhandlehq/openhandle-claude
created: '2026-09-21'
description: Openhandle is a public social data API for Instagram, TikTok, X (Twitter), and Reddit. Public profiles, posts, comments, followers, and search come back in one normalized schema, with a capture time and a source on every answer and nulls where a platform hides a value. Pricing is per answered request with cheaper cached tiers (free at 30 days), caps per account and per key, and a full Test environment on synthetic data at $0.000. The API is read-only over OpenAPI 3.1, three first-party SDKs (TypeScript, Python, Go), and a remote OAuth-protected MCP server. Operated as a Netherlands sole proprietorship (KvK 89247647).
finops:
- has_sources: true
  method: derived
  name: Openhandle Finops
  primary_unit: ''
  service_category: ''
  slug: openhandle-finops
  template: true
image: https://openhandle.dev/favicon.ico
json_schemas:
- name: InstagramPost
  property_count: 39
  slug: openhandle-instagram-post
- name: InstagramProfile
  property_count: 42
  slug: openhandle-instagram-profile
- name: InstagramStory
  property_count: 44
  slug: openhandle-instagram-story
- name: RedditComment
  property_count: 23
  slug: openhandle-reddit-comment
- name: RedditPost
  property_count: 36
  slug: openhandle-reddit-post
- name: RedditProfile
  property_count: 19
  slug: openhandle-reddit-profile
- name: RedditSubreddit
  property_count: 18
  slug: openhandle-reddit-subreddit
- name: RedditTrophy
  property_count: 7
  slug: openhandle-reddit-trophy
- name: SuccessEnvelope
  property_count: 6
  slug: openhandle-success-envelope
- name: TestDataCatalogEnvelope
  property_count: 1
  slug: openhandle-test-data-catalog-envelope
- name: TestDataEntryEnvelope
  property_count: 1
  slug: openhandle-test-data-entry-envelope
- name: TikTokMusic
  property_count: 40
  slug: openhandle-tik-tok-music
- name: TikTokPost
  property_count: 38
  slug: openhandle-tik-tok-post
- name: TikTokProfile
  property_count: 29
  slug: openhandle-tik-tok-profile
- name: TwitterPost
  property_count: 33
  slug: openhandle-twitter-post
- name: TwitterProfile
  property_count: 24
  slug: openhandle-twitter-profile
jsonld:
- class_count: 120
  name: Openhandle Context
  property_count: 410
  slug: openhandle-context
layout: provider
mcp_servers:
- description: Read public Instagram, TikTok, X, and Reddit data through MCP. Connect with OAuth or an Openhandle API key. Every public REST endpoint is exposed as one tool; tool names, inputs, and responses match t
  name: Openhandle MCP Server
  slug: dev-openhandle-social-data
modified: '2026-09-21'
name: Openhandle
nav: Providers
network: true
overview: 'Openhandle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Instagram API, Reddit API, Test Data API, and 3 more. Tagged areas include Social Data, Instagram, TikTok, Twitter, and Reddit.


  The Openhandle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Openhandle''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, support, and 32 more developer resources.'
plans:
- name: Openhandle Plans Pricing
  plan_count: 3
  slug: openhandle-plans-pricing
- name: Openhandle Price Estimates
  plan_count: 0
  slug: openhandle-price-estimates
random_paper: 14
rate_limits:
- limit_count: 2
  name: Openhandle Rate Limits
  slug: openhandle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Openhandle API Rules
  rule_count: 18
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 7
  slug: openhandle-rules
scopes:
- name: Openhandle Scopes
  scope_count: 4
  slug: openhandle-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.2
      facet: regulatory
      mean: 13.3
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.45
  coverage:
    artifact_dirs: 41
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 83.6
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 62.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openhandle/openhandle-2026-10-11T112057.png
security:
- kind: authentication
  name: Openhandle Authentication
  slug: openhandle-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Openhandle Domain Security
  slug: openhandle-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: openhandle-brand-monitoring-search
  slug: openhandle-brand-monitoring-search
  url: https://artifacts.apis.io/openhandle/skills/openhandle-brand-monitoring-search.md
- name: openhandle-instagram-profile-and-posts
  slug: openhandle-instagram-profile-and-posts
  url: https://artifacts.apis.io/openhandle/skills/openhandle-instagram-profile-and-posts.md
- name: openhandle-quickstart
  slug: openhandle-openhandle
  url: https://artifacts.apis.io/openhandle/skills/openhandle-openhandle.md
- name: openhandle-tiktok-user-videos
  slug: openhandle-tiktok-user-videos
  url: https://artifacts.apis.io/openhandle/skills/openhandle-tiktok-user-videos.md
slug: openhandle
tags:
- Social Data
- Instagram
- TikTok
- Twitter
- Reddit
- Public Data
- Social Media API
- MCP
- Creator Analytics
- Social Listening
website: https://openhandle.dev
---
