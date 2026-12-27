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
- description: API for Wise Owl task‑list application.
  name: Wise Owl API
  slug: wise-owl-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/wiseowl-cat/changelog/wiseowl-cat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wiseowl-cat-changelog.yml
- group: agent
  href: https://artifacts.apis.io/wiseowl-cat/well-known/wiseowl-cat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wiseowl-cat-well-known.yml
- group: other
  href: https://artifacts.apis.io/wiseowl-cat/hosts/wiseowl-cat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wiseowl-cat-hosts.yml
- group: other
  href: https://artifacts.apis.io/wiseowl-cat/vendors/wiseowl-cat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wiseowl-cat-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wiseowl.cat/legal-notice/
- group: start
  title: ''
  type: SignUp
  url: https://wiseowl.cat/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wiseowl.cat/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://wiseowl.cat/changelog/
- group: auth
  href: https://artifacts.apis.io/wiseowl-cat/security/wiseowl-cat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiseowl-cat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wiseowl.cat/
coverage:
  checked: '2026-11-28'
  detail: The provider’s website offers human‑readable documentation but publishes no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://wiseowl.cat/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Wise Owl is a small independent project offering a free, browser‑based task‑list application for developers. It supports multiple languages, integrates with AI assistants like Claude and ChatGPT via an MCP endpoint, and synchronises tasks across devices when a user creates an account. All core features remain free, with a potential modest subscription in the future.
image: https://wiseowl.cat/og/ca.png
layout: provider
modified: '2026-11-28'
name: Wise Owl
nav: Providers
network: true
overview: 'Wise Owl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Task Management, Productivity, AI Integration, and Free.


  Wise Owl''s developer surface includes changelog, signup flow, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 13.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wise Owl Domain Security
  slug: wiseowl-cat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wiseowl-cat
tags:
- Company
- Task Management
- Productivity
- AI Integration
- Free
- Open Source
website: https://wiseowl.cat/
---
