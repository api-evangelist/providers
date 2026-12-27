---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://stellaconnect.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.medallia.com/ — a different registrable domain (stellaconnect.com -> medallia.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Stella Connect (Medallia Agent Connect) Agentic Access
  operation_count: 14
  slug: stellaconnect-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 3
apis:
- baseURL: https://api.stellaconnect.net
  baseurl_source: declared
  description: The Coaching API from Stella Connect (Medallia Agent Connect) — 1 operation(s) for coaching.
  name: Stella Connect (Medallia Agent Connect) Coaching API
  phrasing_intents:
  - id: getV2CoachingSessions
    intent: List 1:1 coaching sessions
    question: Which 1:1 coaching sessions have I had?
  phrasing_ops: 1
  slug: stellaconnect-coaching-api
- baseURL: https://api.stellaconnect.net
  baseurl_source: declared
  description: The Data API from Stella Connect (Medallia Agent Connect) — 1 operation(s) for data.
  name: Stella Connect (Medallia Agent Connect) Data API
  phrasing_intents:
  - id: getV2Data
    intent: List feedback interactions
    question: How do I get feedback interactions from the v2 data endpoint?
  phrasing_ops: 1
  slug: stellaconnect-data-api
- baseURL: https://api.stellaconnect.net
  baseurl_source: declared
  description: The Employees API from Stella Connect (Medallia Agent Connect) — 5 operation(s) for employees.
  name: Stella Connect (Medallia Agent Connect) Employees API
  phrasing_intents:
  - id: putV2EmployeesByIdActivate
    intent: Activate an employee
    question: How do I activate an employee who was deactivated?
  - id: getV2EmployeesById
    intent: Get an employee
    question: What role and team leader does a particular employee have?
  - id: putV2EmployeesById
    intent: Update an employee
    question: How do I change an employee's role or team leader?
  - id: getV2Employees
    intent: List employees
    question: Which employees are on a particular team leader?
  - id: postV2Employees
    intent: Create an employee
    question: How do I add a new employee to the team?
  - id: putV2EmployeesByIdDeactivate
    intent: Deactivate an employee
    question: How do I deactivate an employee?
  - id: postV2EmployeesInvite
    intent: Invite an employee
    question: How do I invite a new employee by email?
  phrasing_ops: 7
  slug: stellaconnect-employees-api
- baseURL: https://api.stellaconnect.net
  baseurl_source: declared
  description: The Qa API from Stella Connect (Medallia Agent Connect) — 3 operation(s) for qa.
  name: Stella Connect (Medallia Agent Connect) Qa API
  phrasing_intents:
  - id: getV2Qa
    intent: List QA reviews
    question: What QA reviews have been completed this week?
  - id: getV2QaAudits
    intent: List QA audits
    question: Which QA audits were completed last month?
  - id: getV2QaCalibrations
    intent: List QA calibrations
    question: What QA calibrations have been completed?
  phrasing_ops: 3
  slug: stellaconnect-qa-api
- baseURL: https://api.stellaconnect.net
  baseurl_source: declared
  description: The Recoveries API from Stella Connect (Medallia Agent Connect) — 1 operation(s) for recoveries.
  name: Stella Connect (Medallia Agent Connect) Recoveries API
  phrasing_intents:
  - id: postV1Recoveries
    intent: Request a service recovery for a customer interaction
    question: How do I open a service recovery request for a customer interaction?
  phrasing_ops: 1
  slug: stellaconnect-recoveries-api
- baseURL: https://api.stellaconnect.net
  baseurl_source: declared
  description: The Requests API from Stella Connect (Medallia Agent Connect) — 1 operation(s) for requests.
  name: Stella Connect (Medallia Agent Connect) Requests API
  phrasing_intents:
  - id: createRequest
    intent: Request feedback after an interaction
    question: How do I ask a customer for feedback after a support call?
  phrasing_ops: 1
  slug: stellaconnect-requests-api
artifact_total: 19
collections:
- collection_type: open
  name: Agent Connect Coaching API
  slug: open-stellaconnect-coaching-api
- collection_type: open
  name: Agent Connect Coaching Data API
  slug: open-stellaconnect-data-api
- collection_type: open
  name: Agent Connect Coaching Employees API
  slug: open-stellaconnect-employees-api
- collection_type: open
  name: Agent Connect Coaching Qa API
  slug: open-stellaconnect-qa-api
- collection_type: open
  name: Agent Connect Coaching Recoveries API
  slug: open-stellaconnect-recoveries-api
- collection_type: open
  name: Agent Connect Coaching Requests API
  slug: open-stellaconnect-requests-api
common:
- group: other
  href: https://artifacts.apis.io/stellaconnect/capabilities/stellaconnect-capability-edges.yml
  title: Stella Connect (Medallia Agent Connect) Business Capability Map
  type: CapabilityMap
  url: capabilities/stellaconnect-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stellaconnect/agentic-access/stellaconnect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stellaconnect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stellaconnect/security/stellaconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellaconnect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stellaconnect.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.medallia.com/en/agent-connect
- group: docs
  title: ''
  type: APIReference
  url: https://docs.medallia.com/en/agent-connect/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.medallia.com/en/agent-connect/api/requests/request-from-any-system
