---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Zoho People Agentic Access
  operation_count: 20
  slug: zoho-people-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://people.zoho.com/people/api
  baseurl_source: declared
  description: Attendance entries, check-in / check-out, regularization.
  name: Zoho People Attendance API
  slug: zoho-people-attendance-api
- baseURL: https://people.zoho.com/people/api
  baseurl_source: declared
  description: Workflow and automation triggers.
  name: Zoho People Automation API
  slug: zoho-people-automation-api
- baseURL: https://people.zoho.com/people/api
  baseurl_source: declared
  description: Dashboard data reads for analytics widgets.
  name: Zoho People Dashboard API
  slug: zoho-people-dashboard-api
- baseURL: https://people.zoho.com/people/api
  baseurl_source: declared
  description: Employee record CRUD across the People HRIS.
  name: Zoho People Employee API
  slug: zoho-people-employee-api
- baseURL: https://people.zoho.com/people/api
  baseurl_source: declared
  description: Custom and standard form record operations.
  name: Zoho People Forms API
  slug: zoho-people-forms-api
- baseURL: https://people.zoho.com/people/api
  baseurl_source: declared
  description: Leave types, balances, and request lifecycle.
  name: Zoho People Leave API
  slug: zoho-people-leave-api
- baseURL: https://people.zoho.com/people/api
  baseurl_source: declared
  description: Projects, jobs, and timesheet entries.
  name: Zoho People Time Tracker API
  slug: zoho-people-time-tracker-api
artifact_total: 37
collections:
- collection_type: open
  name: Zoho People REST Attendance API
  slug: open-zoho-people-attendance-api
- collection_type: open
  name: Zoho People REST Attendance Automation API
  slug: open-zoho-people-automation-api
- collection_type: open
  name: Zoho People REST Attendance Dashboard API
  slug: open-zoho-people-dashboard-api
- collection_type: open
  name: Zoho People REST Attendance Employee API
  slug: open-zoho-people-employee-api
- collection_type: open
  name: Zoho People REST Attendance Forms API
  slug: open-zoho-people-forms-api
- collection_type: open
  name: Zoho People REST Attendance Leave API
  slug: open-zoho-people-leave-api
- collection_type: open
  name: Zoho People REST Attendance Time Tracker API
  slug: open-zoho-people-time-tracker-api
- collection_type: open
  name: Zoho People REST API
  slug: open-zoho-people
common:
- group: design
  href: https://artifacts.apis.io/zoho-people/conventions/zoho-people-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-people-conventions.yml
- group: design
  href: https://artifacts.apis.io/zoho-people/rules/zoho-people-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-people-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-people/rules/zoho-people-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-people-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-people/json-ld/zoho-people-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-people-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-people/vocabulary/zoho-people-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-people-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zoho-people/data-model/zoho-people-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-people-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: design
  href: https://artifacts.apis.io/zoho-people/lifecycle/zoho-people-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-people-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoho-people/errors/zoho-people-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-people-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zoho-people/conformance/zoho-people-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-people-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-people/llms/zoho-people-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-people-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho-people/well-known/zoho-people-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-people-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-people/well-known/zoho-people-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-people-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-people/hosts/zoho-people-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-people-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-people/integrations/zoho-people-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-people-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-people/vendors/zoho-people-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-people-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zoho.com/people/onboarding-software.html?src=people-header
- group: commercial
  href: https://artifacts.apis.io/zoho-people/plans/zoho-people-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-people-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-people/rate-limits/zoho-people-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-people-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-people/finops/zoho-people-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-people-finops.yml
- group: other
  href: https://artifacts.apis.io/zoho-people/capabilities/zoho-people-capability-edges.yml
  title: Zoho People Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-people-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zoho-people/agentic-access/zoho-people-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-people-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zoho-people/security/zoho-people-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-people-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-people/security/zoho-people-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-people-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zoho-people/authentication/zoho-people-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-people-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-people/scopes/zoho-people-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-people-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/people/
