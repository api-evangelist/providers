---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: datalikers-com Agentic Access
  operation_count: 32
  slug: datalikers-com-agentic-access
  summary_line: 32 operations
api_count: 2
apis:
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: Instagram comments — lookup by PK. Cache-only, no live fallback.
  name: datalikers-com Comment API
  phrasing_intents:
  - id: comment_by_id_v1_comment_by_id_get
    intent: Get an Instagram comment by ID
    question: How do I fetch an Instagram comment when I know its numeric ID?
  phrasing_ops: 1
  slug: datalikers-com-comment-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: Instagram hashtags — lookup by PK or name.
  name: datalikers-com Hashtag API
  phrasing_intents:
  - id: hashtag_by_id_v1_hashtag_by_id_get
    intent: Look up an Instagram hashtag by ID
    question: How do I get the media count and profile picture of an Instagram hashtag from its numeric ID?
  - id: hashtag_by_name_v1_hashtag_by_name_get
    intent: Look up an Instagram hashtag by name
    question: How many posts does an Instagram hashtag have, if I only know its name?
  phrasing_ops: 2
  slug: datalikers-com-hashtag-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: Instagram story highlights — lookup by PK or URL.
  name: datalikers-com Highlight API
  phrasing_intents:
  - id: highlight_by_id_v1_highlight_by_id_get
    intent: Get an Instagram highlight by ID
    question: How do I fetch an Instagram highlight when I only have its numeric ID?
  - id: highlight_by_url_v1_highlight_by_url_get
    intent: Get an Instagram highlight by URL
    question: Can I fetch an Instagram highlight from its full highlight URL?
  phrasing_ops: 2
  slug: datalikers-com-highlight-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: Instagram locations — lookup by PK or name search.
  name: datalikers-com Location API
  phrasing_intents:
  - id: location_by_id_v1_location_by_id_get
    intent: Get an Instagram location by ID
    question: How do I look up an Instagram location when I know its numeric PK?
  - id: location_by_name_v1_location_by_name_get
    intent: Search an Instagram location by name
    question: Can I find an Instagram location's ID from its name?
  phrasing_ops: 2
  slug: datalikers-com-location-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: Instagram posts, reels, and carousels — lookup by PK, shortcode, or full URL.
  name: datalikers-com Media API
  phrasing_intents:
  - id: media_by_id_v1_media_by_id_get
    intent: Get an Instagram post by its numeric ID
    question: How do I fetch an Instagram post when I only have its numeric PK?
  - id: media_by_code_v1_media_by_code_get
    intent: Get an Instagram post by its shortcode
    question: What does an Instagram post look like when all I have is the shortcode from its /p/ link?
  - id: media_by_url_v1_media_by_url_get
    intent: Get an Instagram post from its URL
    question: Can I fetch an Instagram post by pasting its full URL?
  phrasing_ops: 3
  slug: datalikers-com-media-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: Instagram stories — lookup by PK or story URL.
  name: datalikers-com Story API
  phrasing_intents:
  - id: story_by_id_v1_story_by_id_get
    intent: Get an Instagram story by its ID
    question: How do I fetch an Instagram story when I only have its numeric PK?
  - id: story_by_url_v1_story_by_url_get
    intent: Get an Instagram story by its URL
    question: Can I look up an Instagram story from its full URL?
  phrasing_ops: 2
  slug: datalikers-com-story-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: Service health check and account balance.
  name: datalikers-com System API
  phrasing_intents:
  - id: healthcheck_sys_healthcheck_get
    intent: Check API service health
    question: Is the data cache service up right now?
  - id: balance_sys_balance_get
    intent: Check my account balance and usage
    question: How much of my data cache quota is left?
  phrasing_ops: 2
  slug: datalikers-com-system-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: TikTok comments — lookup by PK or by author user_pk. Cache-only.
  name: datalikers-com TikTok Comment API
  phrasing_intents:
  - id: comment_by_id_t1_comment_by_id_get
    intent: Get a TikTok comment by ID
    question: Can I fetch one TikTok comment by its numeric ID?
  - id: comment_by_user_t1_comment_by_user_get
    intent: List a TikTok user's comments
    question: Which comments has a TikTok user posted?
  phrasing_ops: 2
  slug: datalikers-com-tiktok-comment-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: TikTok hashtags (challenges) — lookup by PK or name.
  name: datalikers-com TikTok Hashtag API
  phrasing_intents:
  - id: hashtag_by_id_t1_hashtag_by_id_get
    intent: Look up a TikTok hashtag by ID
    question: How do I get a TikTok hashtag's details from its numeric ID?
  - id: hashtag_by_name_t1_hashtag_by_name_get
    intent: Look up a TikTok hashtag by its name
    question: How do I find a TikTok hashtag's details when I only know its name?
  phrasing_ops: 2
  slug: datalikers-com-tiktok-hashtag-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: TikTok videos — lookup by PK or by owner user_pk.
  name: datalikers-com TikTok Media API
  phrasing_intents:
  - id: media_by_id_t1_media_by_id_get
    intent: Get a TikTok video by its ID
    question: How do I fetch one TikTok video when I have its numeric ID?
  - id: media_by_user_t1_media_by_user_get
    intent: List a user's TikTok videos
    question: Can I list the most recent videos from a TikTok user?
  phrasing_ops: 2
  slug: datalikers-com-tiktok-media-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: TikTok playlists (mixes) — lookup by PK or by owner user_pk.
  name: datalikers-com TikTok Playlist API
  phrasing_intents:
  - id: playlist_by_id_t1_playlist_by_id_get
    intent: Get a TikTok playlist by ID
    question: How do I fetch a TikTok playlist by its numeric ID?
  - id: playlist_by_user_t1_playlist_by_user_get
    intent: List a TikTok user's playlists
    question: Which playlists has a TikTok user saved?
  phrasing_ops: 2
  slug: datalikers-com-tiktok-playlist-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: TikTok user profiles — lookup by PK or unique_id (handle).
  name: datalikers-com TikTok User API
  phrasing_intents:
  - id: user_by_id_t1_user_by_id_get
    intent: Get a TikTok user by numeric ID
    question: How do I look up a TikTok user when I only have their numeric ID?
  - id: user_by_username_t1_user_by_username_get
    intent: Look up a TikTok user by username
    question: Can I get a TikTok account's profile from its handle?
  phrasing_ops: 2
  slug: datalikers-com-tiktok-user-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: Instagram audio tracks used in reels — lookup by PK.
  name: datalikers-com Track API
  phrasing_intents:
  - id: track_by_id_v1_track_by_id_get
    intent: Look up an Instagram audio track by ID
    question: How do I get the title and artist of an Instagram audio track from its numeric ID?
  phrasing_ops: 1
  slug: datalikers-com-track-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: Instagram user profiles — lookup by PK or username, extended about info, AI face analysis, best-effort followers list.
  name: datalikers-com User API
  phrasing_intents:
  - id: user_by_id_v1_user_by_id_get
    intent: Look up an Instagram user by ID
    question: How do I get an Instagram user's profile from their numeric ID?
  - id: user_by_username_v1_user_by_username_get
    intent: Look up an Instagram profile by username
    question: How do I look up an Instagram profile when all I have is the handle?
  - id: followers_by_id_v1_user_followers_by_id_get
    intent: List followers of an Instagram user by ID
    question: Who follows an Instagram user when I know their numeric ID?
  - id: followers_by_username_v1_user_followers_by_username_get
    intent: List followers of an Instagram user
    question: Who are following a given Instagram username?
  - id: user_about_v1_user_about_get
    intent: Get extended about info for an Instagram user
    question: Where can I find a user's country and account registration date?
  - id: user_face_v1_user_face_get
    intent: Analyze the face in an Instagram user's profile picture
    question: What age, gender and emotion does the AI estimate from a user's profile picture?
  phrasing_ops: 6
  slug: datalikers-com-user-api
