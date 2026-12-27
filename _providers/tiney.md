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
  url: https://www.tiney.co/blog/
- group: company
  title: ''
  type: Website
  url: https://www.tiney.co
- group: company
  title: ''
  type: About
  url: https://www.tiney.co/about
- group: operate
  title: ''
  type: Support
  url: https://help.tiney.co
- group: start
  title: ''
  type: Login
  url: https://app.tiney.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiney.co/terms
- group: auth
  href: https://artifacts.apis.io/tiney/security/tiney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiney-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tiney/terms/tiney-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tiney-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tiney/eligibility/tiney-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tiney-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tiney/ai-preferences/tiney-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tiney-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tiney/data-license/tiney-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tiney-data-license.yml
created: '2026-07-17'
description: Tiney is the UK's fastest-growing Ofsted-approved childminder agency, connecting parents with quality-assured home childminders and supporting educators through training, registration, and ongoing quality assurance. Operating as a government-regulated Childminder Agency (CMA), tiney runs a consumer marketplace plus a mobile app for finding local childcare and managing payments, communication, and children's learning updates. Tiney publishes no public developer API; its backend at api.tiney.co powers the parent and childminder apps and is access-restricted (HTTP 403) and undocumented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tiney.png
layout: provider
modified: '2026-10-06'
name: Tiney
nav: Providers
network: true
overview: 'Tiney is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Future Of Work, Childcare, Early Years Education, and Childminder Agency.


  Tiney''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.4
      score: 7.0
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.47
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tiney/tiney-2026-09-02T163803.png
security:
- kind: domain-security
  name: Tiney Domain Security
  slug: tiney-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tiney
tags:
- Company
- Future Of Work
- Childcare
- Early Years Education
- Childminder Agency
- Marketplace
- United Kingdom
website: https://www.tiney.co
---
