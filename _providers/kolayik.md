---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: KolayIK Agentic Access
  operation_count: 46
  slug: kolayik-agentic-access
  summary_line: 46 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Approval Process API from KolayIK — 1 operation(s) for approval process.
  name: KolayIK Approval Process API
  phrasing_intents:
  - id: approvalProcessList
    intent: List approval processes
    question: Which approval processes are configured in Kolay?
  phrasing_ops: 1
  slug: kolayik-approval-process-api
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Calendar API from KolayIK — 5 operation(s) for calendar.
  name: KolayIK Calendar API
  phrasing_intents:
  - id: eventCreate
    intent: Create a calendar event
    question: How do I add an event to a calendar?
  - id: eventView
    intent: View a calendar event
    question: What are the details of a specific event?
  - id: eventList
    intent: List calendar events
    question: Which events are on the calendar?
  - id: eventUpdate
    intent: Update a calendar event
    question: How do I change an existing event?
  - id: eventDelete
    intent: Delete a calendar event
    question: How do I remove an event from the calendar?
  phrasing_ops: 5
  slug: kolayik-calendar-api
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Expense API from KolayIK — 1 operation(s) for expense.
  name: KolayIK Expense API
  phrasing_intents:
  - id: expenseListCategories
    intent: List expense categories
    question: What expense categories are set up for my company?
  phrasing_ops: 1
  slug: kolayik-expense-api
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Leave API from KolayIK — 3 operation(s) for leave.
  name: KolayIK Leave API
  phrasing_intents:
  - id: leaveList
    intent: List leave records
    question: How do I see all leave records taken by one employee?
  - id: leaveCreate
    intent: Record a leave
    question: How do I record a vacation or sick leave for an employee?
  - id: leaveView
    intent: View a leave record
    question: What dates and type does a specific leave record cover?
  phrasing_ops: 3
  slug: kolayik-leave-api
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Payroll API from KolayIK — 2 operation(s) for payroll.
  name: KolayIK Payroll API
  phrasing_intents:
  - id: payrollSheetView
    intent: View a payroll run's full payroll sheet
    question: Can I get the full payroll sheet for a payroll run as JSON instead of an Excel export?
  - id: payrollList
    intent: List payroll periods
    question: Which payroll runs were run in a given year?
  phrasing_ops: 2
  slug: kolayik-payroll-api
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Person API from KolayIK — 18 operation(s) for person.
  name: KolayIK Person API
  slug: kolayik-person-api
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Profile API from KolayIK — 1 operation(s) for profile.
  name: KolayIK Profile API
  phrasing_intents:
  - id: profileMe
    intent: Get my own profile
    question: How do I see my own profile details?
  phrasing_ops: 1
  slug: kolayik-profile-api
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Timelog API from KolayIK — 4 operation(s) for timelog.
  name: KolayIK Timelog API
  phrasing_intents:
  - id: timelogCreate
    intent: Create a timelog record
    question: How do I add a new timelog entry for an employee in Kolay?
  - id: timelogList
    intent: List and filter timelogs
    question: How can I see all timelogs for a particular employee?
  - id: timelogView
    intent: View a single timelog
    question: How do I look up the details of one specific timelog?
  - id: timelogDelete
    intent: Delete a timelog record
    question: How do I remove a timelog record that was entered by mistake?
  phrasing_ops: 4
  slug: kolayik-timelog-api
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Training API from KolayIK — 5 operation(s) for training.
  name: KolayIK Training API
  phrasing_intents:
  - id: trainingCreate
    intent: Create a training session
    question: How do I schedule a new training session?
  - id: trainingView
    intent: View a training session
    question: What are the details of a training session?
  - id: trainingList
    intent: List training sessions
    question: Which training sessions are scheduled?
  - id: trainingUpdate
    intent: Update a training session
    question: How do I change the details of a training session?
  - id: trainingDelete
    intent: Delete a training session
    question: How do I cancel a training session?
  phrasing_ops: 5
  slug: kolayik-training-api
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Transaction API from KolayIK — 4 operation(s) for transaction.
  name: KolayIK Transaction API
  phrasing_intents:
  - id: transactionCreate
    intent: Create a transaction record for a person
    question: How do I add a new transaction for an employee in Kolay?
  - id: transactionView
    intent: View a single transaction's details
    question: How can I see the details of one specific transaction?
  - id: transactionList
    intent: List and filter transactions
    question: Which transactions has a particular employee had in a given date range?
  - id: transactionDelete
    intent: Delete a transaction record
    question: How do I remove a transaction record I no longer need?
  phrasing_ops: 4
  slug: kolayik-transaction-api
- baseURL: https://api.kolayik.com
  baseurl_source: declared
  description: The Unit API from KolayIK — 2 operation(s) for unit.
  name: KolayIK Unit API
  phrasing_intents:
  - id: unitCreateUnitItem
    intent: Create a unit item
    question: How do I add a new unit item to a unit?
  - id: unitShowUnitTree
    intent: List units and their items
    question: What units and items exist in my account?
  phrasing_ops: 2
  slug: kolayik-unit-api
