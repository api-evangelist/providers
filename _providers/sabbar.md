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
  href: https://artifacts.apis.io/sabbar/security/sabbar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sabbar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sabbar.com
- group: company
  title: ''
  type: Blog
  url: https://sabbar.com/ar/blog
- group: company
  title: ''
  type: About
  url: https://sabbar.com/ar/about
- group: operate
  title: ''
  type: Support
  url: https://sabbar.com/ar/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sabbar.com/ar/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sabbar.com/ar/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://sabbar.com/ar/employers
- group: commercial
  href: https://artifacts.apis.io/sabbar/terms/sabbar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sabbar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sabbar/privacy/sabbar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sabbar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sabbar/eligibility/sabbar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sabbar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sabbar/ai-preferences/sabbar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sabbar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sabbar/data-license/sabbar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sabbar-data-license.yml
created: '2026-07-17'
description: Sabbar is a leading local employment and recruitment platform in Saudi Arabia that connects job seekers with employers across many sectors. Job seekers search listings, build a free CV, and apply to roles, while employers use subscription-based recruitment packages and candidate matching. The platform reports more than 12,000 companies and over 1 million Saudi and non-Saudi job seekers, with iOS and Android mobile apps. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. No public developer API surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sabbar.png
layout: provider
modified: '2026-07-21'
name: Sabbar
nav: Providers
network: true
overview: 'Sabbar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employment, Recruiting, Job, and Hiring.


  Sabbar''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 18.8
      score: 8.5
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sabbar/sabbar-2026-09-02T154233.png
security:
- kind: domain-security
  name: Sabbar Domain Security
  slug: sabbar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sabbar
tags:
- Company
- Employment
- Recruiting
- Job
- Hiring
- Human Resources
- Saudi Arabia
- Marketplace
website: https://sabbar.com
---
