---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 86
  human_in_the_loop: 0
  name: SalaryBox Agentic Access
  operation_count: 179
  slug: salarybox-agentic-access
  summary_line: 179 operations · 86 acting
api_count: 1
apis:
- description: Remote MCP server, advertised in the provider llms.txt, that searches and reads the SalaryBox API documentation (search, keyword search, ask, fetch page). It does not call the Customer API.
  name: SalaryBox Documentation MCP Server
  slug: salarybox-docs-mcp
- baseURL: https://api.salaryboxapp.com/v2/customer/v1
  baseurl_source: declared
  description: The attendance API from SalaryBox, for attendance.
  name: SalaryBox Attendance API
  slug: salarybox-attendance-api
- baseURL: https://api.salaryboxapp.com/v2/customer/v1
  baseurl_source: declared
  description: The billing API from SalaryBox, for billing.
  name: SalaryBox Billing API
  slug: salarybox-billing-api
- baseURL: https://api.salaryboxapp.com/v2/customer/v1
  baseurl_source: declared
  description: The company API from SalaryBox, for company.
  name: SalaryBox Company API
  slug: salarybox-company-api
- baseURL: https://api.salaryboxapp.com/v2/customer/v1
  baseurl_source: declared
  description: The crm API from SalaryBox, for crm.
  name: SalaryBox CRM API
  slug: salarybox-crm-api
- baseURL: https://api.salaryboxapp.com/v2/customer/v1
  baseurl_source: declared
  description: The leave API from SalaryBox, for leave.
  name: SalaryBox Leave API
  slug: salarybox-leave-api
- baseURL: https://api.salaryboxapp.com/v2/customer/v1
  baseurl_source: declared
  description: The location API from SalaryBox, for location.
  name: SalaryBox Location API
  slug: salarybox-location-api
- baseURL: https://api.salaryboxapp.com/v2/customer/v1
  baseurl_source: declared
  description: The payroll API from SalaryBox, for payroll.
  name: SalaryBox Payroll API
  slug: salarybox-payroll-api
- baseURL: https://api.salaryboxapp.com/v2/customer/v1
  baseurl_source: declared
  description: The staff API from SalaryBox, for staff.
  name: SalaryBox Staff API
  slug: salarybox-staff-api
- baseURL: https://api.salaryboxapp.com/v2/customer/v1
  baseurl_source: declared
  description: The staffVerification API from SalaryBox, for staffverification.
  name: SalaryBox Staff Verification API
  slug: salarybox-staffverification-api
artifact_total: 27
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.salaryboxapp.com/
- group: agent
  href: https://artifacts.apis.io/salarybox/agentic-access/salarybox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salarybox-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/salarybox/rate-limits/salarybox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salarybox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salarybox/plans/salarybox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salarybox-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/salarybox/rules/salarybox-rules.yml
  title: ''
  type: Spectral
  url: rules/salarybox-rules.yml
- group: design
  href: https://artifacts.apis.io/salarybox/json-ld/salarybox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/salarybox-context.jsonld
- group: design
  href: https://artifacts.apis.io/salarybox/vocabulary/salarybox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salarybox-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/salarybox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/salarybox/data-model/salarybox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salarybox-data-model.yml
- group: operate
  href: https://artifacts.apis.io/salarybox/changelog/salarybox-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/salarybox-changelog.yml
- group: design
  href: https://artifacts.apis.io/salarybox/conventions/salarybox-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/salarybox-conventions.yml
- group: design
  href: https://artifacts.apis.io/salarybox/conventions/salarybox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salarybox-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.salarybox.in/versioning#deprecated-parameters
- group: design
  href: https://artifacts.apis.io/salarybox/lifecycle/salarybox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salarybox-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salarybox/errors/salarybox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salarybox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salarybox/conformance/salarybox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salarybox-conformance.yml
- group: other
  href: https://artifacts.apis.io/salarybox/overlays/salarybox-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salarybox-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/salarybox/llms/salarybox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salarybox-llms.txt
- group: build
  href: https://artifacts.apis.io/salarybox/mcp/salarybox-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/salarybox-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/salarybox/well-known/salarybox-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/salarybox-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/salarybox/well-known/salarybox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salarybox-well-known.yml