arazzos:
- description: Resolve an employee, read their leave balances, check for overlapping leave in the window, create the leave record, and verify it.
  name: Check balances and book leave in Kolay İK
  slug: kolayik-book-leave
- description: Discover the tenant's custom person fields and org tree, create the person, verify the stored record, and assign onboarding training.
  name: Onboard an employee in Kolay İK
  slug: kolayik-onboard-employee
artifact_total: 37
collections:
- collection_type: open
  name: Kolay Public Approval Process API
  slug: open-kolayik-approval-process-api
- collection_type: open
  name: Kolay Public Approval Process Calendar API
  slug: open-kolayik-calendar-api
- collection_type: open
  name: Kolay Public Approval Process Expense API
  slug: open-kolayik-expense-api
- collection_type: open
  name: Kolay Public Approval Process Leave API
  slug: open-kolayik-leave-api
- collection_type: open
  name: Kolay Public Approval Process Payroll API
  slug: open-kolayik-payroll-api
- collection_type: open
  name: Kolay Public Approval Process Person API
  slug: open-kolayik-person-api
- collection_type: open
  name: Kolay Public Approval Process Profile API
  slug: open-kolayik-profile-api
- collection_type: open
  name: Kolay Public Approval Process Timelog API
  slug: open-kolayik-timelog-api
- collection_type: open
  name: Kolay Public Approval Process Training API
  slug: open-kolayik-training-api
- collection_type: open
  name: Kolay Public Approval Process Transaction API
  slug: open-kolayik-transaction-api
- collection_type: open
  name: Kolay Public Approval Process Unit API
  slug: open-kolayik-unit-api
common:
- group: commercial
  href: https://artifacts.apis.io/kolayik/finops/kolayik-finops.yml
  title: ''
  type: FinOps
  url: finops/kolayik-finops.yml
- group: design
  href: https://artifacts.apis.io/kolayik/rules/kolayik-rules.yml
  title: ''
  type: Spectral
  url: rules/kolayik-rules.yml
- group: design
  href: https://artifacts.apis.io/kolayik/json-ld/kolayik-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kolayik-context.jsonld
- group: design
  href: https://artifacts.apis.io/kolayik/vocabulary/kolayik-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kolayik-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/kolayik/cli/kolayik-cli.yml
  title: ''
  type: CLI
  url: cli/kolayik-cli.yml
- group: operate
  href: https://artifacts.apis.io/kolayik/lifecycle/kolayik-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kolayik-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/kolayik/hosts/kolayik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kolayik-hosts.yml
- group: build
  href: https://artifacts.apis.io/kolayik/integrations/kolayik-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kolayik-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kolayik/vendors/kolayik-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kolayik-vendors.yml
- group: build
  href: https://artifacts.apis.io/kolayik/packages/kolayik-packages.yml
  title: ''
  type: SDKs
  url: packages/kolayik-packages.yml
- group: commercial
  href: https://artifacts.apis.io/kolayik/plans/kolayik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kolayik-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kolayik/capabilities/kolayik-capability-edges.yml
  title: KolayIK Business Capability Map
  type: CapabilityMap
  url: capabilities/kolayik-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kolayik/overlays/kolayik-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kolayik-public-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/kolayik/security/kolayik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kolayik-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kolayik/agentic-access/kolayik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kolayik-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://kolayik.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.kolayik.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.kolayik.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.kolayik.com/
- group: build
  title: ''
  type: Postman
  url: https://apidocs.kolayik.com/
- group: start
  title: ''
  type: Login
  url: https://app.kolayik.com/home
- group: commercial
  title: ''
  type: Pricing
  url: https://kolayik.com/insan-kaynaklari-yazilimi-fiyatlari
- group: operate
  title: ''
  type: Support
  url: https://destek.kolayik.com/tr/
- group: operate
  title: ''
  type: HelpCenter
  url: https://destek.kolayik.com/tr/
- group: company
  title: ''
  type: Blog
  url: https://kolayik.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kolayik
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kolayik.com/kullanici-sozlesmesi
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kolayik.com/internet-sitesi-kvkk
- group: auth
  title: ''
  type: Security
  url: https://kolayik.com/bilgi-guvenligi-politikasi
- group: auth
  title: ''
  type: Compliance
  url: https://kolayik.com/bilgi-guvenligi-politikasi
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kolayik.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.kolayik.com/tr
- group: operate
  title: ''
  type: Contact
  url: https://kolayik.com/iletisim
- group: company
  title: ''
  type: About
  url: https://kolayik.com/hakkimizda
- group: learn
  title: ''
  type: Academy
  url: https://akademi.kolayik.com/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/kolayik
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kolayik/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCR3rklQaddzZsppuFM4YxHw
- group: auth
  href: https://artifacts.apis.io/kolayik/authentication/kolayik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kolayik-authentication.yml
