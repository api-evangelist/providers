---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Humaans Agentic Access
  operation_count: 63
  slug: humaans-io-agentic-access
  summary_line: 63 operations · 31 acting
api_count: 1
apis:
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Read-only audit trail
  name: Humaans Audit Events API
  phrasing_intents:
  - id: listAuditEvents
    intent: List audit events
    question: Who changed what in Humaans recently?
  phrasing_ops: 1
  slug: humaans-io-audit-events-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Employee bank account records
  name: Humaans Bank Accounts API
  phrasing_intents:
  - id: listBankAccounts
    intent: List bank accounts
    question: Which bank accounts are on file for employees?
  - id: createBankAccount
    intent: Add a bank account
    question: How do I add a bank account for an employee?
  - id: getBankAccount
    intent: Retrieve a bank account
    question: What account number and routing number are on file for an employee?
  - id: updateBankAccount
    intent: Update a bank account
    question: Can I correct the account number on an existing bank account?
  - id: deleteBankAccount
    intent: Delete a bank account
    question: How do I remove a bank account from an employee?
  phrasing_ops: 5
  slug: humaans-io-bank-accounts-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Tenant company record
  name: Humaans Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies are set up in Humaans?
  - id: getCompany
    intent: Retrieve a company
    question: How do I look up one company by ID?
  - id: updateCompany
    intent: Update a company
    question: Can I change a company's details?
  phrasing_ops: 3
  slug: humaans-io-companies-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Salary, bonus, and compensation history
  name: Humaans Compensations API
  phrasing_intents:
  - id: listCompensations
    intent: List employee compensation records
    question: What pay and bonus records exist for my employees?
  - id: createCompensation
    intent: Add a new compensation record
    question: How do I add a new pay or bonus record for an employee?
  - id: getCompensation
    intent: Retrieve one compensation record
    question: What are the details of a specific compensation entry?
  - id: updateCompensation
    intent: Update a compensation record
    question: Can I change an existing pay or bonus record?
  - id: deleteCompensation
    intent: Delete a compensation record
    question: How do I remove a pay or bonus record?
  phrasing_ops: 5
  slug: humaans-io-compensations-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Tenant-defined custom field definitions and values
  name: Humaans Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom fields
    question: What custom fields are defined in Humaans?
  - id: createCustomField
    intent: Create a custom field
    question: How do I add a new custom field to people records?
  - id: listCustomValues
    intent: List custom field values
    question: What values are set on custom fields?
  - id: createCustomValue
    intent: Set a custom field value
    question: How do I set a custom value on a person's record?
  phrasing_ops: 4
  slug: humaans-io-custom-fields-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Personal and company document storage
  name: Humaans Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List employee documents
    question: Which documents are on file for employees?
  - id: createDocument
    intent: Add an employee document
    question: How do I upload an employee's contract or ID?
  - id: getDocument
    intent: Retrieve an employee document
    question: How do I fetch one employee document by id?
  - id: updateDocument
    intent: Update an employee document
    question: How do I edit an existing employee document?
  - id: deleteDocument
    intent: Delete an employee document
    question: How do I remove an employee document?
  phrasing_ops: 5
  slug: humaans-io-documents-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Equipment assigned to employees
  name: Humaans Equipment API
  phrasing_intents:
  - id: listEquipment
    intent: List equipment items
    question: What equipment items are tracked in Humaans?
  - id: createEquipment
    intent: Add an equipment item
    question: How do I add a new piece of equipment?
  - id: getEquipment
    intent: Retrieve an equipment item
    question: How do I look up one equipment item by ID?
  - id: updateEquipment
    intent: Update an equipment item
    question: How do I edit an existing equipment item?
  - id: deleteEquipment
    intent: Delete an equipment item
    question: How do I remove an equipment item?
  phrasing_ops: 5
  slug: humaans-io-equipment-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Position and role definitions
  name: Humaans Job Roles API
  phrasing_intents:
  - id: listJobRoles
    intent: List job roles
    question: What job roles exist in our org?
  - id: createJobRole
    intent: Create a job role
    question: How do I add a new job title like Senior Engineer?
  - id: getJobRole
    intent: Retrieve a job role
    question: What are the details of one job role?
  - id: updateJobRole
    intent: Update a job role
    question: Can I change the title or level of an existing job role?
  - id: deleteJobRole
    intent: Delete a job role
    question: How do I remove a job title we no longer use?
  phrasing_ops: 5
  slug: humaans-io-job-roles-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Office and remote work locations
  name: Humaans Locations API
  phrasing_intents:
  - id: listLocations
    intent: List company locations
    question: Which office locations does our company have?
  - id: createLocation
    intent: Add a company location
    question: How do I add a new office location?
  - id: getLocation
    intent: Retrieve a company location
    question: What are the details of one office location?
  - id: updateLocation
    intent: Update a company location
    question: Can I change the details of an existing office location?
  - id: deleteLocation
    intent: Delete a company location
    question: How do I remove an office location?
  phrasing_ops: 5
  slug: humaans-io-locations-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Employee records, the canonical resource of the HRIS
  name: Humaans People API
  phrasing_intents:
  - id: listPeople
    intent: List people
    question: How do I get the employee records in Humaans?
  - id: createPerson
    intent: Add a person
    question: How do I add a new employee record?
  - id: getPerson
    intent: Retrieve a person
    question: How do I look up one employee by ID?
  - id: updatePerson
    intent: Update a person
    question: How do I change an employee's job title or manager?
  - id: deletePerson
    intent: Delete a person
    question: How do I remove an employee record?
  phrasing_ops: 5
  slug: humaans-io-people-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Performance reviews, cycles, templates, and ratings
  name: Humaans Performance API
  phrasing_intents:
  - id: listPerformanceReviews
    intent: List performance reviews
    question: What performance reviews have been completed for my team?
  - id: listPerformanceCycles
    intent: List performance cycles
    question: Which performance cycles are currently open?
  - id: listPerformanceTemplates
    intent: List performance review templates
    question: Which review templates are available for managers to use?
  phrasing_ops: 3
  slug: humaans-io-performance-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Time off, holidays, leave allocations, policies, and types
  name: Humaans Time Away API
  phrasing_intents:
  - id: listTimeAway
    intent: List time away requests
    question: Which time off requests have employees submitted?
  - id: createTimeAway
    intent: Request time off
    question: How do I submit a vacation request?
  - id: getTimeAway
    intent: Retrieve a time away request
    question: What are the details of one leave request?
  - id: updateTimeAway
    intent: Update a time away request
    question: Can I change the dates on a leave request?
  - id: deleteTimeAway
    intent: Delete a time away request
    question: Can I cancel a leave request?
  - id: listTimeAwayTypes
    intent: List time off types
    question: What kinds of leave are configured, like vacation or sick leave?
  - id: listTimeAwayPolicies
    intent: List time off policies
    question: What are the company's time off policies?
  - id: listTimeAwayAllocations
    intent: List time off allocations
    question: How much leave has each employee been allocated?
  phrasing_ops: 8
  slug: humaans-io-time-away-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Timesheet entries and submissions
  name: Humaans Timesheet API
  phrasing_intents:
  - id: listTimesheetEntries
    intent: List timesheet entries
    question: What hours have I logged on my timesheets?
  - id: createTimesheetEntry
    intent: Log hours on a timesheet
    question: How do I record hours worked on my timesheet?
  - id: listTimesheetSubmissions
    intent: List timesheet submissions
    question: Which timesheets have I submitted for approval?
  phrasing_ops: 3
  slug: humaans-io-timesheet-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Outbound HMAC-signed event subscriptions
  name: Humaans Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured on my Humaans account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I subscribe to events with a webhook?
  - id: getWebhook
    intent: Retrieve a webhook
    question: How do I look up one webhook by ID?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 5
  slug: humaans-io-webhooks-api
