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
api_count: 1
apis:
- description: ClickPe provides a financial marketplace API documented at the developer portal.
  name: ClickPe API
  slug: clickpe-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/clickpe/llms/clickpe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clickpe-llms.txt
- group: other
  href: https://artifacts.apis.io/clickpe/hosts/clickpe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clickpe-hosts.yml
- group: other
  href: https://artifacts.apis.io/clickpe/vendors/clickpe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clickpe-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clickpe.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://clickpe.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clickpe.ai/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.clickpe.ai/
- group: company
  title: ''
  type: Blog
  url: https://clickpe.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.agent-onboarding.clickpe.ai/
- group: auth
  href: https://artifacts.apis.io/clickpe/security/clickpe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clickpe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clickpe.ai/
coverage:
  checked: '2026-12-14'
  detail: Developer portal pages render via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://dev.clickpe.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: ClickPe is a financial marketplace and RBI‑compliant lending service provider based in India. It enables users to compare and apply for personal loans, business loans, credit cards and savings accounts from regulated banks and NBFCs. The platform also offers optional read‑only Gmail bill‑sync and BBPS utility‑bill payments. ClickPe does not lend directly; all products are issued by partner banks.
image: https://clickpe.ai/opengraph-image?1382dbb82a6fa320
layout: provider
modified: '2026-12-14'
name: ClickPe
nav: Providers
network: true
overview: 'ClickPe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Marketplace, Loans, Credit Cards, and Savings.


  ClickPe''s developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 19.5
      score: 10.6
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ClickPe Domain Security
  slug: clickpe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clickpe
tags:
- Finance
- Marketplace
- Loans
- Credit Cards
- Savings
website: https://clickpe.ai/
---
