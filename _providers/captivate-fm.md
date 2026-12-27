---
access_model:
  confidence: medium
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
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Captivate Agentic Access
  operation_count: 28
  slug: captivate-fm-agentic-access
  summary_line: 28 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.captivate.fm
  baseurl_source: declared
  description: Podcast and episode listening analytics (insights).
  name: Captivate Analytics API
  phrasing_intents:
  - id: getPodcastOverviewAnalytics
    intent: Get a podcast's overview analytics
    question: How many plays and downloads has my podcast had overall?
  - id: getEpisodeOverviewAnalytics
    intent: Get one episode's overview analytics
    question: How many plays did a single episode get?
  - id: getPodcastAverageAnalytics
    intent: Get a podcast's average analytics
    question: What is the average number of plays per day for my podcast?
  - id: getPodcastAllTimeTotal
    intent: Get a podcast's all-time totals
    question: How many plays and downloads has my podcast had in total?
  - id: getEpisodeAllTimeTotal
    intent: Get one episode's all-time totals
    question: How many plays has a single episode had in total?
  - id: getPodcastMonthlyAnalytics
    intent: Get a podcast's month-by-month analytics
    question: How has my podcast's play count trended month by month?
  - id: getEpisodeMonthlyAnalytics
    intent: Get one episode's month-by-month analytics
    question: How has a single episode's plays trended month by month?
  - id: getPodcastRangeAnalytics
    intent: Get a podcast's analytics over a custom date range
    question: Can I get a podcast's analytics for a custom date range broken down by dimension?
  phrasing_ops: 11
  slug: captivate-fm-analytics-api
- baseURL: https://api.captivate.fm
  baseurl_source: declared
  description: Exchange a user ID and API token for a Bearer token.
  name: Captivate Authentication API
  phrasing_intents:
  - id: authenticateUser
    intent: Get a bearer token for the API
    question: How do I get a bearer token to call the Captivate API?
  phrasing_ops: 1
  slug: captivate-fm-authentication-api
- baseURL: https://api.captivate.fm
  baseurl_source: declared
  description: List, read, create, and update episodes.
  name: Captivate Episodes API
  phrasing_intents:
  - id: getShowEpisodes
    intent: List all episodes of a show
    question: How many episodes has my show published?
  - id: getShowScheduledEpisodes
    intent: List a show's future episodes
    question: Which episodes of my show are scheduled for the future?
  - id: getEpisode
    intent: Get one episode's details
    question: What are the full details of a single episode?
  - id: updateEpisode
    intent: Update an existing episode
    question: How do I change the publish date or status of an episode I already created?
  - id: createEpisode
    intent: Create a new episode
    question: How do I add a new episode to my podcast show?
  phrasing_ops: 5
  slug: captivate-fm-episodes-api
- baseURL: https://api.captivate.fm
  baseurl_source: declared
  description: Upload, read, list, and search a show's audio media.
  name: Captivate Media API
  phrasing_intents:
  - id: getMedia
    intent: Get a media file's information
    question: What are the details of a media file by its ID?
  - id: uploadMedia
    intent: Upload an audio file to a show
    question: How do I add a new episode audio file to a show?
  - id: getShowMedia
    intent: List a show's media files
    question: Which media files belong to a show?
  - id: searchShowMedia
    intent: Search a show's media by name
    question: Can I find a show's media files by name?
  phrasing_ops: 4
  slug: captivate-fm-media-api
- baseURL: https://api.captivate.fm
  baseurl_source: declared
  description: Read and update shows, upload artwork, get the RSS feed URL.
  name: Captivate Shows API
  phrasing_intents:
  - id: getShow
    intent: Get a show's details
    question: How do I look up a show's title, author and categories by its ID?
  - id: updateShow
    intent: Update a show's metadata
    question: Can I change a show's title, subtitle or author?
  - id: createShowArtwork
    intent: Upload a show's artwork
    question: How do I upload cover art for a show?
  - id: getShowFeedUrl
    intent: Get a show's RSS feed URL
    question: Where is the public RSS feed for my show?
  phrasing_ops: 4
  slug: captivate-fm-shows-api
