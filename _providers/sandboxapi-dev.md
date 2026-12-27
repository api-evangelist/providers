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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sandboxapi-dev/plans/sandboxapi-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sandboxapi-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sandboxapi-dev/changelog/sandboxapi-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sandboxapi-dev-changelog.yml
- group: other
  href: https://artifacts.apis.io/sandboxapi-dev/hosts/sandboxapi-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sandboxapi-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sandboxapi-dev/vendors/sandboxapi-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sandboxapi-dev-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://sandboxapi.dev/playground
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sandboxapi
- group: operate
  title: ''
  type: ChangeLog
  url: https://sandboxapi.dev/changelog
- group: auth
  href: https://artifacts.apis.io/sandboxapi-dev/security/sandboxapi-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sandboxapi-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sandboxapi.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://sandboxapi.dev/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://sandboxapi.dev/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sandboxapi.dev/terms/
coverage:
  checked: '2026-11-23'
  detail: Provider's docs page returns HTML for openapi.json but contains no machine‑readable OpenAPI document.
  evidence:
  - status: 200
    url: https://sandboxapi.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: SandboxAPI provides a code execution backend for AI agents and developers, offering gVisor‑isolated sandbox environments for running untrusted code in multiple languages. It supports free and paid plans via RapidAPI, includes session persistence, package installation, streaming, and MCP integration, and is designed for use cases such as AI‑agent tooling, coding interviews, and educational platforms.
image: https://sandboxapi.dev/img/og-default.png
layout: provider
modified: '2026-11-23'
name: SandboxAPI
nav: Providers
network: true
overview: 'SandboxAPI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Code Execution, Sandbox, Developer Tools, and Platform.


  SandboxAPI''s developer surface includes changelog, sandbox, documentation, pricing, and 8 more developer resources.'
plans:
- name: SandboxAPI Plans Pricing
  plan_count: 4
  slug: sandboxapi-dev-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.98
      facet: regulatory
      mean: 15.1
      score: 8.6
      weight: 0.15
    base: 19.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SandboxAPI Domain Security
  slug: sandboxapi-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sandboxapi-dev
tags:
- Artificial Intelligence
- Code Execution
- Sandbox
- Developer Tools
- Platform
website: https://sandboxapi.dev/
---