- baseURL: https://app.humaans.io/api
  baseurl_source: declared
  description: Work schedule patterns
  name: Humaans Working Patterns API
  phrasing_intents:
  - id: listWorkingPatterns
    intent: List working patterns
    question: What working patterns are configured for my company?
  phrasing_ops: 1
  slug: humaans-io-working-patterns-api
artifact_total: 60
collections:
- collection_type: open
  name: Humaans API
  slug: open-humaans-api
- collection_type: open
  name: Humaans Audit Events API
  slug: open-humaans-io-audit-events-api
- collection_type: open
  name: Humaans Audit Events Bank Accounts API
  slug: open-humaans-io-bank-accounts-api
- collection_type: open
  name: Humaans Audit Events Companies API
  slug: open-humaans-io-companies-api
- collection_type: open
  name: Humaans Audit Events Compensations API
  slug: open-humaans-io-compensations-api
- collection_type: open
  name: Humaans Audit Events Custom Fields API
  slug: open-humaans-io-custom-fields-api
- collection_type: open
  name: Humaans Audit Events Documents API
  slug: open-humaans-io-documents-api
- collection_type: open
  name: Humaans Audit Events Equipment API
  slug: open-humaans-io-equipment-api
- collection_type: open
  name: Humaans Audit Events Job Roles API
  slug: open-humaans-io-job-roles-api
- collection_type: open
  name: Humaans Audit Events Locations API
  slug: open-humaans-io-locations-api