- baseURL: https://api.datalikers.com
  baseurl_source: declared
  description: The User v2 API from datalikers-com — 1 operation(s) for user v2.
  name: datalikers-com User v2 API
  phrasing_intents:
  - id: user_by_id_raw_v2_user_by_id_get
    intent: Get an Instagram user by numeric ID
    question: How do I fetch the full Instagram profile for a user when I know their numeric PK?
  phrasing_ops: 1
  slug: datalikers-com-user-v2-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: Acquisition and merger signals with acquirer, target, amount, and source context.
  name: datalikers-com Acquisitions API
  slug: datalikers-com-acquisitions-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: Company directory records with search and firmographic filters.
  name: datalikers-com Companies API
  slug: datalikers-com-companies-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: Executive job-change signals across tracked companies and people.
  name: datalikers-com Exec Moves API
  slug: datalikers-com-exec-moves-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: Funding rounds with company, investors, amount, round, and source context.
  name: datalikers-com Funding Events API
  slug: datalikers-com-funding-events-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: 'Hiring signals from company job boards: leadership openings, founding roles, team scaling, technology hiring (beta) and hard-to-fill roles, plus each company''s current hiring profile. Build-outs, surg'
  name: datalikers-com Hiring Signals API
  slug: datalikers-com-hiring-signals-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: Investor directory records with search, type, country, and domain filters.
  name: datalikers-com Investors API
  slug: datalikers-com-investors-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/datalikers-com/agentic-access/datalikers-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datalikers-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/datalikers-com/plans/datalikers-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datalikers-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datalikers-com/rules/datalikers-com-rules.yml
  title: ''
  type: Spectral
  url: rules/datalikers-com-rules.yml
