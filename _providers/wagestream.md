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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Wagestream Agentic Access
  operation_count: 11
  slug: wagestream-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://publicapi.wagestream.io/pushapi-prod
  baseurl_source: declared
  description: Operations relating to absences
  name: Wagestream Absences API
  phrasing_intents:
  - id: post_absences
    intent: Record or update absences
    question: How do I record an employee's absence so they stop earning a balance?
  - id: get_absences
    intent: Check the status of an absence transaction
    question: Has my absence transaction been processed yet?
  phrasing_ops: 2
  slug: wagestream-absences-api
- baseURL: https://publicapi.wagestream.io/pushapi-prod
  baseurl_source: declared
  description: Operations relating to employees
  name: Wagestream Employees API
  phrasing_intents:
  - id: getEmployees
    intent: Check the status of an employee upsert
    question: Has my batch of employee records been processed yet?
  - id: postEmployees
    intent: Insert or update employees
    question: How do I load my employees into Wagestream?
  phrasing_ops: 2
  slug: wagestream-employees-api
- baseURL: https://publicapi.wagestream.io/pushapi-prod
  baseurl_source: declared
  description: Operations relating to enrolling employees in Wagestream
  name: Wagestream Enrollment API
  phrasing_intents:
  - id: getEnrollments
    intent: Check which employees have enrolled
    question: Which of my employees have enrolled with Wagestream?
  - id: post_enrollments
    intent: Complete an employee's enrollment
    question: How do I finish an employee's enrollment once they're approved?
  - id: postTestenrollments
    intent: Simulate enrollment for testing
    question: How do I test the enrollment flow without going live?
  phrasing_ops: 3
  slug: wagestream-enrollment-api
- baseURL: https://publicapi.wagestream.io/pushapi-prod
  baseurl_source: declared
  description: Operations relating to off-cycle payments
  name: Wagestream Off Cycle Payment API
  phrasing_intents:
  - id: post_offcycle_payment
    intent: Notify Wagestream of an off-cycle payment
    question: How do I tell Wagestream about an off-cycle payment for an employee?
  - id: get_expenses
    intent: Check an off-cycle payment submission
    question: Has Wagestream processed the off-cycle payment I submitted?
  phrasing_ops: 2
  slug: wagestream-off-cycle-payment-api
- baseURL: https://publicapi.wagestream.io/pushapi-prod
  baseurl_source: declared
  description: Operations relating to Shifts
  name: Wagestream Shifts API
  phrasing_intents:
  - id: get_shifts
    intent: Check the status of a shift insert
    question: Has my shift insert transaction finished?
  - id: post_shifts
    intent: Insert or update shifts
    question: How do I record shifts for variable-paid employees?
  phrasing_ops: 2
  slug: wagestream-shifts-api
artifact_total: 19
collections:
- collection_type: open
  name: Wagestream Integrations Absences API
  slug: open-wagestream-absences-api
- collection_type: open
  name: Wagestream Integrations Employees API
  slug: open-wagestream-employees-api
- collection_type: open
  name: Wagestream Integrations Enrollment API
  slug: open-wagestream-enrollment-api
- collection_type: open
  name: Wagestream Integrations Off Cycle Payment API
  slug: open-wagestream-off-cycle-payment-api
- collection_type: open
  name: Wagestream Integrations Shifts API
  slug: open-wagestream-shifts-api
common:
- group: other
  href: https://artifacts.apis.io/wagestream/capabilities/wagestream-capability-edges.yml
  title: Wagestream Business Capability Map
  type: CapabilityMap
  url: capabilities/wagestream-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wagestream/mcp/wagestream-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wagestream-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wagestream/authentication/wagestream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wagestream-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wagestream/security/wagestream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wagestream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stream.co/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://connect.stream.co/
- group: docs
  title: ''
  type: Documentation
  url: https://connect.stream.co/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://connect.stream.co/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://connect.stream.co/docs/overview-1
- group: operate
  title: ''
  type: Support
  url: https://help.stream.co/
- group: company
  title: ''
  type: Blog
  url: https://stream.co/en/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wagestream
- group: start
  title: ''
  type: SignUp
  url: https://stream.co/en/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://stream.co/en-us/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stream.co/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stream.co/en/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.stream.co/
- group: auth
  title: ''
  type: Compliance
  url: https://stream.co/en-us/stream-licenses-compliance
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stream.co/
- group: build
  title: ''
  type: Integrations
  url: https://stream.co/en/products/integrations
