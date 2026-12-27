---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 10
  name: PlanSource Agentic Access
  operation_count: 80
  slug: plansource-agentic-access
  summary_line: 80 operations · 44 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.plansource.com/admin/v2
  baseurl_source: declared
  description: Affordable Care Act data.
  name: PlanSource ACA API
  phrasing_intents:
  - id: getAcaOffers
    intent: List ACA offers changed since a time
    question: Which ACA offers were added, changed or deleted since a given time?
  - id: getAcaOffersSubscriberBySubscriberId
    intent: List an enrollee's ACA offers
    question: What ACA offers apply to a particular enrollee?
  - id: getAcaEnrollees
    intent: List ACA enrollees changed since a time
    question: Which enrollees were added, changed or deleted since a given time?
  - id: getAcaEnrolleesSubscriberBySubscriberId
    intent: List enrollees for one subscriber
    question: Which enrollees belong to a particular subscriber?
  phrasing_ops: 4
  slug: plansource-aca-api
- baseURL: https://api.plansource.com/admin/v2
  baseurl_source: declared
  description: Administrator Management
  name: PlanSource Administrators API
  phrasing_intents:
  - id: postAdministrator
    intent: Create an administrator
    question: How do I add a new administrator with roles and organizations?
  - id: getAdministratorById
    intent: Get an administrator
    question: What roles and organizations does a particular administrator have?
  - id: putAdministratorById
    intent: Update an administrator
    question: How do I change an administrator's roles or organizations?
  - id: putAdministratorByIdDisable
    intent: Disable an administrator account
    question: How do I disable an administrator's account?
  - id: getAdministrators
    intent: List administrators
    question: Who are all the administrators in the system?
  phrasing_ops: 5
  slug: plansource-administrators-api
- baseURL: https://api.plansource.com/admin/v2
  baseurl_source: declared
  description: Collections of objects.
  name: PlanSource Collections API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations I can access
    question: Which organizations does my API key have access to?
  phrasing_ops: 1
  slug: plansource-collections-api
- baseURL: https://api.plansource.com/admin/v2
  baseurl_source: declared
  description: Coverages, coverage lines, and dependent coverages.
  name: PlanSource Coverage API
  phrasing_intents:
  - id: postCoverage
    intent: Create a coverage record
    question: How do I add a new coverage record for a subscriber?
  - id: getCoverageMeta
    intent: Get coverage metadata
    question: What coverage levels and termination reasons are available?
  - id: getCoverageByCoverageId
    intent: Get a coverage record
    question: What plan and level does a given coverage record cover?
  - id: putCoverageByCoverageId
    intent: Update a coverage record
    question: How do I change the premium on an existing coverage record?
  - id: getCoverageSubscriberBySubscriberId
    intent: Get a subscriber's coverage history
    question: What coverage changes has a subscriber had over a date range?
  - id: putCoverageSubscriberBySubscriberIdTerminate
    intent: Terminate all coverages for a subscriber
    question: How do I end every coverage record for a subscriber at once?
  - id: putCoverageByCoverageIdTerminate
    intent: Terminate one coverage record
    question: How do I end a single coverage record?
  - id: postCoverageByCoverageIdLine
    intent: Add a stacked coverage line
    question: How do I add a stacked coverage line to an existing coverage record?
  phrasing_ops: 32
  slug: plansource-coverage-api
- baseURL: https://api.plansource.com/admin/v2
  baseurl_source: declared
  description: Subscribers, their dependents and beneficiaries.
  name: PlanSource Demographic API
  phrasing_intents:
  - id: postSubscriber
    intent: Create a subscriber
    question: How do I add a new employee subscriber to Plansource?
  - id: getSubscriberMeta
    intent: Get subscriber meta data
    question: What fields can I create or update for a subscriber?
  - id: getSubscriberById
    intent: Get a subscriber
    question: What are the details of a subscriber?
  - id: putSubscriberById
    intent: Update a subscriber
    question: How do I change an employee's address or phone number?
  - id: putSubscriberByIdTerminate
    intent: Terminate a subscriber
    question: How do I terminate an employee's subscriber record?
  - id: putSubscriberByIdRehire
    intent: Rehire a terminated subscriber
    question: How do I bring back an employee who was terminated?
  - id: postSubscriberBySubscriberIdDependent
    intent: Add a dependent to a subscriber
    question: How do I add a dependent to an employee's subscriber record?
  - id: getDependentMeta
    intent: Get dependent meta data
    question: What fields can I create or update for a dependent?
  phrasing_ops: 25
  slug: plansource-demographic-api
