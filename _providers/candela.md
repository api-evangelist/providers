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
  href: https://artifacts.apis.io/candela/security/candela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candela-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://candela.com/
- group: company
  title: ''
  type: Blog
  url: https://candela.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://candela.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://candela.com/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://candela.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/candela/privacy/candela-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/candela-privacy-policy.yml
created: '2026-07-17'
description: Candela is a Swedish manufacturer of electric hydrofoiling boats and ferries, on a mission to decarbonize waterborne transportation. Its proprietary computer-controlled hydrofoil system, C-Pod electric propulsion, and C-Foil technology lift the hull clear of the water to cut energy consumption by roughly 80% versus conventional planing hulls, enabling silent, long-range, zero-emission travel. Products span leisure craft (the C-8 and C-7 dayboats) and professional vessels (the P-12 electric ferry and shuttle for public and commercial transport). Backed by EQT Ventures, Candela is a hardware and mobility company; as of this profile it publishes no public developer API, SDKs, or API documentation. This record captures its public web presence and domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/candela.png
layout: provider
modified: '2026-07-18'
name: Candela
nav: Providers
network: true
overview: 'Candela is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sustainability, Electric Boats, Hydrofoil, and Marine Transportation.


  Candela''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/candela/candela-2026-07-25T204336.png
security:
- kind: domain-security
  name: Candela Domain Security
  slug: candela-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: candela
tags:
- Company
- Sustainability
- Electric Boats
- Hydrofoil
- Marine Transportation
- Clean Energy
- Mobility
- Zero Emission
- Sweden
website: https://candela.com/
---
