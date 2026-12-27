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
  href: https://artifacts.apis.io/tailorbird/security/tailorbird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tailorbird-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tailorbird.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tailorbird.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://go.tailorbird.com/learn-more
- group: start
  title: ''
  type: Login
  url: https://app.tailorbird.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tailorbird.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tailorbird.com/terms-conditions
- group: docs
  title: ''
  type: Documentation
  url: https://www.tailorbird.com/about-us
- group: commercial
  href: https://artifacts.apis.io/tailorbird/terms/tailorbird-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tailorbird-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tailorbird/privacy/tailorbird-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tailorbird-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tailorbird/eligibility/tailorbird-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tailorbird-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tailorbird/ai-preferences/tailorbird-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tailorbird-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tailorbird/data-license/tailorbird-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tailorbird-data-license.yml
created: '2026-07-17'
description: Tailorbird is a CapEx orchestration platform for the multifamily real estate industry, replacing spreadsheet-based capital planning with AI-generated property intelligence. The platform produces unit-level as-builts, takeoffs, and interior models, runs renovation ROI and five-year capital plans, and tracks spend and budget variance in real time across apartment portfolios. Tailorbird ingests PCAs and property documents, integrates with major property-management ERPs including Yardi, RealPage, Entrata, and MRI via custom APIs and ELTs, and maintains SOC 2 Type II compliance. Founded in 2020 and based in Princeton, New Jersey, it serves 28 of the NMHC Top 50 operators and manages more than $2B in annual CapEx across over one million mapped units. It is a Bloomberg Beta portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tailorbird.png
layout: provider
modified: '2026-07-21'
name: Tailorbird
nav: Providers
network: true
overview: 'Tailorbird is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Multifamily, and Construction.


  Tailorbird''s developer surface includes engineering blog, signup flow, documentation, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.9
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
screenshot: https://apis.io/screenshots/tailorbird/tailorbird-2026-09-02T162501.png
security:
- kind: domain-security
  name: Tailorbird Domain Security
  slug: tailorbird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tailorbird
tags:
- Company
- Real Estate
- PropTech
- Multifamily
- Construction
- Property Management
- Cap EX
- Renovation
- Asset Management
- Artificial Intelligence
- Property Data
website: https://www.tailorbird.com/
---
