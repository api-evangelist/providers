---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RingMaster platform provides options research, signal rankings and automated strategies via a public API.
  name: RingMaster API
  slug: ringmaster-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/oheyinc-com/plans/oheyinc-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oheyinc-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/oheyinc-com/llms/oheyinc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oheyinc-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/oheyinc-com/well-known/oheyinc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oheyinc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oheyinc-com/hosts/oheyinc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oheyinc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oheyinc-com/vendors/oheyinc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oheyinc-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oheyinc.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oheyinc.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://oheyinc.com/pricing.html
- group: docs
  title: ''
  type: Documentation
  url: https://oheyinc.com/guides/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://oheyinc.com/guides/options-for-beginners.html
- group: auth
  href: https://artifacts.apis.io/oheyinc-com/security/oheyinc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oheyinc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oheyinc.com/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on the API host or documentation.
  evidence:
  - status: error
    url: https://api.oheyinc.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Ohey Inc is a small United States‑based company that operates the RingMaster platform, providing nightly quantitative options research, signal rankings and automated options strategies for US stocks. The service publishes a daily “book” of signals, offers free and paid membership plans, and includes tools such as AI‑assisted analysis, market maps, and gamma‑wall visualizations. All content is publicly available, with no personalized financial advice, and the company emphasizes transparent methodology and risk disclosures.
image: https://oheyinc.com/ringmaster-og.png?v=2
layout: provider
modified: '2026-11-19'
name: Ohey Inc.
nav: Providers
network: true
overview: 'Ohey Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Options, Quant Research, Stock Signals, Market Data, and Trading Tools.


  Ohey Inc.''s developer surface includes pricing, documentation, getting-started guide, and 9 more developer resources.'
plans:
- name: Ohey Inc. Plans Pricing
  plan_count: 2
  slug: oheyinc-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 20.6
      score: 20.2
      weight: 0.15
    base: 19.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ohey Inc. Domain Security
  slug: oheyinc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oheyinc-com
tags:
- Options
- Quant Research
- Stock Signals
- Market Data
- Trading Tools
website: https://oheyinc.com/
---
