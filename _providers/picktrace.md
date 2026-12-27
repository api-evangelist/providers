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
api_count: 1
apis:
- description: RESTful API for integrating labor and workforce-management data into and out of the PickTrace platform. Customers and third-party developers use it to create, update, and extract objects from all Pick
  name: PickTrace API
  slug: picktrace-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/picktrace/security/picktrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picktrace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://picktrace.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://picktrace.com/api/
- group: operate
  title: ''
  type: Support
  url: https://picktraceinc.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://picktrace.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picktrace.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://picktrace.com/terms/
- group: start
  title: ''
  type: Login
  url: https://app.picktrace.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/picktrace
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/picktrace
- group: commercial
  href: https://artifacts.apis.io/picktrace/terms/picktrace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/picktrace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/picktrace/privacy/picktrace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/picktrace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/picktrace/eligibility/picktrace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/picktrace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/picktrace/ai-preferences/picktrace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/picktrace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/picktrace/data-license/picktrace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/picktrace-data-license.yml
created: '2026-07-17'
description: PickTrace is an agricultural workforce and harvest management SaaS platform for large-scale farms, founded by brothers Austin and Harrison Steed and a Y Combinator (Summer 2015) alumnus headquartered in Glendale, California. The platform captures time-and-attendance, piecework, productivity, onboarding, payroll, and receiving data in the field, office, and packinghouse, giving growers real-time visibility across their entire workforce year-round. It is used daily by tens of thousands of farm workers at some of the largest berry, citrus, and apple growers in the United States, Mexico, Peru, Chile, and Australia. PickTrace exposes a RESTful API that lets customers and third-party developers create, update, and extract objects from all PickTrace tools and bi-directionally sync labor data into and out of the platform for automation, payroll efficiency, and audit-ready compliance.
image: https://picktrace.com/wp-content/uploads/2019/03/cropped-agriberries_postArtboard-15favicon3-270x270.png
layout: provider
modified: '2026-07-20'
name: PickTrace
nav: Providers
network: true
overview: 'PickTrace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Workforce Management, and Labor Tracking.


  PickTrace''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 18.8
      score: 8.5
      weight: 0.15
    base: 18.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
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
screenshot: https://apis.io/screenshots/picktrace/picktrace-2026-09-02T151240.png
security:
- kind: domain-security
  name: PickTrace Domain Security
  slug: picktrace-domain-security
  summary_line: TLSv1.3 · DMARC
slug: picktrace
tags:
- Company
- Agriculture
- AgTech
- Workforce Management
- Labor Tracking
- Farm Management
- Harvest Management
- Time Tracking
- Payroll
- Piecework
website: https://picktrace.com/
---
