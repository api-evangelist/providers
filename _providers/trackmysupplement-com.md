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
api_count: 1
apis:
- description: API for TrackMySupplement platform, providing endpoints to manage supplement tracking data.
  name: TrackMySupplement API
  slug: trackmysupplement-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/trackmysupplement-com/plans/trackmysupplement-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trackmysupplement-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/trackmysupplement-com/hosts/trackmysupplement-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trackmysupplement-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trackmysupplement-com/vendors/trackmysupplement-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trackmysupplement-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trackmysupplement.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trackmysupplement.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trackmysupplement.com/pricing
- group: start
  title: ''
  type: Login
  url: https://trackmysupplement.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.trackmysupplement.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.trackmysupplement.com/
- group: auth
  href: https://artifacts.apis.io/trackmysupplement-com/security/trackmysupplement-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackmysupplement-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trackmysupplement.com/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation pages.
  evidence:
  - status: 301
    url: https://api.trackmysupplement.com/openapi.json
  - status: 302
    url: https://dev.trackmysupplement.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TrackMySupplement provides a platform for users to track supplement ingredients and monitor their wellness effects. The service offers automated logging of supplement intake, detailed ingredient breakdowns, and personalized insights to help individuals achieve their health goals. Users can create custom supplement regimens, view historical data, and receive recommendations based on their tracked outcomes, all through an intuitive web interface.
layout: provider
modified: '2026-11-26'
name: TrackMySupplement
nav: Providers
network: true
overview: 'TrackMySupplement is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Supplements, Tracking, and Wellness.


  TrackMySupplement''s developer surface includes pricing, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: TrackMySupplement Plans Pricing
  plan_count: 2
  slug: trackmysupplement-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 17.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrackMySupplement Domain Security
  slug: trackmysupplement-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trackmysupplement-com
tags:
- Company
- Health
- Supplements
- Tracking
- Wellness
- Platform
website: https://trackmysupplement.com/
---
