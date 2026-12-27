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
- description: API for The Tasks app providing task management operations. Documentation is available at the Guides section, but no machine‑readable contract was found.
  name: Tasks API
  slug: tasks-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/thetasks-app/plans/thetasks-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thetasks-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thetasks-app/changelog/thetasks-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thetasks-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/thetasks-app/llms/thetasks-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thetasks-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/thetasks-app/well-known/thetasks-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thetasks-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/thetasks-app/hosts/thetasks-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thetasks-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/thetasks-app/vendors/thetasks-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thetasks-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thetasks.app/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://thetasks.app/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thetasks.app/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://thetasks.app/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mufasaYC
- group: operate
  title: ''
  type: ChangeLog
  url: https://thetasks.app/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://thetasks.app/guides/getting-started/
- group: auth
  href: https://artifacts.apis.io/thetasks-app/security/thetasks-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thetasks-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thetasks.app/
- group: company
  title: ''
  type: Blog
  url: https://thetasks.app/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://thetasks.app/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://thetasks.app/guides/
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are public HTML but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be located.
  evidence:
  - status: 200
    url: https://thetasks.app/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Msquare Labs Technologies Private Limited offers the Tasks app, a versatile to‑do list and workflow manager for Apple devices. Users can create simple lists, custom statuses, Kanban boards, Smart Lists, and automate tasks. The app syncs via private CloudKit across iPhone, iPad, Mac, Apple Watch and Vision Pro, supporting collaboration and optional paid upgrades for advanced features. It emphasizes privacy, seamless Apple ecosystem integration, and flexible workflow automation.
image: https://thetasks.app/social/og-tasks-5.png
layout: provider
modified: '2026-11-26'
name: Msquare Labs Technologies Private Limited
nav: Providers
network: true
overview: 'Msquare Labs Technologies Private Limited is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Msquare Labs Technologies Private Limited''s developer surface includes changelog, support, getting-started guide, engineering blog, pricing, documentation, and 12 more developer resources.'
plans:
- name: Msquare Labs Technologies Private Limited Plans Pricing
  plan_count: 4
  slug: thetasks-app-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 23.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Msquare Labs Technologies Private Limited Domain Security
  slug: thetasks-app-domain-security
  summary_line: TLSv1.3
slug: thetasks-app
tags:
- Company
website: https://thetasks.app/
---
