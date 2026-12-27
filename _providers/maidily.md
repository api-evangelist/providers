---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 1
common:
- group: commercial
  href: https://artifacts.apis.io/maidily/plans/maidily-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maidily-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maidily/conformance/maidily-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maidily-conformance.yml
- group: other
  href: https://artifacts.apis.io/maidily/hosts/maidily-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maidily-hosts.yml
- group: other
  href: https://artifacts.apis.io/maidily/vendors/maidily-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maidily-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.maidily.com/api-access/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.maidily.com/
- group: operate
  title: ''
  type: Support
  url: https://www.maidily.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://cleaninghq.maidily.com
coverage:
  checked: '2026-11-30'
  detail: API reference page is HTML without a machine‑readable OpenAPI/Swagger spec.
  evidence:
  - status: 200
    url: https://www.maidily.com/api-access/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Maidily provides an all‑in‑one platform for cleaning businesses, offering scheduling, bookings, payments, team management, AI‑assistant features and analytics. Built by industry experts, it aims to simplify operations with fair unlimited‑user pricing and enterprise‑grade security. The service supports residential, commercial, Airbnb and specialty cleaning solutions, and integrates with QuickBooks and other tools.
layout: provider
modified: '2026-11-29'
name: Maidily
nav: Providers
network: true
overview: 'Maidily is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cleaning, Software-as-a-Service, Business Software, Scheduling, and Payments.


  Maidily''s developer surface includes API reference, getting-started guide, support, engineering blog, and 4 more developer resources.'
plans:
- name: Maidily Plans Pricing
  plan_count: 4
  slug: maidily-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.25
      facet: regulatory
      mean: 19.5
      score: 4.5
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maidily/maidily-2026-12-08T225749.png
slug: maidily
tags:
- Cleaning
- Software-as-a-Service
- Business Software
- Scheduling
- Payments
---