- collection_type: open
  name: Humaans Audit Events People API
  slug: open-humaans-io-people-api
- collection_type: open
  name: Humaans Audit Events Performance API
  slug: open-humaans-io-performance-api
- collection_type: open
  name: Humaans Audit Events Time Away API
  slug: open-humaans-io-time-away-api
- collection_type: open
  name: Humaans Audit Events Timesheet API
  slug: open-humaans-io-timesheet-api
- collection_type: open
  name: Humaans Audit Events Webhooks API
  slug: open-humaans-io-webhooks-api
- collection_type: open
  name: Humaans Audit Events Working Patterns API
  slug: open-humaans-io-working-patterns-api
common:
- group: commercial
  href: https://artifacts.apis.io/humaans-io/plans/humaans-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humaans-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/humaans-io/capabilities/humaans-io-capability-edges.yml
  title: Humaans Business Capability Map
  type: CapabilityMap
  url: capabilities/humaans-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/humaans-io/agentic-access/humaans-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/humaans-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/humaans-io/security/humaans-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/humaans-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/humaans-io/security/humaans-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/humaans-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/humaans-io/security/humaans-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humaans-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/humaans-io/authentication/humaans-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humaans-io-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://humaans.io
- group: company
  title: Humaans Website
  type: Website
  url: https://humaans.io
- group: docs
  title: Humaans Help Center
  type: Documentation
  url: https://docs.humaans.io
- group: docs
  title: Humaans API Reference
  type: Documentation
  url: https://docs.humaans.io/api/
- group: start
  title: API Introduction
  type: GettingStarted
  url: https://docs.humaans.io/api/introduction
- group: start
  title: Humaans App
  type: Login
  url: https://app.humaans.io
- group: start
  title: Get Started
  type: Signup
  url: https://humaans.io/get-started
- group: commercial
  title: Pricing
  type: Pricing
  url: https://humaans.io/pricing
- group: build
  title: Integrations Directory
  type: Integrations
  url: https://humaans.io/integrations
- group: auth
  title: Security
  type: Security
  url: https://humaans.io/security
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://humaans.io/legal/privacy-policy
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://humaans.io/legal/terms-of-service
- group: docs
  title: Data Processing Agreement
  type: Documentation
  url: https://humaans.io/legal/dpa
- group: docs
  title: Sub-processors
  type: Documentation
  url: https://humaans.io/legal/sub-processors
- group: company
  title: Humaans Blog
  type: Blog
  url: https://humaans.io/blog
- group: other
  title: Customer Stories
  type: CaseStudies
  url: https://humaans.io/customers
- group: company
  title: About Humaans
  type: About
  url: https://humaans.io/about
- group: company
  title: Careers at Humaans
  type: Careers
  url: https://humaans.io/careers
- group: operate
  title: Contact
  type: Contact
  url: https://humaans.io/contact
- group: operate
  title: Humaans Support
  type: Support
  url: mailto:hi@humaans.io
- group: company
  title: Humaans on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/humaans
- group: company
  title: Humaans on X
  type: Twitter
  url: https://twitter.com/humaans_io
- group: build
  title: Humaans on GitHub
  type: GitHubOrganization
  url: https://github.com/humaans
- group: build
  title: figbird (Feathers data fetching for React)
  type: SDKs
  url: https://github.com/humaans/figbird
- group: build
  title: next-img (Next.js image plugin)
  type: SDKs
  url: https://github.com/humaans/next-img
- group: build
  title: react-machine (state machine hook)
  type: SDKs
  url: https://github.com/humaans/react-machine
- group: build
  title: react-space-router (Space router for React)
  type: SDKs
  url: https://github.com/humaans/react-space-router
- group: build
  title: workalendar (worldwide holidays/workdays toolkit)
  type: Tools
  url: https://github.com/humaans/workalendar
- group: other
  title: Humaans iOS App
  type: Application
  url: https://apps.apple.com/app/humaans/id1610537316
- group: other
  title: Humaans Android App
  type: Application
  url: https://play.google.com/store/apps/details?id=io.humaans
- group: other
  title: Humaans on G2
  type: Review
  url: https://www.g2.com/products/humaans/reviews
- group: other
  href: https://artifacts.apis.io/humaans-io/compliance/humaans-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/humaans-io-compliance.yml
