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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 46
  human_in_the_loop: 1
  name: Absentify Agentic Access
  operation_count: 79
  slug: absentify-agentic-access
  summary_line: 79 operations · 46 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Absences API from Absentify — 1 operation(s) for absences.
  name: Absentify Absences API
  slug: absentify-absences-api
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Departments API from Absentify — 2 operation(s) for departments.
  name: Absentify Departments API
  slug: absentify-departments-api
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Leave types API from Absentify — 3 operation(s) for leave types.
  name: Absentify Leave types API
  slug: absentify-leave-types-api
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Members API from Absentify — 10 operation(s) for members.
  name: Absentify Members API
  slug: absentify-members-api
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Public holidays API from Absentify — 2 operation(s) for public holidays.
  name: Absentify Public holidays API
  slug: absentify-public-holidays-api
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Requests API from Absentify — 9 operation(s) for requests.
  name: Absentify Requests API
  slug: absentify-requests-api
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Workspace API from Absentify — 1 operation(s) for workspace.
  name: Absentify Workspace API
  slug: absentify-workspace-api
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Allowance Management API from Absentify — 20 operation(s) for allowance management.
  name: Absentify Allowance Management API
  slug: absentify-allowance-management-api
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Exports API from Absentify — 2 operation(s) for exports.
  name: Absentify Exports API
  slug: absentify-exports-api
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Out of office API from Absentify — 2 operation(s) for out of office.
  name: Absentify Out of office API
  slug: absentify-out-of-office-api
- baseURL: https://api.absentify.com/api/v1
  baseurl_source: declared
  description: The Overtime API from Absentify — 5 operation(s) for overtime.
  name: Absentify Overtime API
  slug: absentify-overtime-api
artifact_total: 79
collections:
- collection_type: postman
  name: Absentify Absences API
  slug: postman-absentify-absences-api
- collection_type: postman
  name: Absentify Absences Departments API
  slug: postman-absentify-departments-api
- collection_type: postman
  name: Absentify Absences Leave types API
  slug: postman-absentify-leave-types-api
- collection_type: postman
  name: Absentify Absences Members API
  slug: postman-absentify-members-api
- collection_type: postman
  name: Absentify Absences Public holidays API
  slug: postman-absentify-public-holidays-api
- collection_type: postman
  name: Absentify Absences Requests API
  slug: postman-absentify-requests-api
- collection_type: postman
  name: Absentify Absences Workspace API
  slug: postman-absentify-workspace-api
- collection_type: open
  name: Absentify Absences API
  slug: open-absentify-absences-api
- collection_type: open
  name: Absentify Absences Departments API
  slug: open-absentify-departments-api
- collection_type: open
  name: Absentify Absences Leave types API
  slug: open-absentify-leave-types-api
- collection_type: open
  name: Absentify Absences Members API
  slug: open-absentify-members-api
- collection_type: open
  name: Absentify Absences Public holidays API
  slug: open-absentify-public-holidays-api
- collection_type: open
  name: Absentify Absences Requests API
  slug: open-absentify-requests-api
- collection_type: open
  name: Absentify Absences Workspace API
  slug: open-absentify-workspace-api
- collection_type: open
  name: Absentify API
  slug: open-absentify
common:
- group: commercial
  href: https://artifacts.apis.io/absentify/plans/absentify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/absentify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/absentify/rate-limits/absentify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/absentify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/absentify/finops/absentify-finops.yml
  title: ''
  type: FinOps
  url: finops/absentify-finops.yml
- group: other
  href: https://artifacts.apis.io/absentify/capabilities/absentify-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/absentify-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.absentify.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/absentify/overview
- group: agent
  href: https://artifacts.apis.io/absentify/agentic-access/absentify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/absentify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/absentify/security/absentify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/absentify-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/absentify/security/absentify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/absentify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/absentify/security/absentify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/absentify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/absentify/authentication/absentify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/absentify-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/absentify
- group: start
  title: ''
  type: Portal
  url: https://absentify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://absentify.com/docs/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://absentify.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://absentify.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://absentify.com/terms-and-conditions
- group: company
  title: ''
  type: Blog
  url: https://absentify.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.absentify.com
- group: auth
  title: ''
  type: Security
  url: https://absentify.com/security
- group: build
  title: MCP Server
  type: Tools
  url: https://absentify.com/docs/en/mcp-server
- group: design
  href: https://artifacts.apis.io/absentify/rules/absentify-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/absentify-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/absentify/vocabulary/absentify-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/absentify-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/absentify/terms/absentify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/absentify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/absentify/privacy/absentify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/absentify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/absentify/compliance/absentify-compliance.yml
  title: ''
  type: Attestations
  url: compliance/absentify-compliance.yml
- group: other
  href: https://artifacts.apis.io/absentify/eligibility/absentify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/absentify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/absentify/ai-preferences/absentify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/absentify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/absentify/data-license/absentify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/absentify-data-license.yml
created: '2025-02-17'
description: Absentify is an absence management platform integrated with Microsoft 365 and Microsoft Teams that helps businesses track and manage employee absences, leave requests, approvals, and team schedules. Built by BrainCore Solutions GmbH, it provides a REST API for integrating absence management into custom workflows, HR systems, and business automation tools.
examples:
- key_count: 7
  name: Absentify Absence Example
  slug: absentify-absence-example
- key_count: 6
  name: Absentify Department Example
  slug: absentify-department-example
- key_count: 12
  name: Absentify Leave Type Example
  slug: absentify-leave-type-example
- key_count: 13
  name: Absentify Member Example
  slug: absentify-member-example
