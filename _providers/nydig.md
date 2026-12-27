---
access_model:
  confidence: low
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
- group: company
  title: ''
  type: Website
  url: https://nydig.com/
- group: start
  title: ''
  type: Login
  url: https://app.nydig.com/
- group: auth
  href: https://artifacts.apis.io/nydig/security/nydig-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nydig-domain-security.yml
created: '2026-07-17'
description: NYDIG is a vertically-integrated bitcoin and power company founded in 2017, operating at the intersection of power, compute, and sound money. It develops power infrastructure supporting bitcoin's proof-of-work security and low-cost energy, and provides institutional-grade financial infrastructure including regulated bitcoin custody, spot and derivatives trading, structuring, and financing. NYDIG was surfaced as a portfolio company of bessemer-venture-partners and added to the API Evangelist network. It exposes no public developer API, developer portal, or API documentation; access is through the authenticated institutional platform at app.nydig.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nydig.png
layout: provider
modified: '2026-07-20'
name: NYDIG
nav: Providers
network: true
overview: NYDIG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Bitcoin, Cryptocurrency, and Custody.
random_paper: 19
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 20.6
      score: 5.3
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.65
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nydig/nydig-2026-08-07T185827.png
security:
- kind: domain-security
  name: NYDIG Domain Security
  slug: nydig-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nydig
tags:
- Company
- Fintech
- Bitcoin
- Cryptocurrency
- Custody
- Trading
- Bitcoin Mining
- Institutional
website: https://nydig.com/
---
