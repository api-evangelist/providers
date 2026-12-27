---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    auth_clarity: bearer
    cli: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authentication and payment integration for x402 merchant trust checks. See auth.md for details.
  name: Gradient Decisions API
  slug: gradient-decisions-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/gradientdecisions-com/authentication/gradientdecisions-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gradientdecisions-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/gradientdecisions-com/well-known/gradientdecisions-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gradientdecisions-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gradientdecisions-com/hosts/gradientdecisions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gradientdecisions-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gradientdecisions-com/vendors/gradientdecisions-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gradientdecisions-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gradientdecisions.com/privacy
- group: auth
  href: https://artifacts.apis.io/gradientdecisions-com/security/gradientdecisions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gradientdecisions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gradientdecisions.com/
coverage:
  checked: '2026-11-10'
  detail: Provider docs are markdown with no OpenAPI or other machine‑readable contract discovered.
  evidence:
  - status: 200
    url: https://gradientdecisions.com/auth.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Gradient Decisions provides pre‑payment merchant trust checks for x402 agents via its MCP tool. The service helps merchants assess risk before payment, offering a simple integration point and detailed risk insights. It targets e‑commerce platforms and payment processors seeking to reduce fraud and improve transaction confidence.
layout: provider
modified: '2026-11-10'
name: Gradient Decisions
nav: Providers
network: true
overview: 'Gradient Decisions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fraud Prevention, Merchants, and MCP.


  Gradient Decisions'' developer surface includes authentication and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 19.5
      score: 9.5
      weight: 0.15
    base: 10.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gradientdecisions-com/gradientdecisions-com-2026-12-08T213055.png
security:
- kind: authentication
  name: Gradient Decisions Authentication
  slug: gradientdecisions-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gradient Decisions Domain Security
  slug: gradientdecisions-com-domain-security
  summary_line: TLSv1.3
slug: gradientdecisions-com
tags:
- Company
- Payments
- Fraud Prevention
- Merchants
- MCP
website: https://gradientdecisions.com/
---
