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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tickerseer provides a public API documented at https://tickerseer.com/docs. No machine‑readable contract (OpenAPI, GraphQL, AsyncAPI, gRPC, WSDL) was found despite probing common locations and the doc
  name: Tickerseer API
  slug: tickerseer-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tickerseer-com/plans/tickerseer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tickerseer-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/tickerseer-com/security/tickerseer-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tickerseer-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tickerseer-com/conformance/tickerseer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickerseer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tickerseer-com/llms/tickerseer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickerseer-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tickerseer-com/well-known/tickerseer-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tickerseer-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tickerseer-com/well-known/tickerseer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tickerseer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tickerseer-com/hosts/tickerseer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickerseer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickerseer-com/vendors/tickerseer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tickerseer-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://tickerseer.com/login
- group: other
  title: ''
  type: Leadership
  url: https://tickerseer.com/stocks/TEAM
- group: start
  title: ''
  type: GettingStarted
  url: https://tickerseer.com/mcp-connector/setup
- group: auth
  href: https://artifacts.apis.io/tickerseer-com/security/tickerseer-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tickerseer-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tickerseer-com/security/tickerseer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickerseer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickerseer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tickerseer.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tickerseer.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickerseer.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickerseer.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://tickerseer.com/mcp
  - status: 200
    url: https://tickerseer.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Tickerseer provides AI‑driven stock valuation and receipt‑backed analysis for U.S.‑traded equities. It rates over a thousand stocks daily on valuation, expected return, and earnings catalysts, publishing calls on a public ledger. Founded in 2026 by Daniel Bechenea, the service offers transparent methodology, open data, and integrates with platforms like PostHog and TradingView.
image: https://tickerseer.com/brand/og-image.png?v=1790713287
layout: provider
modified: '2026-11-26'
name: Tickerseer
nav: Providers
network: true
overview: 'Tickerseer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Stock Valuation, Data Transparency, and US Markets.


  Tickerseer''s developer surface includes getting-started guide, documentation, pricing, and 15 more developer resources.'
plans:
- name: Tickerseer Plans Pricing
  plan_count: 3
  slug: tickerseer-com-plans-pricing
random_paper: 37
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 27.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tickerseer Domain Security
  slug: tickerseer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tickerseer Vulnerability Disclosure
  slug: tickerseer-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tickerseer-com
tags:
- Finance
- Artificial Intelligence
- Stock Valuation
- Data Transparency
- US Markets
website: https://tickerseer.com/
---
