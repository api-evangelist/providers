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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Vimeo OTT Agentic Access
  operation_count: 30
  slug: vimeo-ott-agentic-access
  summary_line: 30 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vhx.tv
  baseurl_source: declared
  description: Performance reports for the OTT service.
  name: Vimeo OTT Analytics API
  slug: vimeo-ott-analytics-api
- baseURL: https://api.vhx.tv
  baseurl_source: declared
  description: Short-lived tokens granting a customer access to the embeddable player.
  name: Vimeo OTT Authorizations API
  slug: vimeo-ott-authorizations-api
- baseURL: https://api.vhx.tv
  baseurl_source: declared
  description: Categories, series, seasons, movies, and playlists, and their items.
  name: Vimeo OTT Collections API
  slug: vimeo-ott-collections-api
- baseURL: https://api.vhx.tv
  baseurl_source: declared
  description: Subscribers, their product access, watchlists, and in-progress viewing.
  name: Vimeo OTT Customers API
  slug: vimeo-ott-customers-api
- baseURL: https://api.vhx.tv
  baseurl_source: declared
  description: Access agreements (subscription, rental, purchase) and their prices.
  name: Vimeo OTT Products API
  slug: vimeo-ott-products-api
- baseURL: https://api.vhx.tv
  baseurl_source: declared
  description: Transcoded content items and their playable file URLs.
  name: Vimeo OTT Videos API
  slug: vimeo-ott-videos-api
artifact_total: 21
collections:
- collection_type: open
  name: Vimeo OTT Analytics API
  slug: open-vimeo-ott-analytics-api
- collection_type: open
  name: Vimeo OTT Analytics Authorizations API
  slug: open-vimeo-ott-authorizations-api
- collection_type: open
  name: Vimeo OTT Analytics Collections API
  slug: open-vimeo-ott-collections-api
- collection_type: open
  name: Vimeo OTT Analytics Customers API
  slug: open-vimeo-ott-customers-api
- collection_type: open
  name: Vimeo OTT Analytics Products API
  slug: open-vimeo-ott-products-api
- collection_type: open
  name: Vimeo OTT Analytics Videos API
  slug: open-vimeo-ott-videos-api
- collection_type: open
  name: Vimeo OTT API
  slug: open-vimeo-ott
common:
- group: company
  title: ''
  type: Blog
  url: https://vimeo.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://vimeo.com/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/vimeo-ott/capabilities/vimeo-ott-capability-edges.yml
  title: Vimeo OTT Business Capability Map
  type: CapabilityMap
  url: capabilities/vimeo-ott-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vimeo-ott/agentic-access/vimeo-ott-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vimeo-ott-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vimeo-ott/security/vimeo-ott-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vimeo-ott-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vimeo-ott/security/vimeo-ott-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vimeo-ott-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vimeo-ott/authentication/vimeo-ott-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vimeo-ott-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vimeo
- group: company
  title: ''
  type: Website
  url: https://vimeo.com/ott
- group: docs
  title: ''
  type: Documentation
  url: https://dev.vhx.tv/docs/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vhx
- group: commercial
  href: https://artifacts.apis.io/vimeo-ott/plans/vimeo-ott-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vimeo-ott-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vimeo-ott/rate-limits/vimeo-ott-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vimeo-ott-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vimeo-ott/finops/vimeo-ott-finops.yml
  title: ''
  type: FinOps
  url: finops/vimeo-ott-finops.yml
created: '2026-07-11'
description: Vimeo OTT (formerly VHX) is a subscription video / over-the-top (OTT) platform for launching branded SVOD, TVOD, and live streaming services across web, mobile, and connected-TV apps. Its documented REST API at api.vhx.tv lets media companies programmatically manage customers, products (subscription, rental, and purchase access agreements), videos, and collections (categories, series, seasons, movies, playlists), plus watchlists, player authorizations, comments, live events, and analytics. The API is publicly documented at dev.vhx.tv and uses HTTP Basic authentication with an API key generated from the Vimeo OTT CMS; the platform itself is a paid product (Starter and Enterprise plans).
finops:
- has_sources: true
  method: generated
  name: Vimeo OTT Finops
  primary_unit: ''
  service_category: Media and Streaming
  slug: vimeo-ott-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vimeo-ott.png
layout: provider
modified: '2026-10-06'
name: Vimeo OTT
nav: Providers
network: true
overview: 'Vimeo OTT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Authorizations API, Collections API, and 3 more. Tagged areas include OTT, Video, SVOD, Streaming, and Media.


  The Vimeo OTT catalog on APIs.io includes 1 Spectral governance ruleset.


  Vimeo OTT''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: Vimeo OTT Plans Pricing
  plan_count: 2
  slug: vimeo-ott-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Vimeo OTT Rate Limits
  slug: vimeo-ott-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Vimeo OTT API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 2
  slug: vimeo-ott-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.89
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 58.8
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 32.9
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
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vimeo-ott/vimeo-ott-2026-09-02T165929.png
security:
- kind: authentication
  name: Vimeo OTT Authentication
  slug: vimeo-ott-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vimeo OTT Domain Security
  slug: vimeo-ott-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vimeo OTT Vulnerability Disclosure
  slug: vimeo-ott-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: vimeo-ott
tags:
- OTT
- Video
- SVOD
- Streaming
- Media
- Subscription
- VHX
website: https://vimeo.com/ott
---