- group: design
  href: https://artifacts.apis.io/datalikers-com/json-ld/datalikers-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datalikers-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/datalikers-com/vocabulary/datalikers-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datalikers-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datalikers-com/data-model/datalikers-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datalikers-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/datalikers-com/security/datalikers-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/datalikers-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datalikers-com/authentication/datalikers-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datalikers-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/datalikers-com/lifecycle/datalikers-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/datalikers-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datalikers-com/lifecycle/datalikers-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datalikers-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datalikers-com/errors/datalikers-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datalikers-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datalikers-com/conformance/datalikers-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datalikers-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datalikers-com/llms/datalikers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datalikers-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/datalikers-com/well-known/datalikers-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datalikers-com-security.txt
- group: agent
  href: https://artifacts.apis.io/datalikers-com/well-known/datalikers-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datalikers-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/datalikers-com/hosts/datalikers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datalikers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/datalikers-com/vendors/datalikers-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datalikers-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://datalikers.com/status
- group: start
  title: ''
  type: Login
  url: https://datalikers.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://datalikers.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://api.datalikers.com/redoc
- group: auth
  href: https://artifacts.apis.io/datalikers-com/security/datalikers-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datalikers-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datalikers-com/security/datalikers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datalikers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datalikers.com/
- group: docs
  title: ''
  type: Documentation
  url: https://datalikers.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://datalikers.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://datalikers.com/blog
- group: operate
  title: ''
  type: Support
  url: https://datalikers.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datalikers.com/help/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datalikers.com/help/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/datalikers-com/terms/datalikers-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datalikers-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datalikers-com/privacy/datalikers-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datalikers-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datalikers-com/eligibility/datalikers-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datalikers-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datalikers-com/ai-preferences/datalikers-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datalikers-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datalikers-com/data-license/datalikers-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datalikers-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://datalikers.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: DataLikers provides a developer platform offering RESTful APIs and MCP server access to Instagram and TikTok data at scale. It includes a fast cache API, AI‑powered MCP server for Claude, and ready‑made datasets covering user profiles, posts, comments, hashtags, and more. The service emphasizes no rate limits, transparent pricing starting at $0.0003 per request, and tools for dataset building and face analysis, targeting developers and businesses needing large‑scale social media data.
finops:
- has_sources: true
  method: derived
  name: datalikers-com Finops
  primary_unit: ''
  service_category: ''
  slug: datalikers-com-finops
  template: true
image: https://datalikers.com/assets/img/og-card.jpg
jsonld:
- class_count: 2
  name: Datalikers Com Context
  property_count: 4
  slug: datalikers-com-context
layout: provider
modified: '2026-10-30'
name: datalikers-com
nav: Providers
network: true
overview: 'datalikers-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Comment API, Hashtag API, Highlight API, and 18 more. Tagged areas include Company, Data, Social Media, and Developer Platform.


  The datalikers-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  datalikers-com''s developer surface includes authentication, changelog, API reference, documentation, pricing, engineering blog, support, and 29 more developer resources.'
plans:
- name: datalikers-com Plans Pricing
  plan_count: 1
  slug: datalikers-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 6
  name: datalikers-com Rate Limits
  slug: datalikers-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: datalikers-com API Rules
  rule_count: 16
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 0
  slug: datalikers-com-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.57
  coverage:
    artifact_dirs: 44
    catalog_earned: 62.0
    catalog_earned_first_party: 20.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 19.7
    contract_quality: 52.5
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 28.6
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/datalikers-com/datalikers-com-2026-11-03T130226.png
security:
- kind: authentication
  name: datalikers-com Authentication
  slug: datalikers-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: datalikers-com Domain Security
  slug: datalikers-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: datalikers-com Vulnerability Disclosure
  slug: datalikers-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-user-by-username
  slug: datalikers-com-get_user_by_username
  url: https://artifacts.apis.io/datalikers-com/skills/datalikers-com-get_user_by_username.md
slug: datalikers-com
tags:
- Company
- Data
- Social Media
- Developer Platform
website: https://datalikers.com/
---
