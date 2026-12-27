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
  href: https://artifacts.apis.io/joblocal/security/joblocal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joblocal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joblocal.de
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joblocal.de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joblocal.de/datenschutzerklaerung
- group: operate
  title: ''
  type: Support
  url: https://www.joblocal.de/kontakt
- group: commercial
  href: https://artifacts.apis.io/joblocal/terms/joblocal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/joblocal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/joblocal/privacy/joblocal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joblocal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/joblocal/eligibility/joblocal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/joblocal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/joblocal/ai-preferences/joblocal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/joblocal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/joblocal/data-license/joblocal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/joblocal-data-license.yml
created: '2026-07-17'
description: Joblocal GmbH is a Munich-based German recruiting technology company and a part of the Funke Mediengruppe. With more than fifteen years of experience it operates a network of 41 regional job portals across Germany and, together with the Funke network, runs data-driven, hyper-regional recruiting campaigns tailored to position, location and budget for over 1,000 client companies. Its "Talent.KI" product applies artificial intelligence to candidate sourcing and regional labor-market analysis, surfacing employers where job seekers actually search. Joblocal was surfaced as a portfolio company of Speedinvest and added to the API Evangelist network. It publishes no public developer portal, API, or machine-readable API artifacts at this time.
image: https://www.joblocal.de/icon.png
layout: provider
modified: '2026-07-19'
name: Joblocal
nav: Providers
network: true
overview: 'Joblocal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Job, HR Technology, and Job Portal.


  Joblocal''s developer surface includes support and 9 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.8
      score: 10.0
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joblocal/joblocal-2026-07-25T223219.png
security:
- kind: domain-security
  name: Joblocal Domain Security
  slug: joblocal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joblocal
tags:
- Company
- Recruiting
- Job
- HR Technology
- Job Portal
- Talent Acquisition
- Artificial Intelligence
- Labor Market
- Employment
- Germany
website: https://www.joblocal.de
---
