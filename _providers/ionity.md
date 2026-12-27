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
api_count: 1
apis:
- description: Provides access to charging station data, pricing and transaction services.
  name: IONITY API
  slug: ionity-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ionity/hosts/ionity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ionity-hosts.yml
- group: other
  href: https://artifacts.apis.io/ionity/vendors/ionity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ionity-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ionity.eu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ionity.eu/policies/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ionity.eu/hr/price
- group: company
  title: ''
  type: Newsroom
  url: https://www.ionity.eu/ionity/newsroom
- group: auth
  href: https://artifacts.apis.io/ionity/security/ionity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ionity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ionity.eu
- group: other
  href: https://artifacts.apis.io/ionity/privacy/ionity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ionity-privacy-policy.yml
coverage:
  checked: '2026-10-13'
  detail: The developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.ionity.eu/hr/price
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: IONITY operates a high-power electric vehicle (EV) charging network across Europe, offering fast, reliable charging stations in 24 countries. The company focuses on seamless mobility, providing drivers with subscription plans, fleet solutions, and a mobile app to locate and pay for charging. IONITY aims to accelerate the transition to electric transportation by expanding its infrastructure and delivering transparent pricing.
image: https://cdn.prod.website-files.com/66e197644ead7b648dbae27d/673c3eb7bac9f80df03d2969_IONITY_OG_IMG.jpg
layout: provider
modified: '2026-10-13'
name: IONITY
nav: Providers
network: true
overview: 'IONITY is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Infrastructure, Europe, and Mobility.


  IONITY''s developer surface includes support, pricing, and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 11.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 9.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/ionity/ionity-2026-11-03T134019.png
security:
- kind: domain-security
  name: IONITY Domain Security
  slug: ionity-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ionity
tags:
- Company
- EV Charging
- Infrastructure
- Europe
- Mobility
website: https://ionity.eu
---
