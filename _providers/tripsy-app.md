---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tripsy-app/plans/tripsy-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tripsy-app-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tripsy-app/hosts/tripsy-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tripsy-app-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tripsy.app/
- group: company
  title: ''
  type: Newsroom
  url: https://tripsy.app/press
- group: auth
  href: https://artifacts.apis.io/tripsy-app/security/tripsy-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripsy-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tripsy.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tripsy.app/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tripsy.app/terms
- group: operate
  title: ''
  type: Support
  url: https://tripsy.app/support
- group: commercial
  title: ''
  type: Pricing
  url: https://tripsy.app/pro
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found at the API host.
  evidence:
  - status: 404
    url: https://api.tripsy.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Tripsy is a smart travel planner app that helps users organize flights, hotels, activities, expenses, and documents into a single itinerary. Users can share trips with others and receive real-time flight updates, making travel planning seamless and collaborative.
image: https://framerusercontent.com/images/LFPtY6iTqprXPhUjPQQWWU0vE.png
layout: provider
modified: '2026-11-27'
name: Tripsy
nav: Providers
network: true
overview: 'Tripsy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel Planner, Expense Tracking, and Calendar Sync.


  Tripsy''s developer surface includes support, pricing, and 8 more developer resources.'
plans:
- name: Tripsy Plans Pricing
  plan_count: 4
  slug: tripsy-app-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 41.1
    operational_transparency: 14.3
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tripsy Domain Security
  slug: tripsy-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tripsy-app
tags:
- Travel Planner
- Expense Tracking
- Calendar Sync
website: https://tripsy.app/
---
