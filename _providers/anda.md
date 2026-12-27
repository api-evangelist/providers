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
  href: https://artifacts.apis.io/anda/security/anda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://andaafrica.com
- group: operate
  title: ''
  type: Support
  url: https://andaafrica.com/contactos/
created: '2026-07-17'
description: Anda (andaafrica.com) is an Angolan mobility and delivery company that operates ride-hailing and courier services using motorcycles, electric motorcycles, and tuk-tuks, integrating technology, finance, and sustainability to serve people and businesses across Angola. Anda runs a drive-to-own model that empowers drivers to own their vehicles through training (ANDA Academia), insurance, maintenance support, and safe operating hubs, turning informal transport work into stable livelihoods. Moto-taxi rides are fulfilled through the Yango app, alongside green electric-motorcycle options, tuk-tuk transport, and express delivery. The company is based in Talatona, Angola, and is a portfolio company of Speedinvest (invested 2025). Anda does not currently publish any public API or developer documentation; this profile captures the verified company identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anda.png
layout: provider
modified: '2026-07-17'
name: Anda
nav: Providers
network: true
overview: 'Anda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Ride Hailing, Delivery, and Transportation.


  Anda''s developer surface includes support and 2 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - angola
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 3.8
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
screenshot: https://apis.io/screenshots/anda/anda-2026-07-25T200216.png
security:
- kind: domain-security
  name: Anda Domain Security
  slug: anda-domain-security
  summary_line: TLSv1.3 · DMARC
slug: anda
tags:
- Company
- Mobility
- Ride Hailing
- Delivery
- Transportation
- Fintech
- Electric Vehicles
- Sustainability
- Africa
- Angola
website: https://andaafrica.com
---