- key_count: 6
  name: Absentify Public Holiday Calendar Example
  slug: absentify-public-holiday-calendar-example
- key_count: 14
  name: Absentify Request Example
  slug: absentify-request-example
- key_count: 8
  name: Absentify Workspace Example
  slug: absentify-workspace-example
features:
- description: Track and manage employee absences, time off, and leave requests across the organization.
  name: Absence Tracking
- description: Submit, approve, decline, and cancel leave requests with multi-level approval workflows.
  name: Leave Request Management
- description: Native integration with Microsoft 365 and Microsoft Teams for seamless absence management in existing workflows.
  name: Microsoft 365 Integration
- description: Organize employees into departments with custom leave type entitlements and approval chains.
  name: Department Management
- description: Define custom leave types with color coding, limits, approval requirements, and accrual policies.
  name: Leave Type Configuration
- description: Manage public holiday calendars per region and apply them to members and departments.
  name: Public Holiday Calendars
- description: Receive real-time webhook notifications for request creation and status changes.
  name: Webhook Support
- description: Configure workspace-wide settings, fiscal year, and default approval workflows.
  name: Workspace Management
- description: Query absences broken down by individual day for reporting and payroll integration.
  name: Absence Per Day Reporting
finops:
- has_sources: true
  method: derived
  name: Absentify Finops
  primary_unit: ''
  service_category: ''
  slug: absentify-finops
  template: true
image: /assets/icons/absentify.png
integrations:
- description: Native Microsoft Teams app for submitting and approving absence requests without leaving Teams.
  name: Microsoft Teams
- description: Deep integration with Microsoft 365 calendar, Active Directory, and identity management.
  name: Microsoft 365
- description: Connect absentify to thousands of apps via Zapier automation workflows.
  name: Zapier
- description: Automate absence management workflows using Make's visual automation platform.
  name: Make (Integromat)
- description: Send real-time absence event notifications to any system via configurable webhooks.
  name: Custom Webhooks
json_schemas:
- name: Absence
  property_count: 4
  slug: absentify-absence
- name: Department
  property_count: 4
  slug: absentify-department
- name: LeaveType
  property_count: 7
  slug: absentify-leave-type
- name: Member
  property_count: 12
  slug: absentify-member
- name: PublicHolidayCalendar
  property_count: 5
  slug: absentify-public-holiday-calendar
- name: Request
  property_count: 10
  slug: absentify-request
- name: Workspace
  property_count: 4
  slug: absentify-workspace
json_structures:
- name: Absentify Absence Structure
  property_count: 0
  slug: absentify-absence-structure
- name: Absentify Department Structure
  property_count: 0
  slug: absentify-department-structure
- name: Absentify Leave Type Structure
  property_count: 0
  slug: absentify-leave-type-structure
- name: Absentify Member Structure
  property_count: 0
  slug: absentify-member-structure
- name: Absentify Public Holiday Calendar Structure
  property_count: 0
  slug: absentify-public-holiday-calendar-structure
- name: Absentify Request Structure
  property_count: 0
  slug: absentify-request-structure
- name: Absentify Workspace Structure
  property_count: 0
  slug: absentify-workspace-structure
jsonld:
- class_count: 9
  name: Absentify Context
  property_count: 36
  slug: absentify-context
layout: provider
modified: '2026-05-19'
name: Absentify
nav: Providers
network: true
overview: 'Absentify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Absences API, Departments API, Leave types API, and 8 more. Tagged areas include Absence Management, Human Resources, Leave Management, and Microsoft Teams.


  The Absentify catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Absentify''s developer surface includes authentication, developer portal, documentation, pricing, engineering blog, tooling, and 23 more developer resources.'
plans:
- name: Absentify Plans Pricing
  plan_count: 4
  slug: absentify-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Absentify Rate Limits
  slug: absentify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Absentify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: absentify-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Absentify API Rules
  rule_count: 28
  severity_counts:
    error: 5
    hint: 0
    info: 4
    warn: 19
  slug: absentify-spectral-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.47
      facet: regulatory
      mean: 18.8
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.11
  coverage:
    artifact_dirs: 33
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 76.6
    contract_governance: 27.3
    contract_quality: 86.1
    developer_ergonomics: 33.7
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 35.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/absentify/absentify-2026-06-20T163354.png
security:
- kind: authentication
  name: Absentify Authentication
  slug: absentify-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Absentify Domain Security
  slug: absentify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Absentify Vulnerability Disclosure
  slug: absentify-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Absentify Trust Center
  slug: absentify-trust-center
  summary_line: ISO 27001, GDPR
slug: absentify
tags:
- Absence Management
- Human Resources
- Leave Management
- Microsoft Teams
use_cases:
- description: Integrate absence data into HRIS platforms like SAP, Workday, or BambooHR for unified people management.
  name: HR System Integration
- description: Export absence data to payroll systems to automatically calculate pay adjustments for time off.
  name: Payroll Processing
- description: Sync absence data into scheduling tools to prevent understaffing and manage coverage.
  name: Team Scheduling
- description: Generate absence reports for regulatory compliance, labor law adherence, and audit purposes.
  name: Compliance Reporting
- description: Build custom absence request approval workflows integrated with business process automation tools.
  name: Custom Approval Workflows
- description: Analyze absence trends, patterns, and costs to improve workforce planning and reduce absenteeism.
  name: Absence Analytics
- description: Automate absence-related notifications and approvals directly within Microsoft Teams channels.
  name: Microsoft Teams Automation
website: https://www.absentify.com/
---
