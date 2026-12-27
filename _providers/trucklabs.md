---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.trucklabs.com'', ''status'': 301, ''note'': ''declared website redirects to https://conmet.com/solutions/truckwings/ — a different registrable domain (trucklabs.com -> conmet.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Website
  url: https://www.trucklabs.com
- group: other
  title: ''
  type: Product
  url: https://conmet.com/truckwings/
- group: company
  title: ''
  type: Blog
  url: https://conmet.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://conmet.com/support/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conmet.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/trucklabs/security/trucklabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trucklabs-domain-security.yml
created: '2026-07-17'
description: TruckLabs built TruckWings, an automated tractor-mounted aerodynamic device that closes the gap between the tractor and trailer to reduce aerodynamic drag, cutting fuel consumption by a proven 3-6% and eliminating roughly 7-10 metric tons of CO2 per truck each year with an 18-24 month payback. The device deploys automatically at highway speed and retracts below it, reduces buffeting and trailer sway in crosswinds, and installs on both new builds and retrofits in about two hours. TruckLabs was acquired by ConMet, and trucklabs.com now redirects to the ConMet TruckWings product line. As a hardware fuel-efficiency company, TruckLabs exposes no public developer API, SDK, or well-known discovery surface; this profile captures its identity and probed domain-security posture. Backed by Uncork Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trucklabs.png
layout: provider
modified: '2026-07-21'
name: TruckLabs
nav: Providers
network: true
overview: 'TruckLabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trucking, Fleet Management, Aerodynamics, and Fuel Efficiency.


  TruckLabs'' developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 4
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
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trucklabs/trucklabs-2026-09-02T164328.png
security:
- kind: domain-security
  name: TruckLabs Domain Security
  slug: trucklabs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: trucklabs
tags:
- Company
- Trucking
- Fleet Management
- Aerodynamics
- Fuel Efficiency
- Sustainability
- Hardware
- Truck Wings
- Telematics
website: https://www.trucklabs.com
---