- baseURL: https://api.captivate.fm
  baseurl_source: declared
  description: Read a user and list the shows they can access or manage.
  name: Captivate Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user account
    question: How do I look up a user's account details by ID?
  - id: getUserShows
    intent: List shows a user can access
    question: Which shows can a user access regardless of their role?
  - id: getUserManagedShows
    intent: List shows a user manages or owns
    question: Which shows is a user manager or owner of?
  phrasing_ops: 3
  slug: captivate-fm-users-api
artifact_total: 20
collections:
- collection_type: open
  name: Captivate Analytics API
  slug: open-captivate-fm-analytics-api
- collection_type: open
  name: Captivate Analytics Authentication API
  slug: open-captivate-fm-authentication-api
- collection_type: open
  name: Captivate Analytics Episodes API
  slug: open-captivate-fm-episodes-api
- collection_type: open
  name: Captivate Analytics Media API
  slug: open-captivate-fm-media-api
- collection_type: open
  name: Captivate Analytics Shows API
  slug: open-captivate-fm-shows-api
- collection_type: open
  name: Captivate Analytics Users API
  slug: open-captivate-fm-users-api
- collection_type: open
  name: Captivate API
  slug: open-captivate-fm
common:
- group: company
  title: ''
  type: Blog
  url: https://www.captivate.fm/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.captivate.fm/feed
- group: other
  href: https://artifacts.apis.io/captivate-fm/capabilities/captivate-fm-capability-edges.yml
  title: Captivate Business Capability Map
  type: CapabilityMap
  url: capabilities/captivate-fm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/captivate-fm/agentic-access/captivate-fm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/captivate-fm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/captivate-fm/security/captivate-fm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captivate-fm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/captivate-fm/authentication/captivate-fm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/captivate-fm-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/captivate-fm
- group: company
  title: ''
  type: Website
  url: https://www.captivate.fm/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.captivate.fm/
- group: docs
  title: ''
  type: SupportDocumentation
  url: https://help.captivate.fm/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.captivate.fm
- group: commercial
  href: https://artifacts.apis.io/captivate-fm/plans/captivate-fm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/captivate-fm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/captivate-fm/rate-limits/captivate-fm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/captivate-fm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/captivate-fm/finops/captivate-fm-finops.yml
  title: ''
  type: FinOps
  url: finops/captivate-fm-finops.yml
created: '2026-07-05'
description: Captivate is a growth-oriented podcast hosting, distribution, and analytics platform. Its public REST API at https://api.captivate.fm lets developers authenticate a user, read and manage shows and their RSS feeds, create and update episodes, upload and search media (audio) files, and pull detailed listening analytics (insights) at the podcast and episode level. Access is self-serve - any account holder can generate a user ID and API token from the API section of their Captivate account and exchange them for a Bearer token. The API is documented as a public Postman collection at docs.captivate.fm.
finops:
- has_sources: true
  method: generated
  name: Captivate Finops
  primary_unit: ''
  service_category: Media and Podcast Hosting
  slug: captivate-fm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/captivate-fm.png
layout: provider
modified: '2026-10-06'
name: Captivate
nav: Providers
network: true
overview: 'Captivate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Authentication API, Episodes API, and 3 more. Tagged areas include Podcasts, Podcast Hosting, Episodes, Media, and Analytics.


  The Captivate catalog on APIs.io includes 1 Spectral governance ruleset.


  Captivate''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: Captivate Plans Pricing
  plan_count: 3
  slug: captivate-fm-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Captivate Rate Limits
  slug: captivate-fm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Captivate API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: captivate-fm-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.51
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.9
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/captivate-fm/captivate-fm-2026-07-25T204454.png
security:
- kind: authentication
  name: Captivate Authentication
  slug: captivate-fm-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Captivate Domain Security
  slug: captivate-fm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: captivate-fm
tags:
- Podcasts
- Podcast Hosting
- Episodes
- Media
- Analytics
- RSS
website: https://www.captivate.fm/
---