created: '2026-05-25T00:00:00.000Z'
description: Humaans is a London-headquartered modern HRIS (Human Resources Information System) for fast-growing, distributed teams. The platform combines a best-in-class system of record — employee directory, documents, time off, timesheets, compensation, equipment, locations, custom fields and tables, performance reviews, and onboarding/offboarding workflows — with the Athena agentic AI platform and an AI Companion that automate administrative HR work. Humaans exposes a comprehensive REST API at app.humaans.io/api with Bearer token authentication, OAuth-style scopes, $limit/$skip pagination, rich filter operators, and HMAC SHA-256 signed webhooks. The API spans 70+ documented resource categories including People, Companies, Compensations, Bank Accounts, Documents, Time Away (entries, allocations, policies, types), Equipment, Job Roles, Locations, Custom Fields and Values, Performance, Timesheet entries and submissions, Webhooks, Audit Events, and Working Patterns. Humaans ships pre-built
  integrations across payroll, identity, compliance, finance, ATS, performance, benefits, learning, and automation, plus a Zapier connector and an Apideck HRIS unified-API binding. Trusted by global teams across 300+ locations and rated 4.8/5 on G2.
features:
- REST HRIS API with consistent resource-oriented URLs, JSON in / JSON out, and standard HTTP verbs and status codes
- Bearer token authentication with OAuth-style scopes (public:read, private:read, private:write, compensations:read/write, documents:read/write, webhooks:manage)
- Role-based access control (Owner, Admin, Finance, Tech, Manager, User) reflected in API access
- Pagination via $limit (default 100, max 250) and $skip
- Rich filtering operators ($in, $nin, $gt, $gte, $lt, $lte, $or) on most collections
- 70+ documented resource categories — People, Companies, Compensations, Bank Accounts, Documents, Document Folders, Document Types, Identity Documents
- Time Away — entries, allocations, types, policies, and accruals
- Equipment, Job Roles, Locations, Custom Fields, Custom Values, Working Patterns
- Performance — reviews, cycles, templates, ratings (mostly read)
- Timesheet entries and submissions with full CRUD
- HMAC SHA-256 signed webhooks with exponential backoff retry and auto-disable after 5 days of failures
- Read-only Audit Events stream for compliance and SIEM integration
- Pre-built integrations across Payroll (Remote, Oyster, Papaya Global, Symmetrical, Payap, PayCaptain, Salary), Identity (Okta, JumpCloud, Microsoft Entra ID, Google SSO, SAML), Compliance (Vanta, Drata, Secureframe), Finance (Carta, Pulley, Pleo, Spendesk, Moss, Ramp, Pave, Ravio, Figures, Ledgy, Mesh Payments, Cledara), ATS (Greenhouse, Lever, Workable, Ashby, Teamtailor, Gem, Pinpoint, Manatal), Performance (Lattice, CultureAmp, Leapsome, Workvivo, Eletive, Officevibe, Frankli, Appraisd), Calendar/Comms (Google Calendar, Slack), eSignature (Docusign, Contractbook), Benefits (Ben, Assembly, Bonusly, Goody, Kota, Happl, CakeDrop), Learning (Sana Labs, WorkRamp, Ethena), Automation (Zapier), People Analytics (ChartHop, Insightful)
- Native Apideck HRIS unified-API connector for Humaans
- Athena agentic AI platform plus AI Companion add-on for natural-language HR queries
- Workflow automation, onboarding/offboarding sequences, and dynamic databases (custom data tables)
- 300+ global locations supported with country-specific localisation
- iOS and Android mobile apps
- SOC 2, ISO 27001, and GDPR-aligned controls; Vanta/Drata/Secureframe automation integrations
- 99.9% uptime SLA on the Enterprise plan
finops:
- has_sources: true
  method: derived
  name: Humaans Finops
  primary_unit: ''
  service_category: ''
  slug: humaans-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/humaans-io.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.humaans.io over HTTP.
  name: Humaans MCP Server
  slug: humaans-io
modified: '2026-05-25'
name: Humaans
nav: Providers
network: true
overview: 'Humaans publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Audit Events API, Bank Accounts API, Companies API, and 12 more. Tagged areas include Human Resources, HRIS, People Operations, People Analytics, and Onboarding.


  The Humaans catalog on APIs.io includes 1 Spectral governance ruleset.


  Humaans'' developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: Humaans Plans Pricing
  plan_count: 3
  slug: humaans-io-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Humaans API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: humaans-io-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 18.8
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/humaans-io/humaans-io-2026-06-20T182927.png
security:
- kind: authentication
  name: Humaans Authentication
  slug: humaans-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Humaans Domain Security
  slug: humaans-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Humaans Vulnerability Disclosure
  slug: humaans-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Humaans Trust Center
  slug: humaans-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: humaans-io
tags:
- Human Resources
- HRIS
- People Operations
- People Analytics
- Onboarding
- Offboarding
- Performance Management
- Time Off
- Compensation
- Workflow Automation
- AI Companion
- AI Agents
- United Kingdom
- London
website: https://humaans.io
---
