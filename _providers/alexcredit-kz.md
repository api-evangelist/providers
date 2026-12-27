---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: false
    cli: false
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for AlexCredit micro‑loan marketplace (MCP JSON‑RPC)
  name: AlexCredit API
  slug: alexcredit-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/alexcredit-kz/llms/alexcredit-kz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alexcredit-kz-llms.txt
- group: agent
  href: https://artifacts.apis.io/alexcredit-kz/mcp/alexcredit-kz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alexcredit-kz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alexcredit-kz/well-known/alexcredit-kz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alexcredit-kz-well-known.yml
- group: other
  href: https://artifacts.apis.io/alexcredit-kz/hosts/alexcredit-kz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alexcredit-kz-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alexcredit.kz/privacy
- group: auth
  href: https://artifacts.apis.io/alexcredit-kz/security/alexcredit-kz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alexcredit-kz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alexcredit.kz/
- group: other
  href: https://artifacts.apis.io/alexcredit-kz/privacy/alexcredit-kz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alexcredit-kz-privacy-policy.yml
created: '2026-11-01'
description: AlexCredit is a financial marketplace in Kazakhstan offering micro‑loans ranging from 10 000 to 1 000 000 tenge from licensed micro‑finance organisations (MFO). The platform lets users compare loan offers, apply for various products such as virtual cards, 0 % interest loans, and view reviews. It provides transparent terms, interest rates, repayment schedules, and detailed information on each MFO, helping consumers make informed borrowing decisions across a wide range of financial products.
image: https://alexcredit.kz/logo-text.svg
layout: provider
mcp_servers:
- description: Remote MCP server at alexcredit.kz.
  name: AlexCredit MCP Server
  slug: alexcredit-kz-mcp-yml
modified: '2026-11-01'
name: AlexCredit
nav: Providers
network: true
overview: AlexCredit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Kazakhstan, Lending, Microfinance, and Consumer.
plans:
- name: AlexCredit Plans Pricing
  plan_count: 0
  slug: alexcredit-kz-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: AlexCredit Rate Limits
  slug: alexcredit-kz-rate-limits
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.68
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kazakhstan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alexcredit-kz/alexcredit-kz-2026-12-08T191907.png
security:
- kind: authentication
  name: AlexCredit Authentication
  slug: alexcredit-kz-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AlexCredit Domain Security
  slug: alexcredit-kz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: alexcredit-kz
tags:
- Finance
- Kazakhstan
- Lending
- Microfinance
- Consumer
website: https://alexcredit.kz/
---
