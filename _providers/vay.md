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
  type: BlogRSS
  url: https://vay.io/feed/
- group: auth
  href: https://artifacts.apis.io/vay/security/vay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vay.io/
- group: agent
  href: https://artifacts.apis.io/vay/llms/vay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vay-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://vay.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://vay.io/our-service/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vay.io/legal/terms-and-conditions-for-customers-web/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vay.io/legal/privacy-policy-website/
- group: commercial
  href: https://artifacts.apis.io/vay/terms/vay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vay/privacy/vay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vay/eligibility/vay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vay/ai-preferences/vay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vay-ai-preferences.yml
created: '2026-07-17'
description: Vay is a Berlin-headquartered teledriving (remote driving) mobility company, founded in 2018 by Thomas von der Ohe, Fabrizio Scelsi, and Bogdan Djukic, that operates the first commercial remotely driven car service. Customers in Las Vegas rent cars by the minute that are delivered and parked driverless by professional remote drivers from a Remote Driving Center; the company runs a 175-vehicle fleet, has served 50,000+ trips, and raised a Series C from Grab in December 2025. Vay is a consumer mobility service and does not publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vay.png
layout: provider
modified: '2026-10-06'
name: Vay
nav: Providers
network: true
overview: 'Vay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Teledriving, Remote Driving, and Car Rental.


  Vay''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.08
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.1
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
screenshot: https://apis.io/screenshots/vay/vay-2026-09-02T165513.png
security:
- kind: domain-security
  name: Vay Domain Security
  slug: vay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vay
tags:
- Company
- Mobility
- Teledriving
- Remote Driving
- Car Rental
- Automotive
- Transportation
website: https://vay.io/
---
