---
access_model:
  confidence: medium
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Absence.io Agentic Access
  operation_count: 12
  slug: absence-io-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 7
apis:
- baseURL: https://app.absence.io/api/v2
  baseurl_source: spec
  description: Operations for managing employee absence records.
  name: Absence.io Absences API
  slug: absence-io-absences-api
- baseURL: https://app.absence.io/api/v2
  baseurl_source: spec
  description: Operations for managing employee leave allowances and balances.
  name: Absence.io Allowances API
  slug: absence-io-allowances-api
- baseURL: https://app.absence.io/api/v2
  baseurl_source: spec
  description: Operations for retrieving organizational department information.
  name: Absence.io Departments API
  slug: absence-io-departments-api
- baseURL: https://app.absence.io/api/v2
  baseurl_source: spec
  description: Operations for retrieving office location information.
  name: Absence.io Locations API
  slug: absence-io-locations-api
- baseURL: https://app.absence.io/api/v2
  baseurl_source: spec
  description: Operations for retrieving absence reason type definitions.
  name: Absence.io Reason Types API
  slug: absence-io-reason-types-api
- baseURL: https://app.absence.io/api/v2
  baseurl_source: spec
  description: Operations for retrieving working time configurations.
  name: Absence.io Timespans API
  slug: absence-io-timespans-api
- baseURL: https://app.absence.io/api/v2
  baseurl_source: spec
  description: Operations for retrieving user/employee information.
  name: Absence.io Users API
  slug: absence-io-users-api
artifact_total: 75
collections:
- collection_type: postman
  name: Absence.io Absences API
  slug: postman-absence-io-absences-api
- collection_type: postman
  name: Absence.io Absences Allowances API
  slug: postman-absence-io-allowances-api
- collection_type: postman
  name: Absence.io Absences Departments API
  slug: postman-absence-io-departments-api
- collection_type: postman
  name: Absence.io Absences Locations API
  slug: postman-absence-io-locations-api
- collection_type: postman
  name: Absence.io Absences Reason Types API
  slug: postman-absence-io-reason-types-api
- collection_type: postman
  name: Absence.io Absences Timespans API
  slug: postman-absence-io-timespans-api
- collection_type: postman
  name: Absence.io Absences Users API
  slug: postman-absence-io-users-api
- collection_type: open
  name: Absence.io Absences API
  slug: open-absence-io-absences-api
- collection_type: open
  name: Absence.io Absences Allowances API
  slug: open-absence-io-allowances-api
- collection_type: open
  name: Absence.io Absences Departments API
  slug: open-absence-io-departments-api
- collection_type: open
  name: Absence.io Absences Locations API
  slug: open-absence-io-locations-api
- collection_type: open
  name: Absence.io Absences Reason Types API
  slug: open-absence-io-reason-types-api
- collection_type: open
  name: Absence.io Absences Timespans API
  slug: open-absence-io-timespans-api
- collection_type: open
  name: Absence.io Absences Users API
  slug: open-absence-io-users-api
- collection_type: open
  name: Absence.io API
  slug: open-absence-io
common:
- group: commercial
  href: https://artifacts.apis.io/absence-io/plans/absence-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/absence-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/absence-io/rate-limits/absence-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/absence-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/absence-io/finops/absence-io-finops.yml
  title: ''
  type: FinOps
  url: finops/absence-io-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.absence.io/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/absenceio/overview
- group: agent
  href: https://artifacts.apis.io/absence-io/agentic-access/absence-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/absence-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/absence-io/security/absence-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/absence-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/absence-io/authentication/absence-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/absence-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/absenceio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/absence-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.absence.io/pricing/pricing-packages/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.absence.io/#authentication
- group: company
  title: ''
  type: Blog
  url: https://blog.absence.io/en/
- group: company
  title: ''
  type: Partners
  url: https://promo.absence.io/partner-program
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.absence.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.absence.io/privacy-notice/
- group: design
  href: https://artifacts.apis.io/absence-io/rules/absence-io-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/absence-io-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/absence-io/vocabulary/absence-io-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/absence-io-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/absence-io/json-ld/absence-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/absence-io-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/absence-io/terms/absence-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/absence-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/absence-io/privacy/absence-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/absence-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/absence-io/eligibility/absence-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/absence-io-eligibility.yml
created: '2025-02-17'
description: Absence.io is an innovative and efficient leave management software that simplifies the process of tracking and managing employee absences. It provides a centralized platform for both employees and managers to easily request, approve, and track time-off requests. Absence.io helps streamline communication and ensure transparency within an organization by providing real-time updates on employee availability and leave balances. The REST API v2 allows integration with absences, users, allowances, departments, locations, reason types, and timespans using Hawk authentication.
examples:
- key_count: 9
  name: Absence Example
  slug: absence-example
- key_count: 8
  name: Allowance Example
  slug: allowance-example
