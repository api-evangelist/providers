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
- group: auth
  href: https://artifacts.apis.io/neuron-mobility/security/neuron-mobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuron-mobility-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rideneuron.com
- group: company
  title: ''
  type: Blog
  url: https://www.rideneuron.com/news/
- group: operate
  title: ''
  type: Support
  url: https://support.rideneuron.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rideneuron.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rideneuron.com/privacy/
created: '2026-07-17'
description: Neuron Mobility is a rental e-scooter and e-bike operator and micromobility technology developer running shared micromobility fleets in cities across Australia, the United Kingdom, and Canada. The company designs its own vehicles (including the N3 e-scooter), safety systems such as its patented Helmet Lock and ScootSafe rider training program, and the backend fleet-management, IoT, and geofencing technology that powers its rider apps and city operations. Backed by 500 Global, Neuron was surfaced as a portfolio-company lead and profiled in the API Evangelist network. As of this enrichment pass the company publishes no first-party developer API, GBFS data feed, or well-known discovery surface on its own domain; this profile captures its public web, legal, and support properties plus a live domain-security probe.
image: https://www.rideneuron.com/wp-content/uploads/2020/06/Neuron-page-banner-1024x576.png
layout: provider
modified: '2026-07-20'
name: Neuron Mobility
nav: Providers
network: true
overview: 'Neuron Mobility is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Micromobility, E-Scooter, E-Bikes, and Transportation.


  Neuron Mobility''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.8
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neuron-mobility/neuron-mobility-2026-08-07T185031.png
security:
- kind: domain-security
  name: Neuron Mobility Domain Security
  slug: neuron-mobility-domain-security
  summary_line: TLSv1.3 · HSTS
slug: neuron-mobility
tags:
- Company
- Micromobility
- E-Scooter
- E-Bikes
- Transportation
- Shared Mobility
- IoT
- Smart Cities
website: https://rideneuron.com
---
