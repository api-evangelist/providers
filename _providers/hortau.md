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
api_count: 1
apis:
- description: Hortau provides a platform for precision irrigation data; the API is referenced but no machine‑readable contract was found.
  name: Hortau Platform API
  slug: hortau-platform-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hortau/hosts/hortau-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hortau-hosts.yml
- group: other
  href: https://artifacts.apis.io/hortau/vendors/hortau-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hortau-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hortau.com/fr/mentions-legales/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hortau
- group: auth
  href: https://artifacts.apis.io/hortau/security/hortau-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hortau-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hortau.com/
created: '2026-12-03'
description: Hortau provides precision irrigation management solutions for growers in Canada and the USA. Founded in 2002, the company offers real‑time soil tension sensor data via a mobile app, enabling optimized water and fertilizer application, automated irrigation scheduling, and detailed field analytics to improve crop yield and resource efficiency.
image: https://hortau.com/wp-content/uploads/2021/05/Hortau-flowchart-final.jpg
layout: provider
modified: '2026-12-03'
name: Hortau
nav: Providers
network: true
overview: Hortau is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Irrigation, Sensors, Precision Agriculture, and Water Management.
random_paper: 19
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hortau/hortau-2026-12-08T215049.png
security:
- kind: domain-security
  name: Hortau Domain Security
  slug: hortau-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hortau
tags:
- Agriculture
- Irrigation
- Sensors
- Precision Agriculture
- Water Management
website: https://hortau.com/
---
