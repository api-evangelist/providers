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
- group: operate
  title: ''
  type: FAQ
  url: https://reachpower.com/faq/
- group: auth
  href: https://artifacts.apis.io/reach/security/reach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reachpower.com
- group: operate
  title: ''
  type: Support
  url: https://reachpower.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://reachpower.com/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reachpower.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reachpower.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/reach/terms/reach-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reach-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reach/privacy/reach-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reach-privacy-policy.yml
created: '2026-07-17'
description: Reach Power (Reach Labs) is a Y Combinator-backed (S2015) wireless power company building long-range wireless energy distribution networks, aiming to "do for power what Wi-Fi did for data." Its patented, AI-driven power-beaming systems use adaptive metamaterial antennas to steer electromagnetic waves and deliver electricity through the air to multiple devices simultaneously, scaling from microwatts to kilowatts across both mobile and stationary transmitters. Reach serves defense and intelligence, manufacturing and logistics, and public safety markets, powering autonomous vehicles, industrial robotics, sensors, and drones. Partners and customers include the U.S. Department of Defense, NASA, DARPA, the U.S. Army and Air Force, Aisin/Toyota, and Panasonic. The company is headquartered in San Francisco. As of this profile, Reach publishes no public developer API, SDK, or developer portal; this is a hardware and energy-infrastructure company rather than an API platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reach.png
layout: provider
modified: '2026-07-20'
name: Reach
nav: Providers
network: true
overview: 'Reach is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wireless Power, Energy, Hardware, and Defense.


  Reach''s developer surface includes FAQ, support, engineering blog, and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reach/reach-2026-09-02T152940.png
security:
- kind: domain-security
  name: Reach Domain Security
  slug: reach-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: reach
tags:
- Company
- Wireless Power
- Energy
- Hardware
- Defense
- Robotics
- Climate
- IoT
website: https://reachpower.com
---
