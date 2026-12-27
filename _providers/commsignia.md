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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/commsignia/security/commsignia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commsignia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.commsignia.com/
- group: company
  title: ''
  type: Blog
  url: https://www.commsignia.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commsignia.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.commsignia.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commsignia
- group: other
  href: https://artifacts.apis.io/commsignia/privacy/commsignia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commsignia-privacy-policy.yml
created: '2026-07-17'
description: 'Commsignia is a Budapest-based V2X (Vehicle-to-Everything) technology company building connected vehicle and smart infrastructure solutions for the automotive and transportation industries. Its portfolio spans roadside units (RSUs) and onboard units (OBUs), a V2X software stack, and cloud services grouped into product suites: Roadway Intelligence, Emergency Safety, Fleet, Automotive, Smart Infrastructure, and Connected Vehicle. The company turns isolated roadway and vehicle data silos into real-world operational intelligence for safer roads and improved traffic flow. As of this enrichment pass Commsignia publishes no public developer API, REST/OpenAPI reference, SDK, or developer portal; technical integration is handled through direct engagement. It was surfaced as a portfolio company of Partech.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/commsignia.png
layout: provider
modified: '2026-07-18'
name: Commsignia
nav: Providers
network: true
overview: 'Commsignia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial, Energy & Iot, V2X, Connected Vehicles, and Smart Infrastructure.


  Commsignia''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - hungary
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commsignia/commsignia-2026-07-25T210140.png
security:
- kind: domain-security
  name: Commsignia Domain Security
  slug: commsignia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commsignia
tags:
- Company
- Industrial, Energy & Iot
- V2X
- Connected Vehicles
- Smart Infrastructure
- Automotive
- Transportation
- IoT
website: https://www.commsignia.com/
---
