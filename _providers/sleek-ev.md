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
  href: https://artifacts.apis.io/sleek-ev/security/sleek-ev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleek-ev-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sleek-ev/llms/sleek-ev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sleek-ev-llms.txt
- group: company
  title: ''
  type: Website
  url: https://sleekev.com
- group: company
  title: ''
  type: Blog
  url: https://www.sleekev.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sleekev.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/sleek-ev/privacy/sleek-ev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sleek-ev-privacy-policy.yml
created: '2026-07-17'
description: Sleek EV (SLEEK EV) is a Thai-Singaporean electric motorcycle company founded in 2022, headquartered in Singapore with primary operations in Thailand. Under the mission "Sustainability must be affordable," it builds accessible electric two-wheelers — the TYPE-S, TYPE-E and TYPE-X motorcycles and the SLEEK Play 1.0 urban scooter — powered by its S-DRIVE powertrain and IP67-rated lithium-ion batteries (via Ampace/CATL). It runs the S-Charge fast-charging network (100+ stations across Bangkok) and a SLEEK App for vehicle monitoring, route planning and station finding, sold through a nationwide dealer network. BOI-certified and backed by ORZON Ventures (OR + 500 TukTuks), January Capital, A2D Ventures and Krungsri Finnovate. This is a consumer product company with no public developer/API surface.
image: https://www.sleekev.com/favicon.png
layout: provider
modified: '2026-07-21'
name: Sleek EV
nav: Providers
network: true
overview: 'Sleek EV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Electric Motorcycles, EV Charging, and Sustainability.


  Sleek EV''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sleek-ev/sleek-ev-2026-09-02T155832.png
security:
- kind: domain-security
  name: Sleek EV Domain Security
  slug: sleek-ev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sleek-ev
tags:
- Company
- Electric Vehicles
- Electric Motorcycles
- EV Charging
- Sustainability
- Mobility
- Thailand
- Southeast Asia
website: https://sleekev.com
---
