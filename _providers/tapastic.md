---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/tapastic/security/tapastic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapastic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tapas.io
created: '2026-07-17'
description: Tapastic is the former brand of Tapas, a digital storytelling platform (Tapas Entertainment, a Kakao company) that hosts webcomics and web novels across romance, fantasy, action, drama, and other genres. Readers access serialized episodes through a free-with-premium model using an in-app "Ink" currency, and creators publish original and user-generated stories via the creators.tapas.io publishing portal. The original tapastic.com domain has been retired and now rebrands to tapas.io. As of this enrichment pass the platform exposes only a consumer web/mobile application and a content-creator publishing surface; it publishes no public developer API, OpenAPI specification, SDK, developer portal, or documented webhook/event surface. This profile was surfaced as a 500 Global portfolio company and remains a lead in the API Evangelist network with no API artifacts to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tapastic.png
layout: provider
modified: '2026-07-21'
name: Tapastic
nav: Providers
network: true
overview: Tapastic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Webcomics, Web Novels, Digital Publishing, and Entertainment.
random_paper: 17
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tapastic/tapastic-2026-09-02T162526.png
security:
- kind: domain-security
  name: Tapastic Domain Security
  slug: tapastic-domain-security
  summary_line: TLSv1.3
slug: tapastic
tags:
- Company
- Webcomics
- Web Novels
- Digital Publishing
- Entertainment
- Content Platform
- Consumer App
website: https://tapas.io
---
