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
  type: BlogRSS
  url: https://blog.clockster.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.clockster.com
- group: start
  title: ''
  type: Login
  url: https://app.clockster.com
- group: start
  title: ''
  type: SignUp
  url: https://app.clockster.com/registration
- group: operate
  title: ''
  type: Support
  url: https://www.clockster.com/faq/category/for-administrators
- group: company
  title: ''
  type: Blog
  url: https://www.clockster.com/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.clockster.com/terms-and-conditions?locale=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.clockster.com/privacy?locale=en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/11690684/
- group: auth
  href: https://artifacts.apis.io/clockster/security/clockster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clockster-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clockster/llms/clockster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clockster-llms.txt
- group: commercial
  href: https://artifacts.apis.io/clockster/terms/clockster-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clockster-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clockster/privacy/clockster-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clockster-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clockster/eligibility/clockster-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clockster-eligibility.yml
created: '2026-07-17'
description: Clockster is a frontline staff-management super-app for food & beverage and retail businesses, consolidating attendance and time tracking, shift scheduling, automated payroll, earned wage access, business communication, tasks and checklists into a single mobile-first platform. Founded in 2018 and headquartered in Singapore with offices across Kazakhstan and Indonesia, Clockster serves more than 1,300 SMEs across Central and Southeast Asia — including brands such as KFC, Hardee's and Costa Coffee — and is backed by 500 Global, I2BF Global Ventures and Quest Ventures. It is delivered as iOS, Android and Huawei mobile apps plus a web console and currently exposes no public developer API surface.
image: https://www.clockster.com/clockster-en.png
layout: provider
modified: '2026-10-06'
name: Clockster
nav: Providers
network: true
overview: 'Clockster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Workforce Management, Time Tracking, and Attendance.


  Clockster''s developer surface includes signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 18.8
      score: 5.6
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clockster/clockster-2026-07-25T205643.png
security:
- kind: domain-security
  name: Clockster Domain Security
  slug: clockster-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clockster
tags:
- Company
- Human Resources
- Workforce Management
- Time Tracking
- Attendance
- Payroll
- Scheduling
- Staff Management
- Retail
- Food and Beverage
- Software-as-a-Service
website: https://www.clockster.com
---
