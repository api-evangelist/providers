---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
- group: auth
  href: https://artifacts.apis.io/aisle-planner/security/aisle-planner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aisle-planner-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.aisleplanner.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aisle-planner-inc-
- group: company
  title: ''
  type: Website
  url: https://www.aisleplanner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.aisleplanner.com/
- group: commercial
  href: https://artifacts.apis.io/aisle-planner/plans/aisle-planner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aisle-planner-plans-pricing.yml
created: '2026-07-04'
description: Aisle Planner is a cloud-based business management platform for wedding and event professionals - planners, venues, caterers, florists, and photographers - bundling lead management, proposals/contracts with e-signatures, invoicing and online payments, timelines, budgets, guest and vendor management, seating charts, event websites, and online RSVP into one system. Aisle Planner does NOT publish a public, self-service developer API. There is no developer portal, no public API reference, and no OpenAPI definition. The only "API key" Aisle Planner issues is a private per-account key found in Business Settings that plugs into a single pre-built Zapier integration - triggers are new project, new lead, and payment received; actions are create wedding project, create event project, and create lead - it is not a general-purpose, self-serve REST API a third-party developer can register for and call directly.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aisle-planner.png
layout: provider
modified: '2026-07-04'
name: Aisle Planner
nav: Providers
network: true
overview: 'Aisle Planner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Weddings, Event Planning, Business Management, CRM, and Zapier.


  Aisle Planner''s developer surface includes engineering blog, documentation, and 4 more developer resources.'
plans:
- name: Aisle Planner Plans Pricing
  plan_count: 6
  slug: aisle-planner-plans-pricing
random_paper: 3
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aisle-planner/aisle-planner-2026-07-25T195450.png
security:
- kind: domain-security
  name: Aisle Planner Domain Security
  slug: aisle-planner-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aisle-planner
tags:
- Weddings
- Event Planning
- Business Management
- CRM
- Zapier
- Vertical SaaS
- Event Professionals
website: https://www.aisleplanner.com/
---
