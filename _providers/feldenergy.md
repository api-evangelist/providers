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
  href: https://artifacts.apis.io/feldenergy/security/feldenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feldenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.feld.energy/
- group: company
  title: ''
  type: Blog
  url: https://www.feld.energy/blog-and-events
- group: operate
  title: ''
  type: Support
  url: https://www.feld.energy/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.feld.energy/data-privacy
- group: other
  title: ''
  type: Imprint
  url: https://www.feld.energy/imprint
- group: company
  title: ''
  type: Careers
  url: https://www.feld.energy/careers
- group: company
  title: ''
  type: Press
  url: https://www.feld.energy/press
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/feld-energy-gmbh/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@feld.energy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/feld.energy/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/profile.php?id=61562037239056
- group: other
  href: https://artifacts.apis.io/feldenergy/privacy/feldenergy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/feldenergy-privacy-policy.yml
created: '2026-07-17'
description: feld.energy (Feld.Energy GmbH) is a Freising, Germany based Agri-PV (agrivoltaics) project developer and investment company that helps farmers and landowners install turnkey agricultural photovoltaic systems on their fields. It combines expertise from agriculture, energy, and project development to co-locate crop or livestock production with solar generation, offering landowners lease income, revenue sharing, or full-ownership models with state-secured grid feed-in over roughly 20 years. The company handles every step from land assessment and permitting through construction and operation. It reports 800+ partner farmers, 900+ hectares of projects, and 320+ MW of secured grid capacity. It is a portfolio company of HV Capital and is in the API Evangelist network as a climate-energy company profile; it publishes no public developer API, portal, SDK, or machine-readable interface.
image: https://a.storyblok.com/f/292324/331x43/31f45480a2/logo.png
layout: provider
modified: '2026-07-19'
name: feld.energy
nav: Providers
network: true
overview: 'feld.energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Energy, Agri-PV, Agrivoltaics, and Solar Energy.


  feld.energy''s developer surface includes engineering blog, support, YouTube channel, and 10 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 8.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.73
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 7.7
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
screenshot: https://apis.io/screenshots/feldenergy/feldenergy-2026-07-25T214328.png
security:
- kind: domain-security
  name: feld.energy Domain Security
  slug: feldenergy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: feldenergy
tags:
- Company
- Climate Energy
- Agri-PV
- Agrivoltaics
- Solar Energy
- Renewable Energy
- Agriculture
- Photovoltaics
- Germany
website: https://www.feld.energy/
---
