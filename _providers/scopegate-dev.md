---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for ScopeGate's MCP proxy and permission management. Documentation at https://scopegate.dev/docs. No machine‑readable contract was found.
  name: ScopeGate API
  slug: scopegate-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/scopegate-dev/plans/scopegate-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scopegate-dev-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/scopegate-dev/authentication/scopegate-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scopegate-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/scopegate-dev/conformance/scopegate-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scopegate-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/scopegate-dev/hosts/scopegate-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scopegate-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scopegate.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scopegate.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://scopegate.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://scopegate.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://scopegate.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://scopegate.dev/blog
- group: auth
  href: https://artifacts.apis.io/scopegate-dev/security/scopegate-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scopegate-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scopegate.dev/
coverage:
  checked: '2026-11-24'
  detail: ScopeGate provides documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://scopegate.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ScopeGate provides a granular permission gateway for AI agents interacting via the Model Context Protocol (MCP). It enables developers to define per‑agent, per‑action access controls, audit trails, and revocation capabilities, offering both self‑hosted and cloud‑hosted options. The platform integrates with popular services like Google Drive, Gmail, Calendar, Slack, and Stripe, and supports open‑source deployment via GitHub.
image: https://scopegate.dev/og-image.png
layout: provider
modified: '2026-11-23'
name: ScopeGate
nav: Providers
network: true
overview: 'ScopeGate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Permissions, MCP, and Integration.


  ScopeGate''s developer surface includes authentication, pricing, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: ScopeGate Plans Pricing
  plan_count: 4
  slug: scopegate-dev-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 24.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.55
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ScopeGate Authentication
  slug: scopegate-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ScopeGate Domain Security
  slug: scopegate-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scopegate-dev
tags:
- Artificial Intelligence
- Security
- Permissions
- MCP
- Integration
website: https://scopegate.dev/
---
