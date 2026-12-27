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
  href: https://artifacts.apis.io/careguide/security/careguide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careguide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://careguide.com
- group: company
  title: ''
  type: Blog
  url: https://www.careguide.com/news-ideas
- group: operate
  title: ''
  type: Support
  url: https://help.careguide.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.careguide.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.careguide.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/careguide/terms/careguide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/careguide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/careguide/privacy/careguide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/careguide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/careguide/eligibility/careguide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/careguide-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/careguide/data-license/careguide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/careguide-data-license.yml
created: '2026-07-17'
description: CareGuide is a Canadian company operating a network of online marketplaces that connect families with caregivers across child care, home care, pet care, and elder care, alongside HeartPayroll household payroll services. Its consumer brands include CanadianNanny.ca, Sitter.com, PetSitter.com, ElderCare.com, HouseKeeper.com and a family of "Meet A" professional directories. Backed by 500 Global, CareGuide is added to the API Evangelist network as a company profile. The company does not publish a public developer portal, API documentation, SDKs, or machine-readable API specifications; this profile captures its public web identity and domain-security posture.
image: https://images.squarespace-cdn.com/content/v1/6187ec6bb34eac3390e05304/a7249488-a49e-4e90-ad89-145de6cd7c3a/grey+logo.png?format=1500w
layout: provider
modified: '2026-07-18'
name: CareGuide
nav: Providers
network: true
overview: 'CareGuide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Care, Marketplace, Caregiving, and Childcare.


  CareGuide''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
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
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/careguide/careguide-2026-07-25T204543.png
security:
- kind: domain-security
  name: CareGuide Domain Security
  slug: careguide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: careguide
tags:
- Company
- Care
- Marketplace
- Caregiving
- Childcare
- Elder Care
- Pet Care
- Payroll
- Consumer
website: https://careguide.com
---
