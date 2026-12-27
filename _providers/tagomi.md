---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://tagomi.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.coinbase.com/prime — a different registrable domain (tagomi.com -> coinbase.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/tagomi/security/tagomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tagomi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tagomi.com
created: '2026-07-17'
description: Tagomi was an institutional-grade cryptocurrency prime brokerage founded in 2018 in New York that offered smart order routing and cross-exchange best-execution across 14+ digital-asset venues, a library of advanced trading algorithms, post-trade reporting, and one-click settlement and custody for professional and institutional investors. Coinbase acquired Tagomi in May 2020 in an all-stock deal (reported at roughly $70-100M) and folded it in as the foundation of Coinbase Prime. The tagomi.com domain now 301-redirects to Coinbase Prime, and no independent Tagomi API, developer portal, or documentation surface remains.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tagomi.png
layout: provider
modified: '2026-07-21'
name: Tagomi
nav: Providers
network: true
overview: Tagomi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Prime Brokerage, Institutional Trading, and Digital Assets.
random_paper: 1
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 20.6
      score: 3.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.21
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
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tagomi/tagomi-2026-10-11T130604.png
security:
- kind: domain-security
  name: Tagomi Domain Security
  slug: tagomi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tagomi
tags:
- Company
- Cryptocurrency
- Prime Brokerage
- Institutional Trading
- Digital Assets
- Trading
- Acquired
website: https://tagomi.com
---
