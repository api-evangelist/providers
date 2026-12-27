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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: UKG Pro Agentic Access
  operation_count: 6
  slug: ukg-pro-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: REST API for the UKG Pro HCM suite covering people, benefits, payroll, talent, recruiting, onboarding, and HR data. Hosted on tenant-specific hostnames with OAuth 2.0 Bearer token authentication obtai
  name: UKG Pro HCM API
  slug: hcm-api
- description: REST API for the UKG Pro Workforce Management product (Dimensions), covering punches, shifts, scheduling, accruals, timekeeping, attendance, and labor data.
  name: UKG Pro WFM API
  slug: wfm-api
- description: Unified data fabric API that exposes consolidated person, employment, and workforce data across UKG Pro and connected systems for analytics and integration use cases.
  name: UKG People Fabric API
  slug: people-fabric-api
- baseURL: https://<<tenantHostName>>/api
  baseurl_source: declared
  description: Benefits enrollment and election data
  name: UKG Pro Benefits API
  slug: ukg-pro-benefits-api
- baseURL: https://<<tenantHostName>>/api
  baseurl_source: declared
  description: Employment history and changes
  name: UKG Pro Employment API
  slug: ukg-pro-employment-api
- baseURL: https://<<tenantHostName>>/api
  baseurl_source: declared
  description: Pay statements, earnings, and payroll data
  name: UKG Pro Pay API
  slug: ukg-pro-pay-api
- baseURL: https://<<tenantHostName>>/api
  baseurl_source: declared
  description: Personnel and employee records
  name: UKG Pro People API
  slug: ukg-pro-people-api
- baseURL: https://<<tenantHostName>>/api
  baseurl_source: declared
  description: Recruiting and applicant tracking
  name: UKG Pro Recruiting API
  slug: ukg-pro-recruiting-api
artifact_total: 18
collections:
- collection_type: open
  name: UKG Pro HCM Benefits API
  slug: open-ukg-pro-benefits-api
- collection_type: open
  name: UKG Pro HCM Benefits Employment API
  slug: open-ukg-pro-employment-api
- collection_type: open
  name: UKG Pro HCM Benefits Pay API
  slug: open-ukg-pro-pay-api
- collection_type: open
  name: UKG Pro HCM Benefits People API
  slug: open-ukg-pro-people-api
- collection_type: open
  name: UKG Pro HCM Benefits Recruiting API
  slug: open-ukg-pro-recruiting-api
- collection_type: open
  name: UKG Pro HCM API
  slug: open-ukg-pro
common:
- group: other
  href: https://artifacts.apis.io/ukg-pro/capabilities/ukg-pro-capability-edges.yml
  title: UKG Pro Business Capability Map
  type: CapabilityMap
  url: capabilities/ukg-pro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ukg-pro/agentic-access/ukg-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ukg-pro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ukg-pro/security/ukg-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ukg-pro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ukg-pro/authentication/ukg-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ukg-pro-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ultimatesoftware
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ukg
- group: company
  title: ''
  type: Website
  url: https://www.ukg.com/solutions/ukg-pro
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ukg.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ukg.com
- group: auth
  title: ''
  type: Authentication
  url: https://developer.ukg.com/general/docs/authentication-and-authorization
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ukg.com/solutions/ukg-pro
- group: operate
  title: ''
  type: Support
  url: https://www.ukg.com/support
- group: operate
  title: ''
  type: Community
  url: https://community.ukg.com/
- group: other
  title: ''
  type: Parent Company
  url: https://www.ukg.com/
created: '2026-05-11'
description: UKG Pro (formerly UltiPro) is an enterprise human capital management (HCM) suite from UKG that delivers payroll, core HR, benefits administration, talent management, recruiting, onboarding, performance, learning, and people analytics for mid-to-large organizations. The platform combines the legacy UltiPro HR/payroll product with UKG's workforce management capabilities and is positioned for HR teams that need a unified system of record. The UKG Pro REST API exposes HCM resources (people, benefits, payroll, talent) via tenant-specific endpoints authenticated with OAuth 2.0 Bearer tokens.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ukg-pro.png
layout: provider
modified: '2026-05-11'
name: UKG Pro
nav: Providers
network: true
overview: 'UKG Pro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Benefits API, Employment API, Pay API, and 5 more. Tagged areas include HCM, Human Resources, Payroll, Benefits Administration, and Talent Management.


  The UKG Pro catalog on APIs.io includes 1 Spectral governance ruleset.


  UKG Pro''s developer surface includes authentication, documentation, pricing, support, and 10 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: UKG Pro API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: ukg-pro-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    base: 29.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 55.6
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ukg-pro/ukg-pro-2026-06-20T200008.png
security:
- kind: authentication
  name: UKG Pro Authentication
  slug: ukg-pro-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: UKG Pro Domain Security
  slug: ukg-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ukg-pro
tags:
- HCM
- Human Resources
- Payroll
- Benefits Administration
- Talent Management
- Workforce Management
- HRIS
website: https://www.ukg.com/solutions/ukg-pro
---
