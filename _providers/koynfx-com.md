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
- description: The KOYN FX API provides endpoints for workspace access, OAuth authentication, MCP tool integration, and TradeLocker connectivity as documented in the public developer guide.
  name: KOYN FX API
  slug: koyn-fx
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/koynfx-com/conformance/koynfx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koynfx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/koynfx-com/llms/koynfx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koynfx-com-llms.txt
- group: other
  href: https://artifacts.apis.io/koynfx-com/hosts/koynfx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koynfx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/koynfx-com/vendors/koynfx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koynfx-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/koynfx-com/security/koynfx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koynfx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koynfx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://koynfx.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koynfx.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://koynfx.com/terms
coverage:
  checked: '2026-11-14'
  detail: The provider's documentation site renders HTML without exposing an OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://koynfx.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: KOYN FX is an AI‑powered forex trading platform that offers agentic trading tools, auto‑pilot strategies, and integration with TradeLocker. Users can analyze markets, execute trades, and automate workflows via the MCP (Grok Bot) and connect through OAuth. The service provides a free tier with basic analysis and paid plans for advanced auto‑pilot features, risk management rails, and extended data access. It targets modern traders seeking smart‑money concepts and locked‑in range analysis, with a web‑based workspace accessible from any browser.
image: https://d0nrzu4brledfjel.public.blob.vercel-storage.com/koyn-fx/koynfx.com.png
layout: provider
modified: '2026-11-14'
name: KOYN FX
nav: Providers
network: true
overview: 'KOYN FX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Foreign Exchange, Trading, and Automation.


  KOYN FX''s developer surface includes documentation and 8 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.6
      score: 12.6
      weight: 0.15
    base: 14.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: KOYN FX Domain Security
  slug: koynfx-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: koynfx-com
tags:
- Company
- Artificial Intelligence
- Foreign Exchange
- Trading
- Automation
- AI Agents
website: https://koynfx.com/
---
