---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Brickway API for managing collections and builds
  name: Brickway API
  slug: brickway-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/brickway-app/plans/brickway-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brickway-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brickway-app/conformance/brickway-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brickway-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brickway-app/well-known/brickway-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brickway-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/brickway-app/hosts/brickway-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brickway-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/brickway-app/vendors/brickway-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brickway-app-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brickway.app/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.brickway.app/login/
- group: auth
  href: https://artifacts.apis.io/brickway-app/security/brickway-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brickway-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brickway.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://brickway.app/pricing/
- group: company
  title: ''
  type: About
  url: https://brickway.app/about/
- group: other
  href: https://artifacts.apis.io/brickway-app/privacy/brickway-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brickway-app-privacy-policy.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.brickway.app/openapi.json
  - status: 401
    url: https://api.brickway.app/mcp
  - status: 200
    url: https://brickway.app/
  reason: partner-login
  state: gated
created: '2026-11-03'
description: Brickway provides a LEGO® and alt‑brick collection and build tracker app. Users can track sets from wish‑list to built, monitor minifig counts, scan sealed boxes, and share collections with family. The service offers a 14‑day free trial and a subscription for full features, supporting iOS, Android, and web platforms.
layout: provider
modified: '2026-11-03'
name: Brickway
nav: Providers
network: true
overview: 'Brickway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LEGO, Collection, Tracker, and Mobile App.


  Brickway''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Brickway Plans Pricing
  plan_count: 4
  slug: brickway-app-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Brickway Domain Security
  slug: brickway-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brickway-app
tags:
- Company
- LEGO
- Collection
- Tracker
- Mobile App
website: https://brickway.app/
---
