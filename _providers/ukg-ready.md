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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: UKG Ready Agentic Access
  operation_count: 3
  slug: ukg-ready-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: RESTful API for UKG Ready providing programmatic access to employees, HR records, payroll, time and attendance, schedules, accruals, benefits, and workforce reporting. The base URL is per-tenant (http
  name: UKG Ready REST API
  slug: rest-api
- baseURL: https://{hostname}/api
  baseurl_source: declared
  description: Access token issuance
  name: UKG Ready Authentication API
  slug: ukg-ready-authentication-api
- baseURL: https://{hostname}/api
  baseurl_source: declared
  description: Tenant content and posts
  name: UKG Ready Content API
  slug: ukg-ready-content-api
- baseURL: https://{hostname}/api
  baseurl_source: declared
  description: Workgroup and organizational unit management
  name: UKG Ready Groups API
  slug: ukg-ready-groups-api
artifact_total: 12
collections:
- collection_type: open
  name: UKG Ready Authentication API
  slug: open-ukg-ready-authentication-api
- collection_type: open
  name: UKG Ready Authentication Content API
  slug: open-ukg-ready-content-api
- collection_type: open
  name: UKG Ready Authentication Groups API
  slug: open-ukg-ready-groups-api
- collection_type: open
  name: UKG Ready API
  slug: open-ukg-ready
common:
- group: agent
  href: https://artifacts.apis.io/ukg-ready/agentic-access/ukg-ready-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ukg-ready-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ukg-ready/security/ukg-ready-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ukg-ready-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ukg-ready/authentication/ukg-ready-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ukg-ready-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ultimatesoftware
- group: company
  title: ''
  type: Website
  url: https://www.ukg.com/solutions/ukg-ready
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ukg.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ukg.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ukg.com/solutions/ukg-ready/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.ukg.com/contact
- group: operate
  title: ''
  type: Community
  url: https://community.ukg.com
- group: operate
  title: ''
  type: Support
  url: https://www.ukg.com/support
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ukg
created: '2026-05-11'
description: UKG Ready (formerly Kronos Workforce Ready) is UKG's unified Human Capital Management (HCM) suite for small and midmarket organizations, combining HR, payroll, talent management, benefits administration, time and attendance, scheduling, and compliance into a single cloud platform. UKG Ready exposes REST and GraphQL APIs (per-tenant host of the form https://{hostname}/api/...) using OAuth 2.0 authorization code flow with bearer tokens for managing employees, schedules, timekeeping, payroll, benefits, and workforce data.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ukg-ready.png
layout: provider
modified: '2026-05-11'
name: UKG Ready
nav: Providers
network: true
overview: 'UKG Ready publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Content API, Groups API, and 1 more. Tagged areas include HCM, Payroll, Workforce Management, Time and Attendance, and Human Resources.


  The UKG Ready catalog on APIs.io includes 1 Spectral governance ruleset.


  UKG Ready''s developer surface includes authentication, documentation, pricing, signup flow, support, and 7 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: UKG Ready API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: ukg-ready-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ukg-ready/ukg-ready-2026-06-20T200009.png
security:
- kind: authentication
  name: UKG Ready Authentication
  slug: ukg-ready-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: UKG Ready Domain Security
  slug: ukg-ready-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ukg-ready
tags:
- HCM
- Payroll
- Workforce Management
- Time and Attendance
- Human Resources
- Benefits
- Employee Benefits
website: https://www.ukg.com/solutions/ukg-ready
---
