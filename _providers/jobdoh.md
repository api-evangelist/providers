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
  url: https://www.jobdoh.com
- group: company
  title: ''
  type: Blog
  url: https://www.jobdoh.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jobdoh.com/terms
- group: auth
  href: https://artifacts.apis.io/jobdoh/security/jobdoh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobdoh-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/jobdoh/terms/jobdoh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jobdoh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jobdoh/eligibility/jobdoh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jobdoh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jobdoh/ai-preferences/jobdoh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jobdoh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jobdoh/data-license/jobdoh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jobdoh-data-license.yml
created: '2026-07-17'
description: JOBDOH is a Hong Kong-based on-demand hiring and staffing platform that connects employers with temporary, part-time, and short-term workers, letting businesses staff up within 24 hours and job seekers find flexible work in one minute. The bilingual (English/Chinese) service spans market research, sales and promotion, exhibitions and events, hospitality, personal assistance, logistics, creative, and beauty roles. Hiring and job applications run through a mobile-app and web experience; there is no public API, developer portal, or SDK at this time. Surfaced as a portfolio company of Seedcamp and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jobdoh.png
layout: provider
modified: '2026-07-19'
name: JOBDOH
nav: Providers
network: true
overview: 'JOBDOH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, On-Demand Staffing, Recruiting, Hiring, and Temporary Work.


  JOBDOH''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.94
      facet: regulatory
      mean: 18.8
      score: 5.9
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.17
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobdoh/jobdoh-2026-07-25T223215.png
security:
- kind: domain-security
  name: JOBDOH Domain Security
  slug: jobdoh-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: jobdoh
tags:
- Company
- On-Demand Staffing
- Recruiting
- Hiring
- Temporary Work
- Human Resources
- Job
- Gig Economy
- Hong Kong
website: https://www.jobdoh.com
---
