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
  href: https://artifacts.apis.io/helpergo/security/helpergo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helpergo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helpergo.co
- group: company
  title: ''
  type: Blog
  url: https://helpergo.co/blogs
- group: operate
  title: ''
  type: Support
  url: https://helpergo.co/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helpergo.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helpergo.co/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/helpergo/terms/helpergo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helpergo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helpergo/privacy/helpergo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helpergo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/helpergo/eligibility/helpergo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/helpergo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/helpergo/ai-preferences/helpergo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/helpergo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/helpergo/data-license/helpergo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/helpergo-data-license.yml
created: '2026-07-17'
description: HelperGo is a Hong Kong-based on-demand home services marketplace that connects households with more than 5,000 vetted local helpers for domestic cleaning, air-conditioning and window cleaning, cooking, childcare and babysitting, postnatal doula and confinement care, elderly and nursing care, and medical escort services. Customers book through the HelperGo iOS and Android apps or the website, with instant helper matching, ratings and reviews, and a satisfaction guarantee. HelperGo is a portfolio company of 500 Global and operates across Hong Kong and Singapore. The company is a consumer-facing service marketplace and publishes no public developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/helpergo.png
layout: provider
modified: '2026-07-19'
name: HelperGo
nav: Providers
network: true
overview: 'HelperGo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Marketplace, On-Demand, and Consumer.


  HelperGo''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/helpergo/helpergo-2026-07-25T220946.png
security:
- kind: domain-security
  name: HelperGo Domain Security
  slug: helpergo-domain-security
  summary_line: TLSv1.3
slug: helpergo
tags:
- Company
- Home Services
- Marketplace
- On-Demand
- Consumer
- Hong Kong
- Cleaning
- Childcare
website: https://helpergo.co
---
