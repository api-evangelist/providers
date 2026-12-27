---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Rippling Agentic Access
  operation_count: 29
  slug: rippling-agentic-access
  summary_line: 29 operations · 10 acting
api_count: 1
apis:
- description: Read and write employee records — personal information, employment details, manager hierarchy, work email, work location, and custom employee fields — for active and terminated workers.
  name: Rippling Employees API
  slug: rippling-employees-api
- description: Retrieve company-level metadata, legal entities, business addresses, and account-wide configuration scoped to the authenticated tenant.
  name: Rippling Companies API
  slug: rippling-companies-api
- description: List and manage departments and the hierarchical org structure used to group employees and route approvals.
  name: Rippling Departments API
  slug: rippling-departments-api
- description: Manage cross-functional teams that group employees independently of the department hierarchy.
  name: Rippling Teams API
  slug: rippling-teams-api
- description: Read and manage company work locations including office addresses and remote-work designations referenced by employee records.
  name: Rippling Work Locations API
  slug: rippling-work-locations-api
- description: Push earnings, deductions, and reimbursements into Rippling Payroll for off-cycle and on-cycle pay runs, and read pay-history events.
  name: Rippling Payroll API
  slug: rippling-payroll-api
- description: Submit and manage time-off requests, leave balances, and policies for vacation, sick leave, and other absence categories.
  name: Rippling Time Off API
  slug: rippling-time-off-api
- description: Capture clock-in / clock-out events, hourly timesheets, breaks, and shift schedules for hourly and shift-based workers.
  name: Rippling Time Tracking API
  slug: rippling-time-tracking-api
- description: Retrieve employee benefits enrollments, dependents, and plan details across health, dental, vision, and other insurance lines.
  name: Rippling Benefits API
  slug: rippling-benefits-api
- description: Submit and approve employee expense reports, attach receipts, and reimburse approved expenses through Rippling Spend.
  name: Rippling Expenses API
  slug: rippling-expenses-api
- description: Issue, manage, and reconcile corporate cards, spend limits, and transactions for Rippling Spend customers.
  name: Rippling Corporate Cards API
  slug: rippling-corporate-cards-api
- description: Manage vendor invoices, approvals, and payments through Rippling Bill Pay for accounts-payable workflows.
  name: Rippling Bill Pay API
  slug: rippling-bill-pay-api
- description: Sync candidates, applications, and offers between external ATS platforms and Rippling's recruiting and onboarding flows.
  name: Rippling Recruiting API
  slug: rippling-recruiting-api
- description: Trigger new-hire onboarding, capture personal details, distribute offer letters and policy documents, and provision day-one access.
  name: Rippling Onboarding API
  slug: rippling-onboarding-api
- description: Manage company-owned devices, MDM enrollment, ownership assignment, and lifecycle status across macOS, Windows, iOS, and Android.
  name: Rippling Devices API
  slug: rippling-devices-api
- description: Manage SaaS app provisioning, role assignment, and de-provisioning across the Rippling Apps catalog for IT teams.
  name: Rippling Apps API
  slug: rippling-apps-api
- description: SCIM 2.0 endpoints for inbound user, group, and role provisioning from identity providers (Okta, Azure AD, Google) and outbound to partner SaaS applications.
  name: Rippling SCIM API
  slug: rippling-scim-api
- description: Configure SAML/OIDC single sign-on between Rippling as an IdP and external service providers, plus SP integrations into Rippling.
  name: Rippling SSO API
  slug: rippling-sso-api
- description: Define and read custom fields attached to employees, departments, and other Rippling resources for tenant-specific metadata.
  name: Rippling Custom Fields API
  slug: rippling-custom-fields-api
- description: Subscribe to Rippling events (employee created/updated/terminated, time-off approved, payroll finalized, device assigned) for near real-time downstream integration.
  name: Rippling Webhooks API
  slug: rippling-webhooks-api
- baseURL: https://api.rippling.com
  baseurl_source: spec
  description: The Rippling Platform API exposes core HRIS resources — companies, employees, departments, work locations, custom fields, employment types, and compensation history — for partners building HR-data int
  name: Rippling Platform API
  phrasing_intents:
  - id: getMe
    intent: Get the user behind the token
    question: Which user does my API token belong to?
  - id: getCompanies
    intent: List companies the token can access
    question: Which companies can my token read?
  - id: getCompanyActivity
    intent: List recent company activity events
    question: What account changes happened in my company recently?
  - id: getEmployees
    intent: List active employees
    question: Who are the active employees in my company?
  - id: getEmployeesIncludeTerminated
    intent: List all employees including terminated ones
    question: Can I include terminated employees in the employee list?
  - id: getEmployeeById
    intent: Get an employee by ID
    question: How do I look up one employee by their ID?
  - id: getDepartments
    intent: List departments
    question: What departments exist in my company?
  - id: getWorkLocations
    intent: List work locations
    question: Where do employees work?
  phrasing_ops: 29
  slug: rippling-platform-api
artifact_total: 43
asyncapis:
- description: 'Rippling Partner Applications listed in the Rippling App Shop can register a webhook URL to receive event-triggered notifications when relevant changes occur in a customer''s Rippling tenant. Rippling '
  name: Rippling Partner Webhooks
  slug: rippling-webhooks-asyncapi
- description: ''
  name: Rippling Webhooks
  slug: rippling-webhooks
collections:
- collection_type: open
  name: Rippling API (Base API) Platform API
  slug: open-rippling-platform-api
- collection_type: open
  name: Rippling Platform API (Base API)
  slug: open-rippling
common:
- group: design
  href: https://artifacts.apis.io/rippling/lifecycle/rippling-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rippling-lifecycle.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.rippling.com/tos
- group: operate
  title: ''
  type: Support
  url: https://help.rippling.com
