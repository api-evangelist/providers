---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/percipient-ai/rate-limits/percipient-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/percipient-ai-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://percipient.ai/
- group: company
  title: ''
  type: Blog
  url: https://percipient.ai/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://percipient.ai/feed/
- group: agent
  href: https://artifacts.apis.io/percipient-ai/llms/percipient-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/percipient-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/percipient-ai/security/percipient-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/percipient-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/percipient-ai/plans/percipient-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/percipient-ai-plans-pricing.yml
coverage:
  checked: '2026-08-26'
  detail: 'Percipient.ai sells Mirage as a deployed analyst platform to US Government and intelligence customers, not as an integrable product: the entire public site is four WordPress pages (home, About Mirage, Meet Our Team, News) with no developer, docs, API or sign-up link anywhere in the navigation or footer, and the only other live host, the deployed Mirage FMV application at fmv-mirage.global.percipient.ai, serves a login SPA with a 404 on every contract and /.well-known/ path.'
  evidence:
  - status: 200
    url: https://percipient.ai/
  - status: 404
    url: https://percipient.ai/openapi.json
  - status: 404
    url: https://percipient.ai/.well-known/api-catalog
  - status: 200
    url: https://fmv-mirage.global.percipient.ai/
  - status: 404
    url: https://fmv-mirage.global.percipient.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Percipient.ai is a Silicon Valley artificial intelligence, machine learning and computer vision company, founded in 2017 by Founder & CEO Balan Ayyar, that builds Mirage - an intelligence analysis platform for United States national security and intelligence missions. Mirage performs faster-than-real-time exploitation of unstructured multimedia, visual and multi-INT data across three modules: an FMV module for full motion video, still imagery and multi-INT sensor data supporting identity creation, network discovery, pattern-of-life analysis and geo-correlation; a cloud GSM geospatial module providing geo-fenced alerting, change detection, custom object detection and temporal analysis; and a VRM vehicle recognition module delivered as a mobile appliance for mobile and fixed surveillance with home-station cross-mission correlation. The platform is deployed both at the edge for live stream ingest and in the cloud at petabyte scale, and has been operationally procured by organizations
  in the US Intelligence Community and the National Geospatial-Intelligence Agency. Percipient.ai sells Mirage through federal contracting vehicles and is listed as Awardable on the CDAO Tradewinds Solutions Marketplace. It operates no public developer program: as of August 2026 it publishes no API, developer portal, API reference, SDK or machine-readable contract of any kind.'
image: https://percipient.ai/wp-content/uploads/2020/07/preview.png
layout: provider
modified: '2026-08-26'
name: Percipient.ai
nav: Providers
network: true
overview: 'Percipient.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Computer Vision, National Security, and Defense.


  Percipient.ai''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Percipient.ai Plans Pricing
  plan_count: 0
  slug: percipient-ai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Percipient.ai Rate Limits
  slug: percipient-ai-rate-limits
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 13.3
      score: 4.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/percipient-ai/percipient-ai-2026-09-02T151034.png
security:
- kind: domain-security
  name: Percipient.ai Domain Security
  slug: percipient-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: percipient-ai
tags:
- Artificial Intelligence
- Machine Learning
- Computer Vision
- National Security
- Defense
- Intelligence Analysis
- Geospatial
- Video Analytics
- Government
website: https://percipient.ai/
---
