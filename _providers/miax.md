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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.miaxglobal.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.miaxglobal.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.miaxglobal.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.miaxglobal.com/company/about/leadership
- group: other
  href: https://artifacts.apis.io/miax/hosts/miax-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/miax-hosts.yml
- group: other
  href: https://artifacts.apis.io/miax/vendors/miax-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/miax-vendors.yml
- group: auth
  href: https://artifacts.apis.io/miax/security/miax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.miaxglobal.com
coverage:
  checked: '2026-12-19'
  detail: Typical OpenAPI endpoints (api.miaxglobal.com/openapi.json, ir.miaxglobal.com/openapi.json) returned errors or 404, and no documentation host is present.
  evidence:
  - status: 0
    url: https://api.miaxglobal.com/openapi.json
  - status: 404
    url: https://ir.miaxglobal.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: MIAX operates four U.S. options exchanges, a U.S. equities exchange, a futures exchange, and offshore exchanges in Bermuda and Guernsey. It provides trading platforms, market‑data products, and clearing services to member firms and other market participants. The company also offers commodity and financial data products and supports international asset‑class listings.
image: https://www.miaxglobal.com/sites/default/files/2022-05/MIAX_Metatag_Social_Image_R1.0.jpg
layout: provider
modified: '2026-12-15'
name: Miax
nav: Providers
network: true
overview: Miax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Options Exchange, Equities Exchange, Market Data, Commodities, and International Exchange.
random_paper: 31
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 20.6
      score: 11.2
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Miax Domain Security
  slug: miax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: miax
tags:
- Options Exchange
- Equities Exchange
- Market Data
- Commodities
- International Exchange
- Data Services
website: https://www.miaxglobal.com
---
