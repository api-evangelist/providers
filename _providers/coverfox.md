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
  url: https://www.coverfox.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coverfox.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coverfox.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.coverfox.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.coverfox.com/articles/
- group: auth
  href: https://artifacts.apis.io/coverfox/security/coverfox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coverfox-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/coverfox/terms/coverfox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coverfox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coverfox/privacy/coverfox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coverfox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coverfox/eligibility/coverfox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coverfox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coverfox/ai-preferences/coverfox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coverfox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coverfox/data-license/coverfox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coverfox-data-license.yml
created: '2026-07-17'
description: Coverfox is one of India's largest online insurance distribution platforms, offering retail insurance products including car, bike, health, and life insurance alongside embedded insurance solutions for lenders, NBFCs, and fintechs. The company partners with 37+ IRDAI-approved insurers to compare, purchase, and manage policies online, and has reached roughly 10 million households across India. Coverfox was backed by Accel and added to the API Evangelist network as a company profile; it publishes no public developer program or API at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coverfox.png
layout: provider
modified: '2026-07-18'
name: Coverfox
nav: Providers
network: true
overview: 'Coverfox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Insurance, Insurtech, and India.


  Coverfox''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coverfox/coverfox-2026-10-11T184345.png
security:
- kind: domain-security
  name: Coverfox Domain Security
  slug: coverfox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coverfox
tags:
- Company
- Consumer
- Insurance
- Insurtech
- India
- Insurance Aggregator
- Embedded Insurance
- Financial Services
website: https://www.coverfox.com
---
