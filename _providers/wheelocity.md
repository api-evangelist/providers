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
  type: Website
  url: https://www.wheelocity.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wheelocity.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wheelocity.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/wheelocity/security/wheelocity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wheelocity-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wheelocity/terms/wheelocity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wheelocity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wheelocity/privacy/wheelocity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wheelocity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wheelocity/eligibility/wheelocity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wheelocity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wheelocity/ai-preferences/wheelocity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wheelocity-ai-preferences.yml
created: '2026-07-17'
description: Wheelocity (Wheelocity Fresh Private Limited) is a Bangalore, India based logistics and supply-chain company building daily fresh-produce and grocery delivery networks for underserved rural markets across India, which it frames as "the access rails for Bharat commerce." Its phygital (online plus offline) model combines location intelligence, IoT hardware, cold-chain and predictive demand forecasting with an electric-vehicle first-mile and last-mile fleet and a consumer app branded WoW. The company reports serving more than one million households, running over 100,000 km of EV movement daily and avoiding tens of thousands of kilograms of produce waste each day. Wheelocity is a venture-backed operating company (Lightspeed Venture Partners portfolio) and, as of this profile, publishes no public developer portal, API documentation, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wheelocity.png
layout: provider
modified: '2026-07-21'
name: Wheelocity
nav: Providers
network: true
overview: Wheelocity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Supply Chain, Agriculture, and Grocery Delivery.
random_paper: 5
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wheelocity/wheelocity-2026-09-02T170654.png
security:
- kind: domain-security
  name: Wheelocity Domain Security
  slug: wheelocity-domain-security
  summary_line: TLSv1.3
slug: wheelocity
tags:
- Company
- Logistics
- Supply Chain
- Agriculture
- Grocery Delivery
- Rural Commerce
- Cold Chain
- Electric Vehicles
- India
website: https://www.wheelocity.com/
---
