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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ensemble provides AI‑driven asset allocation tools via a REST API.
  name: Ensemble API
  slug: ensemble-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ensemble-markets/plans/ensemble-markets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ensemble-markets-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ensemble.markets/terms
- group: design
  href: https://artifacts.apis.io/ensemble-markets/conformance/ensemble-markets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ensemble-markets-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ensemble-markets/llms/ensemble-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ensemble-markets-llms.txt
- group: auth
  href: https://artifacts.apis.io/ensemble-markets/well-known/ensemble-markets-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ensemble-markets-security.txt
- group: auth
  href: https://artifacts.apis.io/ensemble-markets/well-known/ensemble-markets-ensemble-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ensemble-markets-ensemble-security.txt
- group: agent
  href: https://artifacts.apis.io/ensemble-markets/well-known/ensemble-markets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ensemble-markets-well-known.yml
- group: other
  href: https://artifacts.apis.io/ensemble-markets/hosts/ensemble-markets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ensemble-markets-hosts.yml
- group: other
  href: https://artifacts.apis.io/ensemble-markets/vendors/ensemble-markets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ensemble-markets-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.ensemble.markets/login
- group: auth
  href: https://artifacts.apis.io/ensemble-markets/security/ensemble-markets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ensemble-markets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ensemble-markets/security/ensemble-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ensemble-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ensemble.markets/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ensemble.markets/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.ensemble.markets/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ensemble.markets/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.ensemble.markets/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ensemble.markets/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ensemble.markets/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.ensemble.markets/v1/openapi.json
  - status: 401
    url: https://api.ensemble.markets/mcp
  - status: 200
    url: https://ensemble.markets/
  reason: partner-login
  state: gated
created: '2026-11-06'
description: Ensemble provides AI‑driven asset allocation tools for the agentic era. It offers a platform where users can build, test, and maintain investment models using large language model agents. The service supplies data, research tools, and infrastructure to support model creation, backtesting, and deployment, with integrations for Claude, Cursor, Codex, and other MCP clients. Users can access the API via REST, a CLI, or a web interface, and benefit from a free credit for new accounts. Ensemble aims to simplify complex financial strategies through AI assistance.
image: https://www.ensemble.markets/og/home.png?v=five-color-v2
layout: provider
modified: '2026-11-06'
name: Ensemble
nav: Providers
network: true
overview: 'Ensemble is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Investment, Asset Allocation, and Platform.


  Ensemble''s developer surface includes documentation, API reference, getting-started guide, support, and 15 more developer resources.'
plans:
- name: Ensemble Plans Pricing
  plan_count: 4
  slug: ensemble-markets-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 27.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.2
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ensemble Domain Security
  slug: ensemble-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ensemble Vulnerability Disclosure
  slug: ensemble-markets-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ensemble-markets
tags:
- Finance
- Artificial Intelligence
- Investment
- Asset Allocation
- Platform
website: https://ensemble.markets/
---
