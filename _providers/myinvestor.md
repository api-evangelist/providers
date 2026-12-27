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
  href: https://artifacts.apis.io/myinvestor/hosts/myinvestor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myinvestor-hosts.yml
- group: other
  href: https://artifacts.apis.io/myinvestor/vendors/myinvestor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myinvestor-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myinvestor.es/legal/aviso-legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.myinvestor.es/public/legal/Proteccion-de-datos-potenciales-clientes.pdf
- group: company
  title: ''
  type: Blog
  url: https://blog.myinvestor.es/
- group: auth
  href: https://artifacts.apis.io/myinvestor/security/myinvestor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myinvestor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myinvestor.es
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host.
  evidence:
  - status: 404
    url: https://api.myinvestor.es/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Myinvestor is a neobanking platform based in Spain that offers a range of investment services, including automated portfolios, access to over 2,000 funds, stock and ETF trading, pension plans, crypto assets, real‑estate crowdfunding, factoring, venture capital, and secondary‑home co‑ownership. It also provides multi‑currency accounts, premium dollar accounts, fixed‑rate deposits, insurance products through AXA, and a suite of payment cards. The service emphasizes transparency, low fees, and regulatory compliance, targeting both retail and professional investors.
image: https://cms.myinvestor.es/uploads/im_cuenta_2porciento_0f38c1f78e.png
layout: provider
modified: '2026-12-16'
name: Myinvestor
nav: Providers
network: true
overview: 'Myinvestor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Neobank, Investment, Fintech, and Spain.


  Myinvestor''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 20.4
      score: 9.4
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Myinvestor Domain Security
  slug: myinvestor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myinvestor
tags:
- Company
- Neobank
- Investment
- Fintech
- Spain
website: https://myinvestor.es
---
