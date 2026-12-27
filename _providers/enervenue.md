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
  href: https://artifacts.apis.io/enervenue/security/enervenue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enervenue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enervenue.com
- group: other
  title: ''
  type: Technology
  url: https://enervenue.com/technology/
- group: other
  title: ''
  type: Products
  url: https://enervenue.com/products/
- group: start
  title: ''
  type: IndustryHub
  url: https://enervenue.com/industry-hub/
- group: company
  title: ''
  type: About
  url: https://enervenue.com/about/
- group: operate
  title: ''
  type: ContactSales
  url: https://enervenue.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://enervenue.com/careers/
- group: operate
  title: ''
  type: Support
  url: https://enervenue.com/support/
- group: docs
  title: ''
  type: Documentation
  url: https://enervenue.com/documentation/
- group: other
  title: ''
  type: Articles
  url: https://enervenue.com/articles/
- group: company
  title: ''
  type: Press
  url: https://enervenue.com/press/
- group: learn
  title: ''
  type: Videos
  url: https://enervenue.com/videos/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/enervenue/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@EnerVenue
created: '2026-05-24'
description: EnerVenue is a Fremont, California-based energy infrastructure company building long-duration stationary energy storage using a metal-hydrogen (nickel-hydrogen) battery chemistry derived from NASA-heritage technology that has powered the Hubble Space Telescope and the International Space Station since the 1980s. Co-founded by Stanford materials scientist Professor Yi Cui, EnerVenue refined the orbital nickel-hydrogen cell into a grid-scale "Energy Storage Vessel" (ESV) targeting a 30-year, 30,000+ cycle service life with 100% usable depth of discharge, ~90% round-trip efficiency, an operating range of -20 C to +60 C, no thermal runaway risk, and no active thermal management. The ESV's aqueous metal cell (AMC) uses a nickel hydroxide cathode, a nickel-alloy anode, an alkaline electrolyte, and hermetically sealed hydrogen gas storage built from steel, nickel, fiberglass, resin, and water — no lithium, cobalt, or rare earths. EnerVenue is scaling manufacturing through a one-million-
  square-foot gigafactory in Shelby County, Kentucky (1 GWh phase one, scaling toward 20 GWh per year with ~$1B of follow-on investment) plus a high-volume line in Changzhou, China (250 MWh by Q3 2026, 1 GWh in 2027). Customer commitments exceed 7 GWh and include Pine Gate Renewables (2.4 GWh, multi-year), Green Energy Renewable Solutions (Nicon Industries), Sonnell Power Solutions, and VedantaESS. The company closed a $300M Series B in 2026 to fund the gigafactory build-out. EnerVenue sells hardware, EPC-integrated storage systems, and long-duration service warranties — it does not publish a developer API, SDK, public OpenAPI specification, or open-source repository.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enervenue.png
layout: provider
modified: '2026-05-24'
name: EnerVenue
nav: Providers
network: true
overview: 'EnerVenue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy Storage, Long Duration Energy Storage, Metal Hydrogen Battery, Nickel Hydrogen Battery, and Battery Energy Storage System.


  EnerVenue''s developer surface includes support, documentation, YouTube channel, and 12 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.38
  coverage:
    artifact_dirs: 3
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enervenue/enervenue-2026-06-20T180712.png
security:
- kind: domain-security
  name: EnerVenue Domain Security
  slug: enervenue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enervenue
tags:
- Energy Storage
- Long Duration Energy Storage
- Metal Hydrogen Battery
- Nickel Hydrogen Battery
- Battery Energy Storage System
- Energy Storage Vessel
- Grid Scale Storage
- Stationary Storage
- Renewable Energy
- Clean Energy
- Utility Scale
- Gigafactory
- Aqueous Metal Cell
- NASA Heritage
- Hardware
website: https://enervenue.com
---
