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
  href: https://artifacts.apis.io/smartsign/security/smartsign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartsign-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartsign.com
- group: company
  title: ''
  type: Blog
  url: https://www.smartsign.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartsign.com/terms
- group: commercial
  href: https://artifacts.apis.io/smartsign/terms/smartsign-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartsign-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartsign/eligibility/smartsign-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartsign-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smartsign/ai-preferences/smartsign-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smartsign-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smartsign/data-license/smartsign-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartsign-data-license.yml
created: '2026-07-17'
description: Smartsign (SmartSign) is a Brooklyn, New York-based e-commerce retailer of customizable signs, labels, and tags for regulatory, compliance, and safety applications, founded in 1999. It sells pre-designed and custom signage - safety, parking, traffic, property, and facility signs, plus banners and labels - online to businesses of all sizes, including a large share of the Fortune 1000 across education, healthcare, and industrial verticals. Norwest Venture Partners acquired the company in 2019 and Sentinel Capital Partners acquired it in September 2022. SmartSign operates as a business-to-business and business-to-consumer e-commerce storefront and does not publish a public developer API, developer portal, or OpenAPI surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartsign.png
layout: provider
modified: '2026-07-21'
name: Smartsign
nav: Providers
network: true
overview: 'Smartsign is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Signage, E-Commerce, Labels, and Safety.


  Smartsign''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smartsign/smartsign-2026-10-11T192835.png
security:
- kind: domain-security
  name: Smartsign Domain Security
  slug: smartsign-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smartsign
tags:
- Company
- Signage
- E-Commerce
- Labels
- Safety
- Compliance
- Retail
- Printing
website: https://www.smartsign.com
---
