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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/orange-retail-finance/hosts/orange-retail-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orange-retail-finance-hosts.yml
- group: auth
  href: https://artifacts.apis.io/orange-retail-finance/security/orange-retail-finance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orange-retail-finance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orange-retail-finance/security/orange-retail-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orange-retail-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orangeretailfinance.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://orangeretailfinance.com
  - status: 200
    url: https://www.hiive.com/securities/orange-retail-finance-stock
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Orange Retail Finance (ORFIL) is a Reserve Bank of India (RBI) registered Non-Banking Financial Company (NBFC) based in India, offering a range of affordable financial solutions to semi‑urban and rural communities. It provides loan products such as Loan Against Property (LAP), housing loans, gold loans, and two‑wheeler loans, targeting SMEs and MSMEs. The company aims to empower lives through financial inclusion, bridging gaps in access to credit across tier‑2 regions.
layout: provider
modified: '2026-12-17'
name: Orange Retail Finance
nav: Providers
network: true
overview: Orange Retail Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, NBFC, Loans, Small Business, and India.
random_paper: 11
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 5.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.77
  coverage:
    artifact_dirs: 7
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
    discoverability: 44.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orange Retail Finance Domain Security
  slug: orange-retail-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Orange Retail Finance Vulnerability Disclosure
  slug: orange-retail-finance-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: orange-retail-finance
tags:
- Finance
- NBFC
- Loans
- Small Business
- India
website: https://orangeretailfinance.com
---
