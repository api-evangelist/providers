---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/stocklens-com/plans/stocklens-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stocklens-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://stocklens.com/security-policy.txt
- group: auth
  href: https://artifacts.apis.io/stocklens-com/authentication/stocklens-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stocklens-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/stocklens-com/llms/stocklens-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stocklens-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/stocklens-com/well-known/stocklens-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stocklens-com-security.txt
- group: agent
  href: https://artifacts.apis.io/stocklens-com/well-known/stocklens-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stocklens-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stocklens-com/hosts/stocklens-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stocklens-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stocklens-com/vendors/stocklens-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stocklens-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stocklens.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stocklens.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://stocklens.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://stocklens.com/stock/TEAM
- group: docs
  title: ''
  type: Documentation
  url: https://stocklens.com/guides/personal-finance-in-claude
- group: start
  title: ''
  type: GettingStarted
  url: https://stocklens.com/features/ai-integrations
- group: auth
  href: https://artifacts.apis.io/stocklens-com/security/stocklens-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stocklens-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stocklens-com/security/stocklens-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stocklens-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stocklens.com/
coverage:
  checked: '2026-11-26'
  detail: OpenAPI spec at https://api.stocklens.com/openapi.json returns HTTP 429, indicating access is gated behind authentication.
  evidence:
  - status: 429
    url: https://api.stocklens.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-26'
description: StockLens is a web-based stock research tool for self-directed investors. It scores listed companies within their own market using fundamentals, technical, risk, sentiment, and macro signals, providing detailed explanations and portfolio monitoring features. The service runs entirely in a web browser at stocklens.com and is operated by Stock Lens Inc., based in Toronto, Canada.
image: https://stocklens.com/stocklens-link-preview.jpg
layout: provider
modified: '2026-11-26'
name: Stock Lens
nav: Providers
network: true
overview: 'Stock Lens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Stock Analysis, Investment, Data, and Web App.


  Stock Lens'' developer surface includes authentication, pricing, documentation, getting-started guide, and 13 more developer resources.'
plans:
- name: Stock Lens Plans Pricing
  plan_count: 3
  slug: stocklens-com-plans-pricing
random_paper: 26
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    base: 24.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Stock Lens Authentication
  slug: stocklens-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stock Lens Domain Security
  slug: stocklens-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Stock Lens Vulnerability Disclosure
  slug: stocklens-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stocklens-com
tags:
- Finance
- Stock Analysis
- Investment
- Data
- Web App
website: https://stocklens.com/
---
