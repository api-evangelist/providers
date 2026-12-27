---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/asap-work/security/asap-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asap-work-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asap.work/
- group: company
  title: ''
  type: Blog
  url: https://www.asap.work/ressources
- group: operate
  title: ''
  type: Support
  url: https://www.asap.work/contactez-nous
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asap.work/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asap.work/confidentialite
- group: other
  title: ''
  type: x-iOS-App
  url: https://apps.apple.com/fr/app/asap-work/id6476135409
- group: other
  title: ''
  type: x-Android-App
  url: https://play.google.com/store/apps/details?id=com.asapwork.asapapp&hl=fr
- group: company
  title: ''
  type: x-Careers
  url: https://asapwork.teamtailor.com/
- group: commercial
  href: https://artifacts.apis.io/asap-work/terms/asap-work-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asap-work-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asap-work/privacy/asap-work-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asap-work-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asap-work/eligibility/asap-work-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asap-work-eligibility.yml
created: '2026-07-17'
description: Asap.work is a next-generation temporary staffing, permanent placement, and freelance recruitment platform for the French construction and skilled-trades sector (BTP - Batiment et Travaux Publics). It connects tradespeople with short-term missions, permanent roles, and freelance projects through a mobile app and a network of consultants, and layers on worker benefits such as housing assistance, medical consultations, training via asap.academy, and wage advances. The company is backed by speedinvest and is expanding toward the United States. Asap.work publishes no public developer API, developer portal, or API documentation; this profile was added to the API Evangelist network as a portfolio-lead stub and, on enrichment, was confirmed to have no machine-readable API surface (searched 2026-07-18).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/asap-work.png
layout: provider
modified: '2026-07-18'
name: Asap Work
nav: Providers
network: true
overview: 'Asap Work is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Recruiting, Construction, and Temporary Work.


  Asap Work''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 18.8
      score: 11.9
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asap-work/asap-work-2026-07-25T201356.png
security:
- kind: domain-security
  name: Asap Work Domain Security
  slug: asap-work-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: asap-work
tags:
- Company
- Staffing
- Recruiting
- Construction
- Temporary Work
- Marketplace
- Human Resources
- France
website: https://www.asap.work/
---
