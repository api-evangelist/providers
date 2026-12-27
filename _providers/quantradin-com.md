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
- description: Trading lab API providing endpoints for authentication, strategy management, and market data access.
  name: Quantradin API
  slug: quantradin-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/quantradin-com/plans/quantradin-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantradin-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quantradin-com/changelog/quantradin-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quantradin-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/quantradin-com/llms/quantradin-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantradin-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/quantradin-com/well-known/quantradin-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quantradin-com-security.txt
- group: agent
  href: https://artifacts.apis.io/quantradin-com/well-known/quantradin-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quantradin-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/quantradin-com/hosts/quantradin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quantradin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/quantradin-com/vendors/quantradin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quantradin-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quantradin.com/terms
- group: operate
  title: ''
  type: Support
  url: https://quantradin.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://quantradin.com/status
- group: auth
  title: ''
  type: Security
  url: https://quantradin.com/.well-known/security.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quantradin.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://quantradin.com/pricing
- group: start
  title: ''
  type: Login
  url: https://quantradin.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://quantradin.com/changelog
- group: auth
  href: https://artifacts.apis.io/quantradin-com/security/quantradin-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quantradin-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quantradin-com/security/quantradin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantradin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantradin.com/
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI or other machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 200
    url: https://api.quantradin.com/openapi.json
  - status: 200
    url: https://agent.quantradin.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Quantradin is a trading lab that lets users build AI‑driven trading strategies, which are graded on real market data using a paper‑money simulation. The platform offers free and paid plans, provides real‑time pricing, and emphasizes transparent, honest backtesting without real financial risk. It includes a Discord community, extensive learning resources, and a focus on ethical AI‑assisted trading.
layout: provider
modified: '2026-11-22'
name: Quantradin
nav: Providers
network: true
overview: 'Quantradin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trading, Artificial Intelligence, Backtesting, Paper Money, and Finance.


  Quantradin''s developer surface includes changelog, support, pricing, and 15 more developer resources.'
plans:
- name: Quantradin Plans Pricing
  plan_count: 2
  slug: quantradin-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 20.6
      score: 29.2
      weight: 0.15
    base: 23.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 71.4
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quantradin Domain Security
  slug: quantradin-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quantradin Vulnerability Disclosure
  slug: quantradin-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: quantradin-com
tags:
- Trading
- Artificial Intelligence
- Backtesting
- Paper Money
- Finance
website: https://quantradin.com/
---
