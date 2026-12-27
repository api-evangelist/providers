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
- description: Fleet maintenance API documented in the Guides section.
  name: AUTOsist API
  slug: autosist-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/autosist/plans/autosist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autosist-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/autosist/hosts/autosist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autosist-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autosist.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autosist.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://autosist.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://autosist.com/press/
- group: docs
  title: ''
  type: Documentation
  url: https://autosist.com/resources/guides/
- group: company
  title: ''
  type: Blog
  url: https://autosist.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://autosist.com/blog/fleet-maintenance-vendor-onboarding/
- group: auth
  href: https://artifacts.apis.io/autosist/security/autosist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autosist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autosist.com/
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found; attempts to fetch https://autosist.com/openapi.json returned 404.
  evidence:
  - status: 404
    url: https://autosist.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: AUTOsist provides simple fleet maintenance software and management solutions for vehicle fleets. Their platform offers preventative maintenance scheduling, digital inspections, service history tracking, work orders, fuel management, parts inventory, user management, GPS tracking, and safety dash cams. Designed for construction, government, school bus, and public works fleets, AUTOsist helps organizations streamline operations, reduce downtime, and improve compliance through an intuitive web and mobile app experience.
layout: provider
modified: '2026-11-15'
name: AUTOsist
nav: Providers
network: true
overview: 'AUTOsist is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fleet Management, Maintenance, Software, Software-as-a-Service, and Vehicles.


  AUTOsist''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 7 more developer resources.'
plans:
- name: AUTOsist Plans Pricing
  plan_count: 3
  slug: autosist-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 20.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.43
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autosist/autosist-2026-12-08T193423.png
security:
- kind: domain-security
  name: AUTOsist Domain Security
  slug: autosist-domain-security
  summary_line: TLSv1.2 · DMARC
slug: autosist
tags:
- Fleet Management
- Maintenance
- Software
- Software-as-a-Service
- Vehicles
website: https://autosist.com/
---
