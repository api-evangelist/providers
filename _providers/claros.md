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
  href: https://artifacts.apis.io/claros/security/claros-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/claros-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/claros/llms/claros-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/claros-llms.txt
- group: company
  title: ''
  type: Website
  url: https://claros.tech
- group: company
  title: ''
  type: About
  url: https://claros.tech/about-us/
- group: company
  title: ''
  type: Blog
  url: https://claros.tech/the-conduit/
- group: company
  title: ''
  type: Careers
  url: https://claros.tech/careers/
- group: operate
  title: ''
  type: Support
  url: https://claros.tech/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://claros.tech/privacy/
- group: other
  href: https://artifacts.apis.io/claros/privacy/claros-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/claros-privacy-policy.yml
created: '2026-07-17'
description: 'Claros is a data center power delivery company reimagining how energy moves from chip to grid for AI and high-performance computing infrastructure. Based in Torrance, California with an office in McLean, Virginia, the company builds two hardware-and-software product lines: an Integrated Voltage Regulator (IVR) that targets the roughly 40 percent of chip power lost to heat at the point of delivery, and a Power Gateway that manages broader data center power distribution where 30 to 50 percent of power is lost to transmission, conversion, and cooling. Claros is an early-stage hardware company backed by General Catalyst and Red Cell Partners; its founding team collectively holds 286 patents and has brought more than 80 gigawatts of projects to market. As of 2026 it is pre-product (prototypes in development, engineering samples planned for 2026, low-volume production 2027, high-volume scale 2028) and publishes no developer API, SDK, or public documentation surface yet — this profile
  captures its public identity for the API Evangelist network.'
image: https://claros.tech/wp-content/uploads/2024/09/Claros-Wordmark-Mobile.png
layout: provider
modified: '2026-07-18'
name: Claros
nav: Providers
network: true
overview: 'Claros is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Power Management, Energy Efficiency, and AI Infrastructure.


  Claros'' developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.27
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.3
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
screenshot: https://apis.io/screenshots/claros/claros-2026-07-25T205512.png
security:
- kind: domain-security
  name: Claros Domain Security
  slug: claros-domain-security
  summary_line: TLSv1.3 · DMARC
slug: claros
tags:
- Company
- Data Center
- Power Management
- Energy Efficiency
- AI Infrastructure
- Hardware
- Semiconductors
- Sustainability
website: https://claros.tech
---