- group: design
  href: https://artifacts.apis.io/kolayik/conventions/kolayik-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kolayik-conventions.yml
- group: design
  href: https://artifacts.apis.io/kolayik/lifecycle/kolayik-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kolayik-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kolayik/changelog/kolayik-changelog.yml
  title: Kolay changelog artifact
  type: ChangeLog
  url: changelog/kolayik-changelog.yml
- group: design
  href: https://artifacts.apis.io/kolayik/conformance/kolayik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kolayik-conformance.yml
- group: build
  href: https://artifacts.apis.io/kolayik/packages/kolayik-packages.yml
  title: ''
  type: Packages
  url: packages/kolayik-packages.yml
- group: agent
  href: https://artifacts.apis.io/kolayik/well-known/kolayik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kolayik-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kolayik/mcp/kolayik-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kolayik-mcp.yml
- group: design
  href: https://artifacts.apis.io/kolayik/data-model/kolayik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kolayik-data-model.yml
- group: agent
  href: https://artifacts.apis.io/kolayik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kolayik/arazzo/kolayik-onboard-employee.yml
  title: Onboard an employee in Kolay İK
  type: Arazzo
  url: arazzo/kolayik-onboard-employee.yml
- group: design
  href: https://artifacts.apis.io/kolayik/arazzo/kolayik-book-leave.yml
  title: Check balances and book leave in Kolay İK
  type: Arazzo
  url: arazzo/kolayik-book-leave.yml
- group: commercial
  href: https://artifacts.apis.io/kolayik/terms/kolayik-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kolayik-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kolayik/privacy/kolayik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kolayik-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kolayik/compliance/kolayik-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kolayik-compliance.yml
- group: other
  href: https://artifacts.apis.io/kolayik/eligibility/kolayik-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kolayik-eligibility.yml
created: '2026-07-17'
description: Kolay İK (Kolay Yazılım A.Ş.) is an Istanbul-based cloud human-resources and human-capital-management SaaS platform serving more than 4,500 companies and 300,000+ employees, predominantly in Türkiye. The product covers employee/personnel records (özlük), payroll (bordro), performance evaluation, shift management (vardiya), compensation review, applicant tracking, HR analytics, time and attendance (PDKS), leave management, expense and asset tracking, and training. Kolay publishes an official public REST API — the "Kolay Public API" (v2, https://api.kolayik.com) — documented as a public Postman collection at apidocs.kolayik.com, covering person, unit, leave, timelog, transaction, approval, calendar, training, expense and payroll resources, authenticated with a bearer API token created from the in-product developer settings.
finops:
- has_sources: true
  method: derived
  name: KolayIK Finops
  primary_unit: ''
  service_category: ''
  slug: kolayik-finops
  template: true
image: https://cdn.prod.website-files.com/6113889e45c6e62ebf4ca212/616f325923c82836146d34aa_kolay-ik-logo-tr.svg
json_schemas:
- name: Envelope
  property_count: 2
  slug: kolayik-envelope
jsonld:
- class_count: 1
  name: Kolayik Context
  property_count: 2
  slug: kolayik-context
layout: provider
modified: '2026-07-19'
name: KolayIK
nav: Providers
network: true
overview: 'KolayIK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Approval Process API, Calendar API, Expense API, and 8 more. Tagged areas include Company, Human Resources, Payroll, HCM, and Employee Management.


  The KolayIK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KolayIK''s developer surface includes CLI, documentation, API reference, pricing, support, engineering blog, changelog, and 47 more developer resources.'
plans:
- name: KolayIK Plans Pricing
  plan_count: 0
  slug: kolayik-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: KolayIK API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: kolayik-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 18.8
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.82
  coverage:
    artifact_dirs: 47
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 63.1
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kolayik/kolayik-2026-07-25T224126.png
security:
- kind: authentication
  name: KolayIK Authentication
  slug: kolayik-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: KolayIK Domain Security
  slug: kolayik-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: KolayIK Vulnerability Disclosure
  slug: kolayik-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: offboard-or-rehire-an-employee-in-kolay-i-k
  slug: kolayik-offboard-employee
  url: https://artifacts.apis.io/kolayik/skills/kolayik-offboard-employee.md
- name: onboard-an-employee-in-kolay-i-k
  slug: kolayik-onboard-employee
  url: https://artifacts.apis.io/kolayik/skills/kolayik-onboard-employee.md
- name: record-time-and-expenses-in-kolay-i-k
  slug: kolayik-record-time-and-expenses
  url: https://artifacts.apis.io/kolayik/skills/kolayik-record-time-and-expenses.md
- name: check-balances-and-file-a-leave-request-in-kolay-i-k
  slug: kolayik-request-and-track-leave
  url: https://artifacts.apis.io/kolayik/skills/kolayik-request-and-track-leave.md
slug: kolayik
tags:
- Company
- Human Resources
- Payroll
- HCM
- Employee Management
- Time and Attendance
- Applicant Tracking
- Software-as-a-Service
- Turkey
website: https://kolayik.com
---
