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
  href: https://artifacts.apis.io/snowman/security/snowman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snowman-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snowman.in
- group: operate
  title: ''
  type: Support
  url: https://snowman.in/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snowman.in/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snowman.in/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/snowman/terms/snowman-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snowman-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snowman/privacy/snowman-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snowman-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snowman/eligibility/snowman-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snowman-eligibility.yml
created: '2026-07-17'
description: Snowman Logistics is an Indian integrated cold-chain and temperature-controlled logistics company headquartered in Bengaluru, providing refrigerated (frozen and chilled) warehousing, cold storage, and distribution services across India. It serves frozen and chilled foods, dairy, seafood, quick-service restaurants, pharmaceuticals, and other perishables through a national network of temperature-controlled warehouses and a refrigerated transportation fleet. The company is publicly listed on Indian exchanges and was surfaced as a portfolio company of Norwest Venture Partners. This profile was enriched by the API Evangelist pipeline; the enrichment pass confirmed the company publishes a marketing/corporate website (snowman.in) but exposes no public developer, API, or well-known discovery surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/snowman.png
layout: provider
modified: '2026-07-21'
name: Snowman
nav: Providers
network: true
overview: 'Snowman is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Cold Chain, Cold Storage, and Warehousing.


  Snowman''s developer surface includes support and 7 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/snowman/snowman-2026-09-02T160025.png
security:
- kind: domain-security
  name: Snowman Domain Security
  slug: snowman-domain-security
  summary_line: TLSv1.3 · DMARC
slug: snowman
tags:
- Company
- Logistics
- Cold Chain
- Cold Storage
- Warehousing
- Transportation
- Supply Chain
- Temperature Controlled
- India
website: https://snowman.in
---
