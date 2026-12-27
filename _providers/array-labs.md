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
  href: https://artifacts.apis.io/array-labs/hosts/array-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/array-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/array-labs/vendors/array-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/array-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/array-labs/security/array-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/array-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arraylabs.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arraylabs.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.arraylabs.io/updates
- group: operate
  title: ''
  type: Support
  url: https://www.arraylabs.io/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/array-labs/
coverage:
  checked: '2026-12-09'
  detail: Array Labs sells radar satellites, sensors and elevation data directly; www.arraylabs.io links no docs, API, SDK or developer page, llms.txt and sitemap.xml return 404, api.arraylabs.io and docs.arraylabs.io do not resolve, and the github.com/arraylabs org (pymyq, appdaemon) belongs to an unrelated home-automation developer.
  evidence:
  - status: 200
    url: https://www.arraylabs.io/
  - status: 200
    url: https://www.arraylabs.io/capabilities
  - status: 404
    url: https://www.arraylabs.io/llms.txt
  - status: 0
    url: https://api.arraylabs.io/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'Array Labs, Inc. is a Silicon Valley company that designs, builds and operates space-based radar satellites: turnkey modular radar sensors, multistatic radar satellite clusters supporting native 3D imaging and real-time moving target indication, and continuously refreshed global digital elevation models. It is backed by Y Combinator. Array Labs publishes no public API, developer documentation or SDK; its products are sold directly through its contact page.'
image: https://www.arraylabs.io/favicon.jpg
layout: provider
modified: '2026-12-09'
name: Array Labs
nav: Providers
network: true
overview: 'Array Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Satellite, Radar, and Synthetic Aperture Radar.


  Array Labs'' developer surface includes engineering blog, support, and 6 more developer resources.'
plans:
- name: Array Labs Plans Pricing
  plan_count: 0
  slug: array-labs-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Array Labs Rate Limits
  slug: array-labs-rate-limits
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Array Labs Domain Security
  slug: array-labs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: array-labs
tags:
- Company
- Space
- Satellite
- Radar
- Synthetic Aperture Radar
- Earth Observation
- Geospatial
- Digital Elevation Models
website: https://www.arraylabs.io/
---