- group: design
  href: https://artifacts.apis.io/rippling/rules/rippling-rules.yml
  title: ''
  type: Spectral
  url: rules/rippling-rules.yml
- group: design
  href: https://artifacts.apis.io/rippling/rules/rippling-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rippling-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/rippling/vocabulary/rippling-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rippling-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rippling/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rippling/asyncapi/rippling-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rippling-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rippling/asyncapi/rippling-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/rippling-webhooks-asyncapi.yml
- group: build
  href: https://artifacts.apis.io/rippling/cli/rippling-cli.yml
  title: ''
  type: CLI
  url: cli/rippling-cli.yml
- group: operate
  href: https://artifacts.apis.io/rippling/changelog/rippling-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rippling-changelog.yml
- group: design
  href: https://artifacts.apis.io/rippling/conventions/rippling-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rippling-conventions.yml
- group: design
  href: https://artifacts.apis.io/rippling/errors/rippling-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rippling-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rippling/conformance/rippling-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rippling-conformance.yml
- group: other
  href: https://artifacts.apis.io/rippling/overlays/rippling-platform-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rippling-platform-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rippling/llms/rippling-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rippling-llms.txt
- group: agent
  href: https://artifacts.apis.io/rippling/well-known/rippling-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rippling-well-known.yml
- group: other
  href: https://artifacts.apis.io/rippling/hosts/rippling-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rippling-hosts.yml
- group: build
  href: https://artifacts.apis.io/rippling/integrations/rippling-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rippling-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rippling/vendors/rippling-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rippling-vendors.yml
- group: build
  href: https://artifacts.apis.io/rippling/packages/rippling-packages.yml
  title: ''
  type: SDKs
  url: packages/rippling-packages.yml
- group: build
  href: https://artifacts.apis.io/rippling/packages/rippling-packages.yml
  title: ''
  type: Packages
  url: packages/rippling-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.rippling.com/
- group: auth
  title: ''
  type: Security
  url: https://www.rippling.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.rippling.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.rippling.com/documentation/rest-api/essentials/quickstart
- group: other
  href: https://artifacts.apis.io/rippling/capabilities/rippling-capability-edges.yml
  title: Rippling Business Capability Map
  type: CapabilityMap
  url: capabilities/rippling-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rippling/agentic-access/rippling-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rippling-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rippling/security/rippling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rippling-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rippling/authentication/rippling-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rippling-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rippling
- group: company
  title: ''
  type: Website
  url: https://www.rippling.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.rippling.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rippling.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.rippling.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rippling.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rippling.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rippling
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rippling.com/privacy
- group: commercial
  href: https://artifacts.apis.io/rippling/plans/rippling-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rippling-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rippling/rate-limits/rippling-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rippling-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rippling/finops/rippling-finops.yml
  title: ''
  type: FinOps
  url: finops/rippling-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.rippling.com/platform/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.rippling.com/llms.txt
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://developer.rippling.com/documentation/mcp
- group: other
  href: https://artifacts.apis.io/rippling/privacy/rippling-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rippling-privacy-policy.yml
coverage:
  checked: '2026-12-11'
  detail: Rippling developer docs are rendered via Docusaurus JavaScript and no OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://developer.rippling.com/documentation/rest-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-08'
description: Rippling offers a unified platform that combines HR, payroll, IT, and finance tools to manage a company’s global workforce. It enables businesses to onboard, pay, and administer employees and contractors, while providing identity and access management, device management, and compliance automation. The system integrates data across roles, locations, and reporting lines to support reporting, analytics, and AI‑driven automation.
features:
- Unified HR, IT, and Finance platform with composable products
- Per-employee-per-month pricing across all modules (custom-quoted)
- Platform API for HRIS data partners
- SCIM 2.0 inbound and outbound for IdP and SaaS provisioning
- Devices and MDM across macOS, Windows, iOS, Android
- Apps catalog for SaaS provisioning and de-provisioning
- Webhooks for HRIS, payroll, time-off, and device events
- OAuth2 Marketplace apps for partner integrations
- SAML / OIDC SSO as IdP and SP
finops:
- has_sources: true
  method: generated
  name: Rippling Finops
  primary_unit: ''
  service_category: HR
  slug: rippling-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rippling.png
layout: provider
modified: '2026-09-19'
name: Rippling
nav: Providers
network: true
overview: 'Rippling publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Webhooks API, Platform API, and 19 more. Tagged areas include Human Resources, HCM, Payroll, IT, and Identity.


  The Rippling catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 2 Spectral governance rulesets.


  Rippling''s developer surface includes support, CLI, changelog, getting-started guide, authentication, documentation, pricing, and 39 more developer resources.'
plans:
- name: Rippling Plans Pricing
  plan_count: 8
  slug: rippling-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: Rippling Rate Limits
  slug: rippling-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Rippling — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: rippling-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Rippling API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: rippling-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.21
      facet: regulatory
      mean: 18.8
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.5
  coverage:
    artifact_dirs: 35
    catalog_earned: 38.8
    catalog_earned_first_party: 0.0
    catalog_gap: 76.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 59.2
    developer_ergonomics: 57.4
    discoverability: 57.1
    operational_transparency: 57.1
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rippling/rippling-2026-06-20T193125.png
security:
- kind: authentication
  name: Rippling Authentication
  slug: rippling-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rippling Domain Security
  slug: rippling-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: rippling-list-employees-and-leave-balance
  slug: rippling-list-employees-and-leave-balance
  url: https://artifacts.apis.io/rippling/skills/rippling-list-employees-and-leave-balance.md
slug: rippling
tags:
- Human Resources
- HCM
- Payroll
- IT
- Identity
- SCIM
- Devices
- Spend Management
- Identity Federation
website: https://www.rippling.com/
---
