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
  - security
  - '{''url'': ''https://www.northone.com/'', ''status'': 301, ''note'': ''declared website redirects to https://relayfi.com/ — a different registrable domain (northone.com -> relayfi.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  type: Blog
  url: https://relayfi.com/blog/
- group: auth
  href: https://artifacts.apis.io/northone/security/northone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.northone.com/
created: '2026-07-17'
description: NorthOne was a mobile-first, API-enabled business banking platform for small businesses, freelancers, and startups, founded in 2016 by Eytan Bensoussan and Justin Adler with banking services provided by The Bancorp Bank, N.A. It offered the Connected Bank Account (a digital business checking account) with envelope budgeting, savings goals, bookkeeping and accounting integrations, cash deposits, and small-business lending, serving 320,000+ businesses and backed by Battery Ventures, Redpoint Ventures, and Tencent. As of 2026 the northone.com domain redirects to Relay (relayfi.com); NorthOne publishes no public developer API, developer portal, documentation, or OpenAPI.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/northone.png
layout: provider
modified: '2026-10-06'
name: NorthOne
nav: Providers
network: true
overview: 'NorthOne is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Business Banking, Fintech, and Financial Services.


  NorthOne''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.76
  coverage:
    artifact_dirs: 5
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
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/northone/northone-2026-08-07T185523.png
security:
- kind: domain-security
  name: NorthOne Domain Security
  slug: northone-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: northone
tags:
- Company
- Banking
- Business Banking
- Fintech
- Financial Services
- Small Business
- Payments
website: https://www.northone.com/
---
