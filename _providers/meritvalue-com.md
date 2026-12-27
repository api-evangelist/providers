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
api_count: 1
apis:
- description: Developer API for MeritValue valuation engine, providing endpoints for company valuations and financial data.
  name: MeritValue API
  slug: meritvalue-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/meritvalue-com/plans/meritvalue-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meritvalue-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/meritvalue-com/llms/meritvalue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meritvalue-com-llms.txt
- group: other
  href: https://artifacts.apis.io/meritvalue-com/hosts/meritvalue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meritvalue-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/meritvalue-com/vendors/meritvalue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meritvalue-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meritvalue.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.meritvalue.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meritvalue.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meritvalue.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.meritvalue.com/t/DOCS
- group: auth
  href: https://artifacts.apis.io/meritvalue-com/security/meritvalue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meritvalue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meritvalue.com/
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are rendered as HTML with no machine‑readable spec, preventing contract discovery.
  evidence:
  - status: 200
    url: https://www.meritvalue.com/t/DOCS
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MeritValue provides a free, deterministic valuation engine that calculates intrinsic stock values for over 6,000 US‑listed companies using SEC filing data. The platform updates nightly, offering detailed financial metrics, cash‑flow analysis, and growth models without requiring user accounts. It also offers a developer API and MCP server for programmatic access, with paid plans for higher request limits. The service emphasizes transparency, footnoting every figure to its source filing, and includes educational resources on valuation methods.
image: https://www.meritvalue.com/opengraph-image
layout: provider
modified: '2026-11-18'
name: MeritValue
nav: Providers
network: true
overview: 'MeritValue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Valuation, SEC, and Open Data.


  MeritValue''s developer surface includes support, pricing, documentation, and 8 more developer resources.'
plans:
- name: MeritValue Plans Pricing
  plan_count: 3
  slug: meritvalue-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.78
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meritvalue-com/meritvalue-com-2026-12-08T230818.png
security:
- kind: domain-security
  name: MeritValue Domain Security
  slug: meritvalue-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meritvalue-com
tags:
- Finance
- Valuation
- SEC
- Open Data
website: https://www.meritvalue.com/
---
