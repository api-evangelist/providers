---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Screenshot API Documentation — Getting Started
  name: Screenshot API
  slug: screenshot-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/i2dev-com/rate-limits/i2dev-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/i2dev-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/i2dev-com/plans/i2dev-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/i2dev-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/i2dev-com/authentication/i2dev-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/i2dev-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/i2dev-com/scopes/i2dev-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/i2dev-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/i2dev-com/errors/i2dev-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/i2dev-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/i2dev-com/llms/i2dev-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/i2dev-com-llms.txt
- group: other
  href: https://artifacts.apis.io/i2dev-com/hosts/i2dev-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/i2dev-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/i2dev-com/vendors/i2dev-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/i2dev-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/i2dev-com/security/i2dev-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/i2dev-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://i2dev.com/
- group: docs
  title: ''
  type: Documentation
  url: https://snap.i2dev.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://snap.i2dev.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://snap.i2dev.com/docs#quickstart
- group: operate
  title: ''
  type: Support
  url: https://i2dev.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/i2Dev-com
- group: commercial
  title: ''
  type: Pricing
  url: https://snap.i2dev.com/pricing
coverage:
  checked: '2026-10-31'
  detail: Public documentation exists at https://snap.i2dev.com/docs but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract is published.
  evidence:
  - status: 200
    url: https://snap.i2dev.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: i2dev is a platform offering a suite of developer tools under a single account, including Snap Visual Regression for automated visual testing in GitHub Actions, Snapdrift open‑source runner, and other utilities. The company focuses on providing small, focused tools that share unified authentication and billing, emphasizing data privacy, no ad‑funding, and transparent pricing. Their services aim to simplify developers' workflows by consolidating multiple tools into one cohesive ecosystem.
image: https://i2dev.com/assets/logo.svg
layout: provider
modified: '2026-10-30'
name: i2dev-com
nav: Providers
network: true
overview: 'i2dev-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Visual Regression, CI, and Open Source.


  i2dev-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 10 more developer resources.'
plans:
- name: i2dev-com Plans Pricing
  plan_count: 1
  slug: i2dev-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: i2dev-com Rate Limits
  slug: i2dev-com-rate-limits
scopes:
- name: i2dev-com Scopes
  scope_count: 1
  slug: i2dev-com-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.91
  coverage:
    artifact_dirs: 22
    catalog_earned: 48.0
    catalog_earned_first_party: 16.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/i2dev-com/i2dev-com-2026-11-03T133558.png
security:
- kind: authentication
  name: i2dev-com Authentication
  slug: i2dev-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: i2dev-com Domain Security
  slug: i2dev-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: i2dev-com
tags:
- Company
- Developer Tools
- Visual Regression
- CI
- Open Source
- Software-as-a-Service
website: https://i2dev.com/
---
