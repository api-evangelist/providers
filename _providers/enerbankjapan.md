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
- group: other
  href: https://artifacts.apis.io/enerbankjapan/hosts/enerbankjapan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enerbankjapan-hosts.yml
- group: other
  href: https://artifacts.apis.io/enerbankjapan/vendors/enerbankjapan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enerbankjapan-vendors.yml
- group: auth
  href: https://artifacts.apis.io/enerbankjapan/security/enerbankjapan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enerbankjapan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/enerbankjapan
created: '2026-12-01'
description: Enerbankjapan is a financial services company based in Japan, offering banking and loan products to consumers and businesses. The company provides APIs for account information, transaction history, loan applications, and payment processing. While detailed public documentation is limited, the organization is listed in secondary-market data sources and is slated for full profiling in the API Evangelist network.
layout: provider
modified: '2026-12-01'
name: Enerbankjapan
nav: Providers
network: true
overview: Enerbankjapan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Finance, and Japan.
random_paper: 0
score:
  band: minimal
  composite: 0.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 0.78
  coverage:
    artifact_dirs: 4
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 0.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enerbankjapan Domain Security
  slug: enerbankjapan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enerbankjapan
tags:
- Company
- Banking
- Finance
- Japan
website: https://equityzen.com/company/enerbankjapan
---
