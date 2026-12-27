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
  href: https://artifacts.apis.io/carbonrobotics/security/carbonrobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbonrobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carbonrobotics.com
- group: operate
  title: ''
  type: Support
  url: https://carbonrobotics.com/support
- group: company
  title: ''
  type: Blog
  url: https://carbonrobotics.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carbonrobotics.com/about/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carbonrobotics.com/about/terms
- group: start
  title: ''
  type: Login
  url: https://customer.cloud.carbonrobotics.com
- group: commercial
  href: https://artifacts.apis.io/carbonrobotics/terms/carbonrobotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carbonrobotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carbonrobotics/privacy/carbonrobotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carbonrobotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carbonrobotics/eligibility/carbonrobotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carbonrobotics-eligibility.yml
created: '2026-07-17'
description: Carbon Robotics is a Seattle-based physical-AI and agricultural robotics company building autonomous systems that help farmers cut costs and reduce chemical use. Its flagship LaserWeeder G2 uses computer vision and high-power lasers to eliminate weeds without herbicides, and its Carbon Autonomy product adds remote-supervised autonomy to compatible John Deere tractors. The underlying Carbon AI Large Plant Model is trained on 150 million labeled plants across 15 countries and 100+ crops. Carbon Robotics operates a customer grower cloud portal and Starlink-connected fleet control, but publishes no public developer API, OpenAPI, SDKs, or developer portal as of this profiling.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carbonrobotics.png
layout: provider
modified: '2026-07-18'
name: Carbon Robotics
nav: Providers
network: true
overview: 'Carbon Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Agriculture, AgTech, and Artificial Intelligence.


  Carbon Robotics'' developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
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
    regions:
    - north-america
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carbonrobotics/carbonrobotics-2026-07-25T204549.png
security:
- kind: domain-security
  name: Carbon Robotics Domain Security
  slug: carbonrobotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carbonrobotics
tags:
- Company
- Robotics
- Agriculture
- AgTech
- Artificial Intelligence
- Computer Vision
- Automation
- Autonomous Vehicles
website: https://carbonrobotics.com
---
