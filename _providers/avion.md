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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/avion/hosts/avion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avion-hosts.yml
- group: other
  href: https://artifacts.apis.io/avion/vendors/avion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avion-vendors.yml
- group: auth
  href: https://artifacts.apis.io/avion/security/avion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avion.health/
coverage:
  checked: '2026-12-09'
  detail: www.avion.health is a single marketing page for a drone medical-delivery service whose only calls to action are a contact form and "Schedule a Demo"; /docs and /api return 404 and api.avion.health and docs.avion.health do not resolve.
  evidence:
  - status: 200
    url: https://www.avion.health/
  - status: 404
    url: https://www.avion.health/docs
  - status: 404
    url: https://www.avion.health/api
  - status: 404
    url: https://www.avion.health/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Avion is a San Francisco-based, Y Combinator-backed company founded in 2018 that builds and operates autonomous eVTOL drones for medical delivery. Its drone-based digital health platform connects remote clinics with urban healthcare infrastructure, letting healthcare providers order medical supplies, schedule clinical sample transport to urban labs, and track deliveries in real time. Avion publishes no public API, SDK or developer documentation.
image: https://www.avion.health/avion_logo.png
layout: provider
modified: '2026-12-09'
name: Avion
nav: Providers
network: true
overview: Avion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Drone Delivery, Digital Health, Remote Healthcare, eVTOL, and Healthcare Platform.
plans:
- name: Avion Plans Pricing
  plan_count: 0
  slug: avion-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Avion Rate Limits
  slug: avion-rate-limits
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Avion Domain Security
  slug: avion-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: avion
tags:
- Drone Delivery
- Digital Health
- Remote Healthcare
- eVTOL
- Healthcare Platform
website: https://www.avion.health/
---
