---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for wacli.me providing MCP gateway over HTTP. Documentation at https://wacli.me/docs. No machine‑readable contract discovered.
  name: wacli.me API
  slug: waclime-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/wacli-me/plans/wacli-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wacli-me-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wacli-me/changelog/wacli-me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wacli-me-changelog.yml
- group: design
  href: https://artifacts.apis.io/wacli-me/errors/wacli-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wacli-me-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/wacli-me/well-known/wacli-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wacli-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/wacli-me/hosts/wacli-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wacli-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/wacli-me/vendors/wacli-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wacli-me-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://wacli.me/changelog
- group: auth
  href: https://artifacts.apis.io/wacli-me/security/wacli-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wacli-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wacli.me/
- group: docs
  title: ''
  type: Documentation
  url: https://wacli.me/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://wacli.me/pricing
- group: company
  title: ''
  type: Blog
  url: https://wacli.me/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://wacli.me/status
- group: auth
  title: ''
  type: Security
  url: https://wacli.me/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wacli.me/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wacli.me/terms
- group: other
  title: ''
  type: Imprint
  url: https://wacli.me/imprint
- group: operate
  title: ''
  type: Roadmap
  url: https://wacli.me/roadmap
coverage:
  checked: '2026-11-28'
  detail: Documentation pages exist but no OpenAPI/AsyncAPI/GraphQL spec could be found.
  evidence:
  - status: 200
    url: https://wacli.me/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: wacli.me provides an open‑source gateway that turns a personal WhatsApp account into a Model Context Protocol (MCP) server. Users link their WhatsApp via a QR code, receive a bearer‑token endpoint, and can access chat history, search, send messages and more through any MCP‑compatible client. The service runs as a hosted alpha with free self‑hosting options and plans for multi‑account workspaces.
image: https://wacli.me/og.png
layout: provider
modified: '2026-11-28'
name: wacli.me
nav: Providers
network: true
overview: 'wacli.me is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, Open Source, MCP, WhatsApp, and Gateways.


  wacli.me''s developer surface includes changelog, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: wacli.me Plans Pricing
  plan_count: 1
  slug: wacli-me-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 22.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: wacli.me Domain Security
  slug: wacli-me-domain-security
  summary_line: TLSv1.3
slug: wacli-me
tags:
- Messaging
- Open Source
- MCP
- WhatsApp
- Gateways
website: https://wacli.me/
---
