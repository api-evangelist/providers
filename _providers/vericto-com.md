---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  - sandbox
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for integrating Vericto's AI guardrails, providing rule management, policy enforcement, and audit reporting.
  name: Vericto API
  slug: vericto-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/vericto-com/plans/vericto-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vericto-com-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/vericto-com/sandbox/vericto-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vericto-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://vericto.com/trust
- group: design
  href: https://artifacts.apis.io/vericto-com/conformance/vericto-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vericto-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vericto-com/llms/vericto-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vericto-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/vericto-com/well-known/vericto-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vericto-com-security.txt
- group: agent
  href: https://artifacts.apis.io/vericto-com/well-known/vericto-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vericto-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vericto-com/hosts/vericto-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vericto-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vericto-com/vendors/vericto-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vericto-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/vericto-com/packages/vericto-com-packages.yml
  title: ''
  type: Packages
  url: packages/vericto-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vericto.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://vericto.com/status
- group: auth
  title: ''
  type: Security
  url: https://vericto.com/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@vericto/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vericto.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.vericto.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vericto
- group: operate
  title: ''
  type: ChangeLog
  url: https://vericto.com/changelog
- group: auth
  href: https://artifacts.apis.io/vericto-com/security/vericto-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vericto-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vericto-com/security/vericto-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vericto-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vericto-com/security/vericto-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vericto-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vericto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vericto.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://vericto.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://vericto.com/blog
- group: operate
  title: ''
  type: Support
  url: https://vericto.com/contact
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on API hosts.
  evidence:
  - status: 404
    url: https://api.vericto.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Vericto provides database guardrails for AI agents, offering SQL guardrails that block destructive statements, data masking for sensitive columns, per‑agent access allowlists, rule simulation, and policy management. Its platform includes a proxy, API and CLI for PostgreSQL and MySQL, audit trails with signed reports, and open‑source components under AGPL‑3.0 and Apache‑2.0. Vericto aims to secure AI‑driven data access across CI/CD pipelines and enterprise environments.
image: https://vericto.com/og/vericto-en.png
layout: provider
modified: '2026-11-27'
name: Vericto
nav: Providers
network: true
overview: 'Vericto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Database, Security, and Guardrails.


  Vericto''s developer surface includes sandbox, changelog, documentation, pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: Vericto Plans Pricing
  plan_count: 4
  slug: vericto-com-plans-pricing
random_paper: 8
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    base: 37.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.64
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vericto Domain Security
  slug: vericto-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vericto Vulnerability Disclosure
  slug: vericto-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Vericto Trust Center
  slug: vericto-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: vericto-com
tags:
- Company
- Artificial Intelligence
- Database
- Security
- Guardrails
website: https://vericto.com/
---
