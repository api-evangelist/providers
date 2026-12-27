---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'NHANES summary estimates and footnotes published by NCHS as datasets on the CDC open data portal, each readable as JSON through the Socrata Open Data API at /resource/{dataset-id}.json. Examples: NHAN'
  name: NHANES Open Data (SODA)
  slug: nhanes-open-data
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/nhanes/changelog/nhanes-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nhanes-changelog.yml
- group: operate
  href: https://artifacts.apis.io/nhanes/rate-limits/nhanes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nhanes-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nhanes/conventions/nhanes-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nhanes-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nhanes/authentication/nhanes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nhanes-authentication.yml
- group: other
  href: https://artifacts.apis.io/nhanes/hosts/nhanes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nhanes-hosts.yml
- group: other
  href: https://artifacts.apis.io/nhanes/vendors/nhanes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nhanes-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nhanes/security/nhanes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nhanes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cdc.gov/nchs/nhanes/
- group: docs
  title: ''
  type: Documentation
  url: https://wwwn.cdc.gov/nchs/nhanes/default.aspx
- group: start
  title: ''
  type: GettingStarted
  url: https://wwwn.cdc.gov/nchs/nhanes/tutorials/default.aspx
- group: operate
  title: ''
  type: FAQ
  url: https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/faq.aspx
- group: operate
  title: ''
  type: ChangeLog
  url: https://wwwn.cdc.gov/nchs/nhanes/DataReleases/Latest.aspx
- group: operate
  title: ''
  type: Support
  url: https://www.cdc.gov/cdc-info/forms/contact-us.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cdc.gov/nchs/policy/data-user-agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cdc.gov/other/privacy.html
- group: commercial
  href: https://artifacts.apis.io/nhanes/terms/nhanes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nhanes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nhanes/eligibility/nhanes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nhanes-eligibility.yml
created: '2026-10-30'
description: The National Health and Nutrition Examination Survey (NHANES) is a program of the U.S. CDC National Center for Health Statistics that combines interviews, health exams and laboratory tests. Public-use microdata are released as SAS transport (.xpt) files on wwwn.cdc.gov, while summary prevalence and dietary estimates are published as Socrata datasets on data.cdc.gov, callable through the anonymous SODA REST interface.
layout: provider
modified: '2026-10-30'
name: NHANES (CDC)
nav: Providers
network: true
overview: 'NHANES (CDC) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public Health, Health Statistics, Nutrition, Open Data, and Survey Data.


  NHANES (CDC)''s developer surface includes changelog, authentication, documentation, getting-started guide, FAQ, support, and 11 more developer resources.'
plans:
- name: NHANES (CDC) Plans Pricing
  plan_count: 0
  slug: nhanes-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: NHANES (CDC) Rate Limits
  slug: nhanes-rate-limits
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 13.3
      score: 15.2
      weight: 0.15
    base: 24.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 62.5
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NHANES (CDC) Authentication
  slug: nhanes-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NHANES (CDC) Domain Security
  slug: nhanes-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nhanes
tags:
- Public Health
- Health Statistics
- Nutrition
- Open Data
- Survey Data
- Government
- CDC
website: https://www.cdc.gov/nchs/nhanes/
---