- baseURL: https://api.plansource.com/admin/v2
  baseurl_source: declared
  description: Evidence of Insurability Processing.
  name: PlanSource EOI API
  phrasing_intents:
  - id: getEoiSubscriberBySubscriberId
    intent: Get one employee's pending EOI data
    question: What EOI data is pending for a single employee?
  - id: getEoiSubscribers
    intent: List pending EOI data for all employees
    question: Which employees have pending EOI data?
  - id: putEoiDecisionBySubscriberId
    intent: Record EOI decisions for one employee
    question: How do I record an EOI decision for a single employee?
  - id: putEoiDecisions
    intent: Record EOI decisions for many employees
    question: Can I process EOI decisions for several employees at once?
  - id: putEoiFormCompletionBySubscriberId
    intent: Record EOI form completions for one employee
    question: How do I record which EOI forms an employee has completed?
  - id: putEoiFormCompletions
    intent: Record EOI form completions for many employees
    question: Can I record EOI form completions for several employees in one call?
  phrasing_ops: 6
  slug: plansource-eoi-api
- baseURL: https://api.plansource.com/admin/v2
  baseurl_source: declared
  description: Organization page content data.
  name: PlanSource Page Content API
  phrasing_intents:
  - id: getPageContent
    intent: Get a page's content blocks
    question: How do I pull the text and blocks shown on a benefits page?
  - id: putPageContent
    intent: Replace a page's content blocks
    question: How do I update the text on a benefits page?
  - id: getContentBlocks
    intent: List content blocks
    question: What content blocks are on a page?
  - id: putContentBlock
    intent: Replace a content block
    question: How do I edit one content block on a page?
  phrasing_ops: 4
  slug: plansource-page-content-api
- baseURL: https://api.plansource.com/admin/v2
  baseurl_source: declared
  description: Payroll coverages data.
  name: PlanSource Payroll API
  phrasing_intents:
  - id: getPayrollCoveragesSubscriberById
    intent: Get one employee's payroll coverage
    question: What coverage did a specific employee have on a given date?
  - id: getPayrollCoveragesSubscribers
    intent: List payroll coverage for all employees
    question: Which employees had coverage during a date range?
  phrasing_ops: 2
  slug: plansource-payroll-api
- baseURL: https://api.plansource.com/admin/v2
  baseurl_source: declared
  description: Security Functions
  name: PlanSource Security API
  phrasing_intents:
  - id: deleteUserSessions
    intent: Invalidate a user's sessions
    question: How do I force a user to log in again by invalidating their sessions?
  phrasing_ops: 1
  slug: plansource-security-api
artifact_total: 33
collections:
- collection_type: open
  name: Plansource Admin ACA API
  slug: open-plansource-aca-api
- collection_type: open
  name: Plansource Admin Administrators API
  slug: open-plansource-administrators-api
- collection_type: open
  name: Plansource Admin All API
  slug: open-plansource-all-api
- collection_type: open
  name: Plansource Admin Collections API
  slug: open-plansource-collections-api
- collection_type: open
  name: Plansource Admin Composites API
  slug: open-plansource-composites-api
- collection_type: open
  name: Plansource Admin Coverage API
  slug: open-plansource-coverage-api
- collection_type: open
  name: Plansource Admin Demographic API
  slug: open-plansource-demographic-api
- collection_type: open
  name: Plansource Admin EOI API
  slug: open-plansource-eoi-api
- collection_type: open
  name: Plansource Admin Page Content API
  slug: open-plansource-page-content-api
- collection_type: open
  name: Plansource Admin Payroll API
  slug: open-plansource-payroll-api
- collection_type: open
  name: Plansource Admin Processing API
  slug: open-plansource-processing-api
- collection_type: open
  name: Plansource Admin Resources API
  slug: open-plansource-resources-api
- collection_type: open
  name: Plansource Admin Security API
  slug: open-plansource-security-api
common:
- group: company
  title: ''
  type: Blog
  url: https://plansource.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://plansource.com/feed/
- group: other
  href: https://artifacts.apis.io/plansource/capabilities/plansource-capability-edges.yml
  title: PlanSource Business Capability Map
  type: CapabilityMap
  url: capabilities/plansource-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/plansource/overlays/plansource-admin-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plansource-admin-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://plansource.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.plansource.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.plansource.com/docs/plansource-administrative-api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.plansource.com/v2.0/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.plansource.com/docs/utilize-postman
- group: build
  title: ''
  type: Postman
  url: https://www.getpostman.com/collections/93f063e64815e4122102
- group: operate
  title: ''
  type: Support
  url: https://developer.plansource.com/docs/contact-support
- group: company
  title: ''
  type: Blog
  url: https://plansource.com/blog/
- group: start
  title: ''
  type: Login
  url: https://benefits.plansource.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plansource.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plansource.com/privacy/
- group: auth
  href: https://artifacts.apis.io/plansource/security/plansource-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plansource-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.plansource.com/
- group: agent
  href: https://artifacts.apis.io/plansource/llms/plansource-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plansource-llms.txt
- group: agent
  href: https://artifacts.apis.io/plansource/well-known/plansource-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plansource-well-known.yml
- group: agent
  href: https://artifacts.apis.io/plansource/mcp/plansource-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plansource-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plansource/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/plansource/security/plansource-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plansource-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/plansource/authentication/plansource-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plansource-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plansource/scopes/plansource-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plansource-scopes.yml
