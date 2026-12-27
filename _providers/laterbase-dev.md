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
- description: Connect your coding agent to Laterbase and see what each tool does.
  name: Laterbase API
  slug: laterbase-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/laterbase-dev/authentication/laterbase-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/laterbase-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/laterbase-dev/well-known/laterbase-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laterbase-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/laterbase-dev/hosts/laterbase-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laterbase-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/laterbase-dev/vendors/laterbase-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laterbase-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://laterbase.dev/sign-in
- group: auth
  href: https://artifacts.apis.io/laterbase-dev/security/laterbase-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laterbase-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://laterbase.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://laterbase.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://laterbase.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://laterbase.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laterbase.dev/terms
coverage:
  checked: '2026-11-15'
  detail: Documentation is a JavaScript-rendered site with no accessible OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://laterbase.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Laterbase provides a shared workspace for AI coding agents to store and retrieve context, pins, and backlogs. Teams can connect various AI tools like Claude, Cursor, and GitHub Copilot, enabling agents to pin code snippets, track issues, and automate workflows. The platform offers plugins, documentation, and a dashboard for managing pins, reviewing test flakiness, and handling webhook retries, helping developers reduce toil and improve productivity.
image: https://laterbase.dev/brand/og-image.png
layout: provider
modified: '2026-11-14'
name: Laterbase
nav: Providers
network: true
overview: 'Laterbase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Productivity, and Automation.


  Laterbase''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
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
  previous_composite: 15.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/laterbase-dev/laterbase-dev-2026-12-08T224000.png
security:
- kind: authentication
  name: Laterbase Authentication
  slug: laterbase-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Laterbase Domain Security
  slug: laterbase-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: laterbase-dev
tags:
- Company
- Artificial Intelligence
- Collaboration
- Productivity
- Automation
website: https://laterbase.dev/
---
