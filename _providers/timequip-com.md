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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Timequip API provides programmatic access to project, task, and time tracking data.
  name: Timequip API
  slug: timequip-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/timequip-com/plans/timequip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timequip-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/timequip-com/well-known/timequip-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timequip-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/timequip-com/hosts/timequip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timequip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/timequip-com/vendors/timequip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/timequip-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://timequip.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://timequip.com/docs/getting-started/what-is-timequip
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Timequip
- group: auth
  href: https://artifacts.apis.io/timequip-com/security/timequip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timequip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timequip.com/
- group: docs
  title: ''
  type: Documentation
  url: https://timequip.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://timequip.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://timequip.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://timequip.com/privacy
coverage:
  checked: '2026-11-26'
  detail: Docs are served as a JavaScript single‑page app with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://timequip.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Timequip is a collaborative task and project management platform that offers drag-and-drop Kanban boards, time tracking, real‑time collaboration, customizable workflows, and seamless integrations with tools like GitHub and GitLab. It helps teams plan, execute, and analyze work in real time, boosting productivity across organizations of any size.
image: https://timequip.com/images/features-weekly-hours.png
layout: provider
modified: '2026-11-26'
name: Timequip
nav: Providers
network: true
overview: 'Timequip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Project Management, Collaboration, Time Tracking, Kanban, and Integration.


  Timequip''s developer surface includes getting-started guide, documentation, pricing, and 10 more developer resources.'
plans:
- name: Timequip Plans Pricing
  plan_count: 1
  slug: timequip-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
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
  name: Timequip Domain Security
  slug: timequip-com-domain-security
  summary_line: TLSv1.2 · HSTS
slug: timequip-com
tags:
- Project Management
- Collaboration
- Time Tracking
- Kanban
- Integration
website: https://timequip.com/
---
