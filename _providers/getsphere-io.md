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
- group: other
  href: https://artifacts.apis.io/getsphere-io/hosts/getsphere-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsphere-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsphere-io/vendors/getsphere-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsphere-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getsphere.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.getsphere.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getsphere.io/privacy
- group: auth
  href: https://artifacts.apis.io/getsphere-io/security/getsphere-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsphere-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsphere.io/
coverage:
  checked: '2026-11-10'
  detail: No public API documentation or OpenAPI spec was found after probing known hosts and documentation pages.
  evidence:
  - status: 404
    url: https://api.getsphere.io/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: Sphere is a calorie‑tracking app that lets users log meals quickly by snapping photos, scanning barcodes, or typing entries. It provides personalized nutrition plans, tracks macros, and offers AI‑powered meal recognition. The service aims to simplify food logging to support long‑term weight management and healthier habits.
layout: provider
modified: '2026-11-10'
name: Sphere
nav: Providers
network: true
overview: 'Sphere is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food Tracking, Health, Nutrition, Mobile App, and Lifestyle.


  Sphere''s developer surface includes support and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 8.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getsphere-io/getsphere-io-2026-12-08T212219.png
security:
- kind: domain-security
  name: Sphere Domain Security
  slug: getsphere-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getsphere-io
tags:
- Food Tracking
- Health
- Nutrition
- Mobile App
- Lifestyle
website: https://getsphere.io/
---