- key_count: 4
  name: Department Example
  slug: department-example
- key_count: 4
  name: Location Example
  slug: location-example
- key_count: 5
  name: Reason Type Example
  slug: reason-type-example
- key_count: 4
  name: Timespan Example
  slug: timespan-example
- key_count: 8
  name: User Example
  slug: user-example
features:
- description: Create, approve, and track employee vacation, sick leave, and other absence types through a centralized platform.
  name: Absence Management
- description: Configure and track annual leave allowances per employee, including carryover management.
  name: Leave Allowances
- description: Configurable approval workflows for absence requests with manager notifications and audit trail.
  name: Approval Workflows
- description: Support for departments, locations, and teams to reflect your organization's hierarchy.
  name: Organizational Structure
- description: Customizable absence reason types (vacation, sick leave, parental leave, etc.) with color coding.
  name: Reason Types
- description: Define timespans with hours per day and days per week for accurate absence calculation.
  name: Working Time Configurations
- description: Full REST API for integrating absence management with ERP, HRIS, and other business systems using Hawk authentication.
  name: REST API v2
finops:
- has_sources: false
  method: generated
  name: Absence.io Finops
  primary_unit: request
  service_category: API
  slug: absence-io-finops
  template: true
image: /assets/icons/absence-io.png
integrations:
- description: Integration with Slack for absence request notifications and team visibility.
  name: Slack
- description: Integration with Jira for project planning with awareness of team availability.
  name: Atlassian Jira
- description: Integration with SharePoint for absence calendar sharing and team visibility.
  name: SharePoint
- description: Sync absence records to Google Calendar for team scheduling visibility.
  name: Google Calendar
- description: Integration with Redmine project management for resource planning.
  name: Redmine
json_schemas:
- name: DepartmentListResponse
  property_count: 4
  slug: absence-io-department-list-response
- name: ListRequest
  property_count: 4
  slug: absence-io-list-request
- name: LocationListResponse
  property_count: 4
  slug: absence-io-location-list-response
- name: ReasonTypeListResponse
  property_count: 4
  slug: absence-io-reason-type-list-response
- name: TimespanListResponse
  property_count: 4
  slug: absence-io-timespan-list-response
- name: Absence
  property_count: 9
  slug: absence
- name: Allowance
  property_count: 8
  slug: allowance
- name: Department
  property_count: 4
  slug: department
- name: Location
  property_count: 4
  slug: location
- name: ReasonType
  property_count: 5
  slug: reason-type
- name: Timespan
  property_count: 4
  slug: timespan
- name: User
  property_count: 8
  slug: user
json_structures:
- name: Absence Structure
  property_count: 9
  slug: absence-structure
- name: Allowance Structure
  property_count: 8
  slug: allowance-structure
- name: Department Structure
  property_count: 4
  slug: department-structure
- name: Location Structure
  property_count: 4
  slug: location-structure
- name: Reason Type Structure
  property_count: 5
  slug: reason-type-structure
- name: Timespan Structure
  property_count: 4
  slug: timespan-structure
- name: User Structure
  property_count: 8
  slug: user-structure
jsonld:
- class_count: 9
  name: Absence Io Context
  property_count: 28
  slug: absence-io-context
layout: provider
modified: '2026-05-19'
name: Absence.io
nav: Providers
network: true
overview: 'Absence.io is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Absences API, Allowances API, Departments API, and 4 more. Tagged areas include Absences, Employees, Leave Management, and Human Resources.


  The Absence.io catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Absence.io''s developer surface includes authentication, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Absence.io Plans Pricing
  plan_count: 3
  slug: absence-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Absence.io Rate Limits
  slug: absence-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Absence.io — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: absence-io-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Absence.io API Rules
  rule_count: 36
  severity_counts:
    error: 14
    hint: 0
    info: 6
    warn: 16
  slug: absence-io-spectral-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 18.8
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.12
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 27.3
    contract_quality: 34.1
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 11.9
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/absence-io/absence-io-2026-06-20T163343.png
security:
- kind: authentication
  name: Absence.io Authentication
  slug: absence-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Absence.io Domain Security
  slug: absence-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: absence-io
tags:
- Absences
- Employees
- Leave Management
- Human Resources
use_cases:
- description: Integrate absence data with ERP systems to automatically reflect employee availability and costs.
  name: ERP Integration
- description: Sync employee records between Absence.io and HR information systems to maintain a single source of truth.
  name: HRIS Sync
- description: Use absence and allowance data to calculate accurate payroll deductions and entitlements.
  name: Payroll Processing
- description: Query team absence data to plan project staffing and identify scheduling conflicts.
  name: Capacity Planning
- description: Generate custom reports on absence patterns, allowance usage, and team availability.
  name: Absence Reporting
- description: Pull absence and allowance data into custom HR dashboards and analytics tools.
  name: Custom Dashboards
website: https://www.absence.io/
---
