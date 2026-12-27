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
- group: auth
  href: https://artifacts.apis.io/vesttoo/security/vesttoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vesttoo-domain-security.yml
coverage:
  checked: '2026-09-02'
  detail: Vesttoo was liquidated in Chapter 11 (plan effective April 2024) and its domain now publishes MX and TXT records but no A, AAAA or CNAME, so vesttoo.com has no web host at all and every HTTPS probe fails at connection setup rather than returning a page.
  evidence:
  - status: 0
    url: https://vesttoo.com/
  - status: 0
    url: https://www.vesttoo.com/
  - status: 0
    url: https://vesttoo.com/.well-known/security.txt
  - status: 0
    url: https://vesttoo.com/openapi.json
  - status: 404
    url: https://api.github.com/orgs/vesttoo
  reason: defunct
  state: none
created: '2026-09-02'
description: Vesttoo Ltd. was an Israeli insurtech, founded in Tel Aviv in 2018, that operated a technology platform for insurance-linked securities and alternative risk transfer — matching insurers, reinsurers and MGAs seeking capacity with institutional investors in the capital markets, with an emphasis on non-catastrophe life and property/casualty risk. The company collapsed in 2023 after billions of dollars of counterfeit letters of credit were discovered being used as collateral on its platform. Vesttoo filed for Chapter 11 in Delaware in August 2023; a creditors' plan of liquidation was confirmed in early 2024 and went effective in April 2024, and the estate is now administered by the Vesttoo Creditors Liquidating Trust, which continues to pursue recovery litigation. The company no longer operates. Its domain publishes no web host, and no developer portal, API documentation, SDK or machine-readable contract survives at any reachable address.
layout: provider
modified: '2026-09-02'
name: Vesttoo
nav: Providers
network: true
overview: Vesttoo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Reinsurance, and Insurance-Linked Securities.
random_paper: 28
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 2
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vesttoo Domain Security
  slug: vesttoo-domain-security
  summary_line: DMARC
slug: vesttoo
tags:
- Company
- Insurance
- Insurtech
- Reinsurance
- Insurance-Linked Securities
- Alternative Risk Transfer
- Capital Markets
- Financial Services
- Defunct
---
