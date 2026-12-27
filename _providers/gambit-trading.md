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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Gambit provides AI-driven market insights and trade thesis cards via its MCP API. Documentation is available at the Docs page.
  name: Gambit API
  slug: gambit-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gambit-trading/llms/gambit-trading-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gambit-trading-llms.txt
- group: agent
  href: https://artifacts.apis.io/gambit-trading/well-known/gambit-trading-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gambit-trading-well-known.yml
- group: other
  href: https://artifacts.apis.io/gambit-trading/hosts/gambit-trading-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gambit-trading-hosts.yml
- group: other
  href: https://artifacts.apis.io/gambit-trading/vendors/gambit-trading-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gambit-trading-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gambit.trading/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gambit.trading/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.gambit.trading/docs
- group: auth
  href: https://artifacts.apis.io/gambit-trading/security/gambit-trading-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gambit-trading-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gambit.trading/
coverage:
  checked: '2026-11-09'
  detail: Docs page returns HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.gambit.trading/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Gambit is an AI research desk for Hyperliquid that provides traders with market insights, trade opportunities, and decision support. It watches the market, ranks opportunities, and presents a thesis card with evidence, counterpoint, and potential invalidation conditions. Users can connect via MCP API to propose and confirm trades, leveraging AI tools while retaining final human control. The platform emphasizes transparency, risk awareness, and does not act as a custodian or broker.
layout: provider
modified: '2026-11-09'
name: Gambit
nav: Providers
network: true
overview: 'Gambit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Trading, Hyperliquid, and MCP.


  Gambit''s developer surface includes documentation and 8 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gambit-trading/gambit-trading-2026-12-08T211327.png
security:
- kind: domain-security
  name: Gambit Domain Security
  slug: gambit-trading-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: gambit-trading
tags:
- Company
- Artificial Intelligence
- Trading
- Hyperliquid
- MCP
website: https://www.gambit.trading/
---