- group: other
  href: https://artifacts.apis.io/salarybox/hosts/salarybox-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salarybox-hosts.yml
- group: build
  href: https://artifacts.apis.io/salarybox/integrations/salarybox-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/salarybox-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/salarybox/vendors/salarybox-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/salarybox-vendors.yml
- group: auth
  href: https://artifacts.apis.io/salarybox/authentication/salarybox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salarybox-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salarybox/security/salarybox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salarybox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salarybox.in/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.salarybox.in/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.salarybox.in/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.salarybox.in/welcome
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.salarybox.in/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://salarybox.in/pricing/
- group: company
  title: ''
  type: Blog
  url: https://salarybox.in/blog/
- group: operate
  title: ''
  type: Support
  url: https://docs.salarybox.in/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://salarybox.in/resources/help-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salarybox.in/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salarybox.in/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://web.salarybox.in/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/salaryboxapp/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/salaryboxapp
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@salaryboxapp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.salarybox.in/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://salarybox.in/privacy-policy/
created: '2026-12-23'
description: SalaryBox is an Indian employee attendance and payroll platform built by Cresce Technology Private Limited (Gurugram), used by small and growing businesses for GPS and selfie attendance, shifts and rosters, leave, payroll with statutory compliance, field-force tracking and staff verification. Its Customer API lets a company read and manage its own staff, attendance, payroll, leave, location and CRM data with an API key, and the documentation publishes an OpenAPI contract, llms.txt and a documentation MCP server.
image: https://salarybox.in/wp-content/uploads/2025/06/Screenshot-2025-06-21-185152.png
json_schemas:
- name: CompanySettingsUpdateRequest
  property_count: 10
  slug: salarybox-company-settings-update-request
- name: PayrollPaymentUpdateRequest
  property_count: 10
  slug: salarybox-payroll-payment-update-request
- name: PayrollWorkBasisPaymentUpdateRequest
  property_count: 11
  slug: salarybox-payroll-work-basis-payment-update-request
- name: StaffCreateRequest
  property_count: 31
  slug: salarybox-staff-create-request
- name: StaffEmploymentHistoryUpdateRequest
  property_count: 9
  slug: salarybox-staff-employment-history-update-request
- name: StaffUpdateRequest
  property_count: 31
  slug: salarybox-staff-update-request
jsonld:
- class_count: 120
  name: Salarybox Context
  property_count: 150
  slug: salarybox-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.salarybox.in over streamable HTTP; 4 tools listed.
  name: SalaryBox documentation MCP server
  slug: fern-docs-mcp-server
modified: '2026-12-23'
name: SalaryBox
nav: Providers
network: true
overview: 'SalaryBox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Attendance API, Billing API, Company API, and 7 more. Tagged areas include Company, Payroll, Attendance, Human Resources, and Workforce Management.


  The SalaryBox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SalaryBox''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 36 more developer resources.'
plans:
- name: SalaryBox Plans Pricing
  plan_count: 3
  slug: salarybox-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 10
  name: SalaryBox Rate Limits
  slug: salarybox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: SalaryBox API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 6
  slug: salarybox-rules
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 18.8
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.31
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: SalaryBox Authentication
  slug: salarybox-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SalaryBox Domain Security
  slug: salarybox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: salarybox-approve-leave-requests
  slug: salarybox-approve-leave-requests
  url: https://artifacts.apis.io/salarybox/skills/salarybox-approve-leave-requests.md
- name: salarybox-daily-attendance-report
  slug: salarybox-daily-attendance-report
  url: https://artifacts.apis.io/salarybox/skills/salarybox-daily-attendance-report.md
- name: salarybox-run-monthly-payroll-summary
  slug: salarybox-run-monthly-payroll-summary
  url: https://artifacts.apis.io/salarybox/skills/salarybox-run-monthly-payroll-summary.md
slug: salarybox
tags:
- Company
- Payroll
- Attendance
- Human Resources
- Workforce Management
- India
- Leave Management
website: https://salarybox.in/
---
