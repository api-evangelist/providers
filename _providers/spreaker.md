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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: false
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Spreaker Agentic Access
  operation_count: 61
  slug: spreaker-agentic-access
  summary_line: 61 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.spreaker.com/v2
  baseurl_source: declared
  description: Advertisers, campaigns, and line items for direct ad sales.
  name: Spreaker Advertising API
  slug: spreaker-advertising-api
- baseURL: https://api.spreaker.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Episodes, uploads, playback, likes, bookmarks, messages, chapters, cuepoints.
  name: Spreaker Episodes API
  slug: spreaker-episodes-api
- baseURL: https://api.spreaker.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Search, explore categories, tags, and oEmbed.
  name: Spreaker Search and Discovery API
  slug: spreaker-search-and-discovery-api
- baseURL: https://api.spreaker.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Podcast shows, favorites, and reference data.
  name: Spreaker Shows API
  slug: spreaker-shows-api
- baseURL: https://api.spreaker.com/v2
  baseurl_source: declared
  description: Playback and engagement analytics at user, show, and episode level.
  name: Spreaker Statistics API
  slug: spreaker-statistics-api
- baseURL: https://api.spreaker.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: User profiles and social graph (followers, followings, blocks).
  name: Spreaker Users API
  slug: spreaker-users-api
artifact_total: 22
collections:
- collection_type: open
  name: Spreaker Advertising API
  slug: open-spreaker-advertising-api
- collection_type: open
  name: Spreaker Advertising Episodes API
  slug: open-spreaker-episodes-api
- collection_type: open
  name: Spreaker Advertising Search and Discovery API
  slug: open-spreaker-search-and-discovery-api
- collection_type: open
  name: Spreaker Advertising Shows API
  slug: open-spreaker-shows-api
- collection_type: open
  name: Spreaker Advertising Statistics API
  slug: open-spreaker-statistics-api
- collection_type: open
  name: Spreaker Advertising Users API
  slug: open-spreaker-users-api
- collection_type: open
  name: Spreaker API
  slug: open-spreaker
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.spreaker.com/feed/
- group: other
  href: https://artifacts.apis.io/spreaker/capabilities/spreaker-capability-edges.yml
  title: Spreaker Business Capability Map
  type: CapabilityMap
  url: capabilities/spreaker-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spreaker/agentic-access/spreaker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spreaker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spreaker/security/spreaker-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spreaker-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spreaker/security/spreaker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spreaker-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spreaker/authentication/spreaker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spreaker-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spreaker/scopes/spreaker-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spreaker-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spreaker
- group: company
  title: ''
  type: Website
  url: https://www.spreaker.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.spreaker.com/guides/
- group: commercial
  href: https://artifacts.apis.io/spreaker/plans/spreaker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spreaker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spreaker/rate-limits/spreaker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spreaker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spreaker/finops/spreaker-finops.yml
  title: ''
  type: FinOps
  url: finops/spreaker-finops.yml
created: '2026-07-05'
description: Spreaker is a podcast hosting, distribution, and monetization platform owned by iHeartMedia (acquired via parent company Voxnest in 2020). It lets creators record, host, and publish podcasts, auto-distribute to Apple Podcasts, Spotify, and iHeartRadio, and monetize through programmatic ads, listener subscriptions, and a Supporters Club. Spreaker exposes a documented public REST API (v2) over HTTPS at api.spreaker.com, authenticated with OAuth2, covering users, shows, episodes, playback and messaging, analytics/statistics, search and discovery, and advertising campaign management.
finops:
- has_sources: true
  method: generated
  name: Spreaker Finops
  primary_unit: ''
  service_category: Media and Podcasting
  slug: spreaker-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spreaker.png
layout: provider
modified: '2026-10-06'
name: Spreaker
nav: Providers
network: true
overview: 'Spreaker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Advertising API, Episodes API, Search and Discovery API, and 3 more. Tagged areas include Podcasts, Podcast Hosting, Audio, Media, and Monetization.


  The Spreaker catalog on APIs.io includes 1 Spectral governance ruleset.


  Spreaker''s developer surface includes authentication, documentation, and 11 more developer resources.'
plans:
- name: Spreaker Plans Pricing
  plan_count: 4
  slug: spreaker-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Spreaker Rate Limits
  slug: spreaker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Spreaker API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: spreaker-rules
scopes:
- name: Spreaker Scopes
  scope_count: 1
  slug: spreaker-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.41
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
    contract_quality: 53.9
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 32.4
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
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spreaker/spreaker-2026-09-02T160606.png
security:
- kind: authentication
  name: Spreaker Authentication
  slug: spreaker-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Spreaker Domain Security
  slug: spreaker-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Spreaker Vulnerability Disclosure
  slug: spreaker-vulnerability-disclosure
  summary_line: no policy recorded
slug: spreaker
tags:
- Podcasts
- Podcast Hosting
- Audio
- Media
- Monetization
- Analytics
website: https://www.spreaker.com
---