- group: design
  href: https://artifacts.apis.io/plansource/conformance/plansource-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plansource-conformance.yml
- group: design
  href: https://artifacts.apis.io/plansource/lifecycle/plansource-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plansource-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/plansource/sandbox/plansource-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/plansource-sandbox.yml
- group: design
  href: https://artifacts.apis.io/plansource/conventions/plansource-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plansource-conventions.yml
- group: design
  href: https://artifacts.apis.io/plansource/errors/plansource-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plansource-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plansource/data-model/plansource-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plansource-data-model.yml
- group: build
  href: https://artifacts.apis.io/plansource/examples/plansource-examples.yml
  title: ''
  type: Examples
  url: examples/plansource-examples.yml
- group: agent
  href: https://artifacts.apis.io/plansource/agentic-access/plansource-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plansource-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plansource/terms/plansource-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plansource-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plansource/privacy/plansource-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plansource-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plansource/eligibility/plansource-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plansource-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plansource/ai-preferences/plansource-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plansource-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plansource/data-license/plansource-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plansource-data-license.yml
created: '2026-08-06'
description: PlanSource is a benefits administration and employee-benefits engagement platform used by employers, brokers, carriers and HR/payroll partners to run enrollment, eligibility, billing and benefits communication. Its public developer surface is the PlanSource Benefits Administration API (Admin API v2), a RESTful HTTPS API of 80 operations across 62 paths covering employee (subscriber) demographics, dependents, beneficiaries, coverages and stacked coverage lines, payroll deductions with lookup codes and pre-tax/post-tax/employer/imputed amounts, Evidence of Insurability decisions and form completions, ACA offer and enrollee reporting data, administrator accounts, and organization portal page content. It is designed to replace fixed-schedule EDI files with near real-time sync between an HCM/payroll system of record and PlanSource. Authentication is OAuth 2.0 client credentials (scope admin_api_v2) or a legacy AuthenticationString + Signature header pair, with OpenID Connect and
  SAML 2.0 available for end-user single sign-on. The API is documented on a ReadMe developer portal that publishes llms.txt, an agent-skills manifest and an OAuth-gated MCP server, and PlanSource maintains a SafeBase trust center listing SOC 2 Type 2, ISO/IEC 27001:2022, HIPAA, CCPA and 23 NYCRR 500.
image: https://plansource.com/wp-content/uploads/2026/01/ps_social-share-img.webp
layout: provider
mcp_servers:
- description: Remote MCP server at developer.plansource.com over HTTP.
  name: PlanSource MCP Server
  slug: plansource-developer-docs
modified: '2026-10-06'
name: PlanSource
nav: Providers
network: true
overview: 'PlanSource publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including ACA API, Administrators API, Collections API, and 6 more. Tagged areas include Employee Benefits, Benefits Administration, Insurance, Human Resources, and Payroll.


  The PlanSource catalog on APIs.io includes 1 Spectral governance ruleset.


  PlanSource''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, sandbox, and 30 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: PlanSource API Rules
  rule_count: 69
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 13
  slug: plansource-rules
scopes:
- name: PlanSource Scopes
  scope_count: 8
  slug: plansource-scopes
  summary_line: 8 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.9
      facet: regulatory
      mean: 16.6
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.43
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 62.3
    developer_ergonomics: 56.4
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/plansource/plansource-2026-08-17T081304.png
security:
- kind: authentication
  name: PlanSource Authentication
  slug: plansource-authentication
  summary_line: oauth2/apiKey/openIdConnect/saml2 · 5 schemes
- kind: domain-security
  name: PlanSource Domain Security
  slug: plansource-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PlanSource Trust Center
  slug: plansource-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, HIPAA, CCPA, 23 NYCRR 500
skill_count: 4
skills:
- name: Create, stack, and terminate benefit coverages
  slug: plansource-manage-coverages
  url: https://artifacts.apis.io/plansource/skills/plansource-manage-coverages.md
- name: Return carrier EOI decisions to PlanSource
  slug: plansource-process-eoi-decisions
  url: https://artifacts.apis.io/plansource/skills/plansource-process-eoi-decisions.md
- name: Pull payroll deductions back into the payroll system
  slug: plansource-pull-payroll-deductions
  url: https://artifacts.apis.io/plansource/skills/plansource-pull-payroll-deductions.md
- name: Sync employee demographics from an HCM into PlanSource
  slug: plansource-sync-employee-demographics
  url: https://artifacts.apis.io/plansource/skills/plansource-sync-employee-demographics.md
slug: plansource
tags:
- Employee Benefits
- Benefits Administration
- Insurance
- Human Resources
- Payroll
- Health Insurance
- Enrollment
- HR Technology
- Evidence of Insurability
- ACA Reporting
- Eligibility
- SSO
- Identity Federation
website: https://plansource.com/
---
