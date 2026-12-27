---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Enterprise data API for uni-directional data transfer into Everlance: create and update user profiles, apply user attributes (team/department/division tags), assign team structure and roles, and manag'
  name: Everlance Business API
  slug: everlance-business-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/everlance/security/everlance-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/everlance-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.motus.com/
- group: company
  title: ''
  type: Website
  url: https://www.everlance.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.everlance.com/hc/en-us/sections/38201888806157-Everlance-Business-API
- group: docs
  title: ''
  type: Documentation
  url: https://help.everlance.com/hc/en-us/articles/45326074722203-Managing-Data-with-APIs
- group: operate
  title: ''
  type: Support
  url: https://help.everlance.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.everlance.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.everlance.com/start
- group: start
  title: ''
  type: Login
  url: https://dashboard.everlance.com/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.everlance.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.everlance.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.everlance.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Everlance
- group: auth
  href: https://artifacts.apis.io/everlance/authentication/everlance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everlance-authentication.yml
- group: design
  href: https://artifacts.apis.io/everlance/conventions/everlance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everlance-conventions.yml
- group: auth
  href: https://artifacts.apis.io/everlance/security/everlance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everlance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/everlance/llms/everlance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everlance-llms.txt
- group: commercial
  href: https://artifacts.apis.io/everlance/terms/everlance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everlance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everlance/privacy/everlance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everlance-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/everlance/data-license/everlance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everlance-data-license.yml
created: '2026-07-17'
description: Everlance is an automatic mileage and expense tracking platform for self-employed professionals, gig workers, contractors, and businesses, building an infrastructure platform for the self-employed. Its apps capture GPS-based mileage automatically, sync bank and credit-card transactions to categorize expenses, surface tax deductions, and generate IRS-compliant reports. For teams and enterprises, Everlance offers a Business API that enables uni-directional data transfer into the platform to keep user profiles, user attributes, team structure and roles, and favorite places up to date, plus an HR integration (powered by Merge) that syncs employee details from 100+ HRIS systems such as ADP, UKG, and Workday. The Business API authenticates with a Bearer access token provisioned by the Everlance team.
image: https://cdn.prod.website-files.com/666b5cd1a0162528c340e07a/68a8a15ad2c773c81f61b18e_Everlance%2C%20automatic%20mileage%20and%20expense%20tracking%20app.png
layout: provider
modified: '2026-07-19'
name: Everlance
nav: Providers
network: true
overview: 'Everlance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Mileage Tracking, Expense Management, and Reimbursement.


  Everlance''s developer surface includes documentation, support, pricing, signup flow, engineering blog, authentication, and 14 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 23.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 24.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/everlance/everlance-2026-07-25T213731.png
security:
- kind: authentication
  name: Everlance Authentication
  slug: everlance-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Everlance Domain Security
  slug: everlance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Everlance Trust Center
  slug: everlance-trust-center
  summary_line: SOC 2, GDPR
slug: everlance
tags:
- Company
- Consumer
- Mileage Tracking
- Expense Management
- Reimbursement
- Fleet Management
- Tax
- Gig Economy
- HR Integration
- Business-API
website: https://www.everlance.com/
---