- group: auth
  href: https://artifacts.apis.io/stellaconnect/authentication/stellaconnect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stellaconnect-authentication.yml
- group: operate
  href: https://artifacts.apis.io/stellaconnect/rate-limits/stellaconnect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stellaconnect-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/stellaconnect/changelog/stellaconnect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stellaconnect-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://agentconnect.status.medallia.com
- group: design
  href: https://artifacts.apis.io/stellaconnect/lifecycle/stellaconnect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stellaconnect-lifecycle.yml
- group: operate
  title: ''
  type: Support
  url: https://docs.medallia.com/en/agent-connect/technical-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stellaservice
- group: start
  title: ''
  type: Login
  url: https://stellaconnect.net
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medallia.com/about/legal/terms/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medallia.com/legal/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://docs.medallia.com/en/agent-connect/security-policies-and-controls/policies-compliance-and-certification
- group: design
  href: https://artifacts.apis.io/stellaconnect/conformance/stellaconnect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stellaconnect-conformance.yml
- group: design
  href: https://artifacts.apis.io/stellaconnect/errors/stellaconnect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stellaconnect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stellaconnect/conventions/stellaconnect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stellaconnect-conventions.yml
- group: start
  href: https://artifacts.apis.io/stellaconnect/sandbox/stellaconnect-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stellaconnect-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/stellaconnect/well-known/stellaconnect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stellaconnect-well-known.yml
- group: agent
  href: https://artifacts.apis.io/stellaconnect/llms/stellaconnect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stellaconnect-llms.txt
- group: agent
  href: https://artifacts.apis.io/stellaconnect/mcp/stellaconnect-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stellaconnect-mcp.yml
- group: design
  href: https://artifacts.apis.io/stellaconnect/data-model/stellaconnect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stellaconnect-data-model.yml
- group: other
  href: https://artifacts.apis.io/stellaconnect/overlays/stellaconnect-requests-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stellaconnect-requests-overlay.yaml
- group: other
  href: https://artifacts.apis.io/stellaconnect/overlays/stellaconnect-data-return-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stellaconnect-data-return-overlay.yaml
- group: other
  href: https://artifacts.apis.io/stellaconnect/overlays/stellaconnect-user-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stellaconnect-user-management-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/stellaconnect/skills/stellaconnect-trigger-feedback-survey.md
  title: Trigger a customer feedback survey from any system
  type: AgentSkill
  url: skills/stellaconnect-trigger-feedback-survey.md
- group: agent
  href: https://artifacts.apis.io/stellaconnect/skills/stellaconnect-export-feedback-and-qa-data.md
  title: Incrementally export feedback, coaching, and QA data
  type: AgentSkill
  url: skills/stellaconnect-export-feedback-and-qa-data.md
created: '2026-07-17'
description: Stella Connect, built by StellaService and acquired by Medallia in 2020, is now Medallia Agent Connect — a customer service team platform that pairs real-time customer feedback with agent coaching, quality assurance (QA), and recognition for contact center front-line teams. The product still runs on stellaconnect.net, and its Agent Connect API at api.stellaconnect.net exposes a Requests API for triggering feedback and service recovery surveys from any CRM or helpdesk, a Data Return API for pulling feedback, coaching sessions, QA reviews, audits, and calibrations, and a User Management API for employee lifecycle operations, secured with API keys and HMAC-signed JWTs.
image: https://docs-assets.medallia.com/icons/medallia.svg
layout: provider
modified: '2026-07-21'
name: Stella Connect (Medallia Agent Connect)
nav: Providers
network: true
overview: 'Stella Connect (Medallia Agent Connect) publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Coaching API, Data API, Employees API, and 3 more. Tagged areas include Customer Service, Customer Feedback, Quality Assurance, Coaching, and Contact Center.


  The Stella Connect (Medallia Agent Connect) catalog on APIs.io includes 1 Spectral governance ruleset.


  Stella Connect (Medallia Agent Connect)''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, sandbox, and 24 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 5
  name: Stella Connect (Medallia Agent Connect) Rate Limits
  slug: stellaconnect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Stella Connect (Medallia Agent Connect) API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: stellaconnect-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.19
  coverage:
    artifact_dirs: 29
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 51.0
    developer_ergonomics: 20.3
    discoverability: 71.4
    operational_transparency: 61.9
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stellaconnect/stellaconnect-2026-08-17T082119.png
security:
- kind: authentication
  name: Stella Connect (Medallia Agent Connect) Authentication
  slug: stellaconnect-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Stella Connect (Medallia Agent Connect) Domain Security
  slug: stellaconnect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Incrementally export feedback, coaching, and QA data
  slug: stellaconnect-export-feedback-and-qa-data
  url: https://artifacts.apis.io/stellaconnect/skills/stellaconnect-export-feedback-and-qa-data.md
- name: Trigger a customer feedback survey from any system
  slug: stellaconnect-trigger-feedback-survey
  url: https://artifacts.apis.io/stellaconnect/skills/stellaconnect-trigger-feedback-survey.md
slug: stellaconnect
tags:
- Customer Service
- Customer Feedback
- Quality Assurance
- Coaching
- Contact Center
- Surveys
- Customer Experience
- Software-as-a-Service
website: https://stellaconnect.com
---
