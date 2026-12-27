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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Tiniest Cloud platform, providing endpoints for app deployment and management.
  name: Tiniest Cloud API
  slug: tiniest-cloud-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tiniest-cloud/plans/tiniest-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiniest-cloud-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tiniest-cloud/llms/tiniest-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiniest-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/tiniest-cloud/well-known/tiniest-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiniest-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/tiniest-cloud/hosts/tiniest-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tiniest-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/tiniest-cloud/vendors/tiniest-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tiniest-cloud-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://tiniest.cloud/changelog
- group: auth
  href: https://artifacts.apis.io/tiniest-cloud/security/tiniest-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiniest-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiniest.cloud/
- group: commercial
  title: ''
  type: Pricing
  url: https://tiniest.cloud/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiniest.cloud/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiniest.cloud/terms
- group: operate
  title: ''
  type: Support
  url: https://tiniest.cloud/support
- group: company
  title: ''
  type: Blog
  url: https://tiniest.cloud/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.tiniest.cloud/mcp
  - status: 200
    url: https://tiniest.cloud/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Tiniest Cloud is a platform that lets users build and deploy unlimited apps, websites, dashboards, and reports using AI agents like Claude Code, Codex, or Cursor. It provides free, secure hosting with built‑in sign‑in, live publishing, and an AI helper, enabling private or public deployment of tools instantly. The service emphasizes privacy, ease of use, and scalability for teams and individuals alike.
image: https://tiniest.cloud/og-2026-09.png
layout: provider
modified: '2026-11-26'
name: Tiniest Cloud
nav: Providers
network: true
overview: 'Tiniest Cloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Artificial Intelligence, Hosting, No-Code, and Free.


  Tiniest Cloud''s developer surface includes changelog, pricing, support, engineering blog, and 9 more developer resources.'
plans:
- name: Tiniest Cloud Plans Pricing
  plan_count: 3
  slug: tiniest-cloud-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.92
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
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
  name: Tiniest Cloud Domain Security
  slug: tiniest-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tiniest-cloud
tags:
- Cloud
- Artificial Intelligence
- Hosting
- No-Code
- Free
website: https://tiniest.cloud/
---
