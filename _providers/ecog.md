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
- group: company
  title: ''
  type: Blog
  url: https://ecog.io/resources/news
- group: company
  title: ''
  type: BlogRSS
  url: https://ecog.io/resources/news/rss.xml
- group: auth
  href: https://artifacts.apis.io/ecog/security/ecog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecog.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ecog.io/for-developers
- group: company
  title: ''
  type: Blog
  url: https://ecog.io/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://ecog.io/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecog.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/18142674/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ecog_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCQ2I_hWVAZJcXFn553VMc1A
- group: other
  href: https://artifacts.apis.io/ecog/privacy/ecog-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecog-privacy-policy.yml
created: '2026-07-17'
description: EcoG is a Munich-based technology company that builds the software and hardware platform powering electric-vehicle DC fast chargers. Its EcoG OS operating system, Universal Core platform, and controllers let charger manufacturers, charge point operators (CPOs), and EV businesses design, launch, and scale DC charging solutions with reduced complexity, claiming more than 15% market share in Europe with operations across India and North America. For developers, EcoG OS exposes an on-device programmatic surface (an OpenAPI-based application interface, a local web interface, and the LifeC remote management tool) so smart value-added charging applications can be built and run at the device level. This profile was surfaced as a Techstars portfolio company and enriched from EcoG's public website; it publishes no public REST API developer portal or specification.
image: https://ecog.io/hubfs/Feature_Main.png
layout: provider
modified: '2026-10-06'
name: EcoG
nav: Providers
network: true
overview: 'EcoG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Electric Vehicles, Charging Infrastructure, and Energy.


  EcoG''s developer surface includes engineering blog, support, YouTube channel, and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.41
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.4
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
screenshot: https://apis.io/screenshots/ecog/ecog-2026-07-25T212800.png
security:
- kind: domain-security
  name: EcoG Domain Security
  slug: ecog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ecog
tags:
- Company
- EV Charging
- Electric Vehicles
- Charging Infrastructure
- Energy
- IoT
- Embedded Systems
- Mobility
website: https://ecog.io/
---