- group: other
  title: ''
  type: ProductOverview
  url: https://www.zoho.com/people/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/people/api/overview.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.zoho.com/portal/en/kb/people
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/people/zohopeople-pricing.html
- group: start
  title: ''
  type: Signup
  url: https://www.zoho.com/people/signup.html
- group: start
  title: ''
  type: Login
  url: https://people.zoho.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.zoho.com/people/integrations.html
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/people/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zoho.com/
- group: operate
  title: ''
  type: StatusPageRSS
  url: https://status.zoho.com/rss
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoho
- group: other
  title: ''
  type: ZohoOneSuite
  url: https://www.zoho.com/one/
- group: operate
  title: ''
  type: Community
  url: https://help.zoho.com/portal/en/community/zoho-people
created: '2026-05-23'
description: Zoho People is Zoho's cloud-based, AI-first HR management system (HRMS) spanning core HR, time and attendance, leave, performance, learning, recruitment, payroll and analytics — bundled inside the Zoho One business suite. The Zoho People REST API exposes employee records, custom forms, leave, attendance, time tracking, automation, and dashboard data in XML or JSON, secured with Zoho OAuth 2.0 via the Zoho Accounts service and the seven `ZOHOPEOPLE` scopes (employee, forms, dashboard, automation, timetracker, attendance, leave).
examples:
- key_count: 3
  name: Apply For Leave Example
  slug: apply-for-leave-example
- key_count: 3
  name: Check In Out Example
  slug: check-in-out-example
- key_count: 3
  name: Create Time Log Example
  slug: create-time-log-example
- key_count: 3
  name: List Employees Example
  slug: list-employees-example
- key_count: 3
  name: List Leave Types Example
  slug: list-leave-types-example
- key_count: 3
  name: Trigger Workflow Example
  slug: trigger-workflow-example
finops:
- has_sources: false
  method: generated
  name: Zoho People Finops
  primary_unit: ''
  service_category: ''
  slug: zoho-people-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-people.png
json_schemas:
- name: ZohoPeopleAttendanceEntry
  property_count: 7
  slug: zoho-people-attendance-entry
- name: ZohoPeopleEmployee
  property_count: 14
  slug: zoho-people-employee
- name: ZohoPeopleLeaveRequest
  property_count: 7
  slug: zoho-people-leave-request
- name: ZohoPeopleLeaveType
  property_count: 7
  slug: zoho-people-leave-type
- name: ZohoPeopleTimeLog
  property_count: 7
  slug: zoho-people-time-log
jsonld:
- class_count: 27
  name: Zoho People Context
  property_count: 8
  slug: zoho-people-context
layout: provider
modified: '2026-05-23'
name: Zoho People
nav: Providers
network: true
overview: 'Zoho People publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Attendance API, Automation API, Dashboard API, and 4 more. Tagged areas include Human Resources, HRMS, HRIS, Employee Management, and Attendance.


  The Zoho People catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Zoho People''s developer surface includes getting-started guide, authentication, documentation, pricing, signup flow, engineering blog, and 37 more developer resources.'
plans:
- name: Zoho People Plans Pricing
  plan_count: 5
  slug: zoho-people-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: Zoho People Rate Limits
  slug: zoho-people-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zoho People — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zoho-people-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Zoho People API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: zoho-people-rules
scopes:
- name: Zoho People Scopes
  scope_count: 13
  slug: zoho-people-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.37
      facet: regulatory
      mean: 18.8
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.3
  coverage:
    artifact_dirs: 36
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.8
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 61.9
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zoho-people/zoho-people-2026-06-20T201945.png
security:
- kind: authentication
  name: Zoho People Authentication
  slug: zoho-people-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zoho People Domain Security
  slug: zoho-people-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho People Vulnerability Disclosure
  slug: zoho-people-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zoho-people
tags:
- Human Resources
- HRMS
- HRIS
- Employee Management
- Attendance
- Leave Management
- Time Tracking
- Performance Management
- Onboarding
- Zoho
- Authentication
website: https://www.zoho.com/people/
---
