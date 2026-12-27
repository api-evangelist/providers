---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JSON REST API for authentication, users/KYC, balances, beneficiaries, collections, collection requests, conversions, currencies, deductions, funding, internal transfers, payments, and webhook notifica
  name: Wallex Partner API
  slug: wallex-partner-api
artifact_total: 8
asyncapis:
- description: ''
  name: Wallex Webhooks
  slug: wallex-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.wallex.asia/en-sg/resources/articles
- group: company
  title: ''
  type: Website
  url: https://wallex.asia
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wallex.asia/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wallex.asia/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wallex.asia/docs/api/authentication/authenticate
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wallex.asia/docs/send-first-payment
- group: operate
  title: ''
  type: Support
  url: https://help.wallex.asia/
- group: auth
  href: https://artifacts.apis.io/wallex/authentication/wallex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wallex-authentication.yml
- group: design
  href: https://artifacts.apis.io/wallex/conventions/wallex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wallex-conventions.yml
- group: design
  href: https://artifacts.apis.io/wallex/errors/wallex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wallex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wallex/lifecycle/wallex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wallex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wallex/conformance/wallex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wallex-conformance.yml
- group: operate
  href: https://artifacts.apis.io/wallex/rate-limits/wallex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wallex-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/wallex/mcp/wallex-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wallex-mcp.yml
- group: design
  href: https://artifacts.apis.io/wallex/asyncapi/wallex-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wallex-webhooks.yml
- group: start
  href: https://artifacts.apis.io/wallex/sandbox/wallex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wallex-sandbox.yml
- group: design
  href: https://artifacts.apis.io/wallex/data-model/wallex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wallex-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wallex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/wallex/security/wallex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallex-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wallex/llms/wallex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wallex-llms.txt
created: '2026-07-17'
description: Wallex is a Singapore-headquartered cross-border payments and business banking platform for businesses across Southeast Asia and Greater China. Its Partner API is a JSON REST API that lets platforms embed multi-currency wallets, issue virtual collection accounts, run FX conversions, send cross-border payments to beneficiaries, and onboard and KYC their own members. The API is organised around a hierarchical account model (Standard and Partner accounts, Individual and Company entities, Regular and Lite KYC) and covers authentication, balances, beneficiaries, collections, collection requests, conversions, currencies, deductions, funding, internal transfers, payments, users, and webhooks. Wallex is a portfolio company of 500 Global.
image: https://docs.wallex.asia/img/wallex-icon.png
layout: provider
modified: '2026-10-06'
name: Wallex
nav: Providers
network: true
overview: 'Wallex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cross-Border Payments, Foreign Exchange, and Fintech.


  The Wallex catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Wallex''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, sandbox, and 13 more developer resources.'
random_paper: 13
rate_limits:
- limit_count: 2
  name: Wallex Rate Limits
  slug: wallex-rate-limits
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 26.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.1
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 25.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wallex/wallex-2026-09-02T170414.png
security:
- kind: authentication
  name: Wallex Authentication
  slug: wallex-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Wallex Domain Security
  slug: wallex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Onboard and screen a partner member
  slug: wallex-onboard-member
  url: https://artifacts.apis.io/wallex/skills/wallex-onboard-member.md
- name: Receive funds via a virtual collection account
  slug: wallex-receive-funds-collection
  url: https://artifacts.apis.io/wallex/skills/wallex-receive-funds-collection.md
- name: Send a cross-border payment
  slug: wallex-send-cross-border-payment
  url: https://artifacts.apis.io/wallex/skills/wallex-send-cross-border-payment.md
slug: wallex
tags:
- Company
- Payments
- Cross-Border Payments
- Foreign Exchange
- Fintech
- Collection
- B2B Payments
- Embedded Finance
- Southeast Asia
website: https://wallex.asia
---
