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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Reckon provides a pricing calculator API but no public machine‑readable contract was found.
  name: Reckon API
  slug: reckon-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/reckon-software/well-known/reckon-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reckon-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/reckon-software/hosts/reckon-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reckon-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/reckon-software/vendors/reckon-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reckon-software-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.reckon.software/auth/sign-in
- group: auth
  href: https://artifacts.apis.io/reckon-software/security/reckon-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reckon-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reckon.software/
- group: docs
  title: ''
  type: Documentation
  url: https://www.reckon.software/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reckon.software/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reckon.software/legal/terms
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.reckon.software/legal/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reckon.software/pricing
coverage:
  checked: '2026-11-22'
  detail: Docs are public HTML/markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract is available.
  evidence:
  - status: 200
    url: https://www.reckon.software/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Reckon provides deterministic pricing tools for software agencies, enabling transparent cost calculations for projects. Their platform offers a calculator that uses immutable statements, versioned estimates, and audit trails to produce reproducible pricing proposals. It integrates with services like QuickBooks and supports solo or team workflows, emphasizing data provenance and compliance.
layout: provider
modified: '2026-11-22'
name: Reckon
nav: Providers
network: true
overview: 'Reckon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pricing, Software Agencies, Deterministic Pricing, Commercial Record, and Integration.


  Reckon''s developer surface includes documentation, pricing, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.71
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reckon Domain Security
  slug: reckon-software-domain-security
  summary_line: TLSv1.3 · HSTS
slug: reckon-software
tags:
- Pricing
- Software Agencies
- Deterministic Pricing
- Commercial Record
- Integration
website: https://reckon.software/
---
