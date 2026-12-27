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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Transistor Agentic Access
  operation_count: 23
  slug: transistor-agentic-access
  summary_line: 23 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.transistor.fm/v1
  baseurl_source: declared
  description: The authenticated user account.
  name: Transistor Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my authenticated user
    question: Which user is my API key authenticated as?
  phrasing_ops: 1
  slug: transistor-account-api
- baseURL: https://api.transistor.fm/v1
  baseurl_source: declared
  description: Download analytics for shows and episodes.
  name: Transistor Analytics API
  phrasing_intents:
  - id: getShowAnalytics
    intent: Get a show's daily downloads
    question: How many downloads has my podcast show had each day?
  - id: getAllEpisodeAnalytics
    intent: Get total downloads across all episodes
    question: What are the combined downloads for every episode of my show?
  - id: getEpisodeAnalytics
    intent: Get one episode's downloads
    question: How many downloads has a single episode received?
  phrasing_ops: 3
  slug: transistor-analytics-api
- baseURL: https://api.transistor.fm/v1
  baseurl_source: declared
  description: Podcast episodes, drafts, uploads, and publishing.
  name: Transistor Episodes API
  phrasing_intents:
  - id: listEpisodes
    intent: List a show's episodes
    question: How do I list all episodes of one show?
  - id: createEpisode
    intent: Create a draft episode
    question: How do I start a new draft episode of my podcast?
  - id: authorizeEpisodeUpload
    intent: Get a URL to upload an episode's audio
    question: How do I upload the audio file for an episode?
  - id: getEpisode
    intent: Get an episode
    question: How do I look up one episode by ID?
  - id: updateEpisode
    intent: Update an episode
    question: How do I edit an episode's title or description?
  - id: publishEpisode
    intent: Publish, schedule or unpublish an episode
    question: How do I publish an episode right away?
  phrasing_ops: 6
  slug: transistor-episodes-api
- baseURL: https://api.transistor.fm/v1
  baseurl_source: declared
  description: Podcasts (shows) in your Transistor account.
  name: Transistor Shows API
  phrasing_intents:
  - id: listShows
    intent: List my shows
    question: Which shows are in my Transistor account?
  - id: getShow
    intent: Get a show
    question: How do I look up one show by ID?
  - id: updateShow
    intent: Update a show's metadata
    question: Can I change the title or description of a show?
  phrasing_ops: 3
  slug: transistor-shows-api
- baseURL: https://api.transistor.fm/v1
  baseurl_source: declared
  description: Private (subscriber-only) podcast subscribers.
  name: Transistor Subscribers API
  phrasing_intents:
  - id: listSubscribers
    intent: List private podcast subscribers
    question: Who is subscribed to my private podcast?
  - id: createSubscriber
    intent: Add a private podcast subscriber
    question: How do I add a new listener to a private podcast?
  - id: deleteSubscriberByEmail
    intent: Remove a private subscriber by email
    question: How do I remove a private subscriber by email address?
  - id: batchCreateSubscribers
    intent: Add many private subscribers at once
    question: Can I import a list of private podcast subscribers in one request?
  - id: getSubscriber
    intent: Get a private podcast subscriber
    question: What email address is stored for a private subscriber?
  - id: updateSubscriber
    intent: Change a private subscriber's email
    question: Can I change the email address of a private podcast subscriber?
  - id: deleteSubscriber
    intent: Remove a private subscriber by ID
    question: How do I remove a private subscriber using their subscriber ID?
  phrasing_ops: 7
  slug: transistor-subscribers-api
- baseURL: https://api.transistor.fm/v1
  baseurl_source: declared
  description: Event webhook subscriptions.
  name: Transistor Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhooks are subscribed to in my account?
  - id: createWebhook
    intent: Subscribe a URL to an event
    question: How do I get a callback when a new episode is published?
  - id: deleteWebhook
    intent: Unsubscribe a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 3
  slug: transistor-webhooks-api
artifact_total: 24
collections:
- collection_type: open
  name: Transistor Account API
  slug: open-transistor-account-api
- collection_type: open
  name: Transistor Account Analytics API
  slug: open-transistor-analytics-api
- collection_type: open
  name: Transistor Account Episodes API
  slug: open-transistor-episodes-api
- collection_type: open
  name: Transistor Account Shows API
  slug: open-transistor-shows-api
- collection_type: open
  name: Transistor Account Subscribers API
  slug: open-transistor-subscribers-api
- collection_type: open
  name: Transistor Account Webhooks API
  slug: open-transistor-webhooks-api
- collection_type: open
  name: Transistor API
  slug: open-transistor
common:
- group: company
  title: ''
  type: Blog
  url: https://transistor.fm/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://transistor.fm/blog/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://transistor.fm/pricing/
- group: other
  href: https://artifacts.apis.io/transistor/capabilities/transistor-capability-edges.yml
  title: Transistor Business Capability Map
  type: CapabilityMap
  url: capabilities/transistor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/transistor/agentic-access/transistor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transistor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/transistor/security/transistor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/transistor-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/transistor/security/transistor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transistor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transistor/security/transistor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transistor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/transistor/authentication/transistor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transistor-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transistorfm
- group: company
  title: ''
  type: Website
  url: https://transistor.fm
- group: docs
  title: ''
  type: Documentation
  url: https://developers.transistor.fm/
- group: commercial
  href: https://artifacts.apis.io/transistor/plans/transistor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transistor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/transistor/rate-limits/transistor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transistor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transistor/finops/transistor-finops.yml
  title: ''
  type: FinOps
  url: finops/transistor-finops.yml
created: '2026-07-05'
description: Transistor is a podcast hosting and analytics platform that lets teams host unlimited shows, distribute episodes to Apple Podcasts, Spotify, and YouTube, run private (subscriber-only) podcasts, and measure downloads with advanced analytics. Transistor exposes a documented public REST API at https://api.transistor.fm/v1 that follows the JSON:API specification, is authenticated with an x-api-key header, and covers shows, episodes, analytics, private podcast subscribers, and event webhooks.
finops:
- has_sources: true
  method: derived
  name: Transistor Finops
  primary_unit: subscription
  service_category: ''
  slug: transistor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transistor.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.transistor.fm over HTTP.
  name: Transistor MCP Server
  slug: transistor
modified: '2026-10-06'
name: Transistor
nav: Providers
network: true
overview: 'Transistor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Analytics API, Episodes API, and 3 more. Tagged areas include Podcasts, Podcast Hosting, Analytics, Media, and Audio.


  The Transistor catalog on APIs.io includes 1 Spectral governance ruleset.


  Transistor''s developer surface includes engineering blog, pricing, authentication, documentation, and 11 more developer resources.'
plans:
- name: Transistor Plans Pricing
  plan_count: 4
  slug: transistor-plans-pricing
- name: Transistor Price Estimates
  plan_count: 0
  slug: transistor-price-estimates
random_paper: 33
rate_limits:
- limit_count: 2
  name: Transistor Rate Limits
  slug: transistor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Transistor API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 2
  slug: transistor-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.46
  coverage:
    artifact_dirs: 24
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 13.6
    contract_quality: 58.5
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 28.6
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/transistor/transistor-2026-09-02T164127.png
security:
- kind: authentication
  name: Transistor Authentication
  slug: transistor-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Transistor Domain Security
  slug: transistor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Transistor Vulnerability Disclosure
  slug: transistor-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Transistor Trust Center
  slug: transistor-trust-center
  summary_line: SOC 2, ISO 27001
slug: transistor
tags:
- Podcasts
- Podcast Hosting
- Analytics
- Media
- Audio
- JSON:API
website: https://transistor.fm
---