- group: agent
  href: https://artifacts.apis.io/wagestream/agentic-access/wagestream-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wagestream-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wagestream/conventions/wagestream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wagestream-conventions.yml
- group: design
  href: https://artifacts.apis.io/wagestream/conventions/wagestream-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wagestream-conventions.yml
- group: design
  href: https://artifacts.apis.io/wagestream/errors/wagestream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wagestream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wagestream/errors/wagestream-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/wagestream-error-codes.yml
- group: design
  href: https://artifacts.apis.io/wagestream/lifecycle/wagestream-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wagestream-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wagestream/conformance/wagestream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wagestream-conformance.yml
- group: design
  href: https://artifacts.apis.io/wagestream/data-model/wagestream-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wagestream-data-model.yml
- group: start
  href: https://artifacts.apis.io/wagestream/sandbox/wagestream-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wagestream-sandbox.yml
- group: other
  href: https://artifacts.apis.io/wagestream/overlays/wagestream-integrations-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wagestream-integrations-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wagestream/llms/wagestream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wagestream-llms.txt
- group: agent
  href: https://artifacts.apis.io/wagestream/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/wagestream/terms/wagestream-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wagestream-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wagestream/privacy/wagestream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wagestream-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wagestream/compliance/wagestream-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wagestream-compliance.yml
- group: other
  href: https://artifacts.apis.io/wagestream/eligibility/wagestream-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wagestream-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wagestream/data-license/wagestream-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wagestream-data-license.yml
created: '2026-08-05'
description: Wagestream — trading as Stream since its 2025 rebrand — is a UK-founded, B Corp certified workplace financial wellbeing platform that gives hourly and salaried employees earned wage access (flexible pay), shift and pay tracking, workplace savings, budgeting tools, salary-deducted workplace loans, benefits and state-benefit claim support, financial coaching and discounts, delivered as a mobile app funded by the employer rather than the worker. Employers connect their HR, workforce management and payroll systems to Stream through the Wagestream Integrations API — a small, batch-oriented REST push API over employees, shifts (time and attendance), absences, off-cycle payments and Stream-generated enrolment banking records — or via SFTP file feeds and browser upload into the employer administration portal. The API is API-key authenticated, asynchronous (every write returns a transaction id polled through a matching GET), and idempotent through an optional per-request nonce.
image: https://stream.co/api/media/file/Home_Hero_Left.webp
layout: provider
modified: '2026-08-05'
name: Wagestream
nav: Providers
network: true
overview: 'Wagestream publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Absences API, Employees API, Enrollment API, and 2 more. Tagged areas include Financial Wellbeing, Earned Wage Access, Fintech, Payroll, and Human Resources.


  The Wagestream catalog on APIs.io includes 1 Spectral governance ruleset.


  Wagestream''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 30 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Wagestream API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 3
  slug: wagestream-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 18.8
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.01
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/wagestream/wagestream-2026-08-17T082831.png
security:
- kind: authentication
  name: Wagestream Authentication
  slug: wagestream-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Wagestream Domain Security
  slug: wagestream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wagestream Trust Center
  slug: wagestream-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Send absences and off-cycle payments to Stream
  slug: wagestream-absences-and-off-cycle-payments
  url: https://artifacts.apis.io/wagestream/skills/wagestream-absences-and-off-cycle-payments.md
- name: Reconcile Stream enrolments back into payroll
  slug: wagestream-reconcile-enrolments
  url: https://artifacts.apis.io/wagestream/skills/wagestream-reconcile-enrolments.md
- name: Exercise the Stream enrolment flow in the sandbox
  slug: wagestream-sandbox-enrolment-test
  url: https://artifacts.apis.io/wagestream/skills/wagestream-sandbox-enrolment-test.md
- name: Sync employees and shifts into Stream (Wagestream)
  slug: wagestream-sync-employees-and-shifts
  url: https://artifacts.apis.io/wagestream/skills/wagestream-sync-employees-and-shifts.md
slug: wagestream
tags:
- Financial Wellbeing
- Earned Wage Access
- Fintech
- Payroll
- Human Resources
- Workforce Management
- Time and Attendance
- Employee Benefits
- Workplace Savings
- HR Integrations
- B Corp
- United Kingdom
website: https://stream.co/en
---
