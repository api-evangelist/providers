---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans/blue-prism-plans-pricing.yml
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 31.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Also called the Timeline API. Lets third-party clients upload data to Process Intelligence projects, drive program modules without the UI, and retrieve processed results such as timeline statistics an
  name: Process Intelligence API
  slug: process-intelligence
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Calendars API from Blue Prism — 8 operation(s) for calendars.
  name: Blue Prism Calendars API
  phrasing_intents:
  - id: getCalendars
    intent: List calendars
    question: Which calendars are configured in Blue Prism?
  - id: postApiV7Calendars
    intent: Create a calendar
    question: How do I create a new calendar?
  - id: getApiV7CalendarsByCalendarId
    intent: Get a calendar
    question: What are the details of one calendar?
  - id: deleteApiV7CalendarsByCalendarId
    intent: Delete a calendar
    question: How do I delete a calendar?
  - id: updateCalendar
    intent: Update a calendar
    question: Can I change the working week of an existing calendar?
  - id: postApiV7CalendarsByCalendarIdClones
    intent: Clone a calendar
    question: How do I copy a calendar to a new one?
  - id: getApiV7CalendarsByCalendarIdOtherHolidays
    intent: List a calendar's other holidays
    question: What other holidays are set on a calendar?
  - id: deleteApiV7CalendarsByCalendarIdOtherHolidaysBatch
    intent: Remove other holidays from a calendar
    question: How do I remove several other holidays from a calendar?
  phrasing_ops: 12
  slug: blue-prism-calendars-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Dashboards API from Blue Prism — 5 operation(s) for dashboards.
  name: Blue Prism Dashboards API
  phrasing_intents:
  - id: getWorkQueueData
    intent: Get aggregate work queue data
    question: How busy are the work queues right now?
  - id: getResourceUtilization
    intent: Get runtime resource utilization
    question: What is the utilization of my runtime resources today?
  - id: getResourceSummaryUtilizationByDate
    intent: Get resource utilization summary by date
    question: What was the average resource utilization over a date range?
  - id: getApiV7DashboardsLicensesEntitlement
    intent: Get aggregated license entitlement data
    question: How many licenses do we have entitlement to?
  - id: getLicenseLimits
    intent: Get current license limits and usage
    question: What are our current license limits and how much are we using?
  phrasing_ops: 5
  slug: blue-prism-dashboards-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Encryption Schemes API from Blue Prism — 1 operation(s) for encryption schemes.
  name: Blue Prism Encryption Schemes API
  phrasing_intents:
  - id: getEncryptionSchemes
    intent: List encryption schemes
    question: Which encryption schemes are configured in my environment?
  phrasing_ops: 1
  slug: blue-prism-encryption-schemes-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Environment Variables API from Blue Prism — 3 operation(s) for environment variables.
  name: Blue Prism Environment Variables API
  phrasing_intents:
  - id: getEnvironmentVariables
    intent: List environment variables
    question: Which environment variables are defined in Blue Prism?
  - id: createEnvironmentVariable
    intent: Create an environment variable
    question: How do I add a new environment variable?
  - id: getEnvironmentVariableReferences
    intent: List where an environment variable is used
    question: Which processes use a given environment variable?
  - id: deleteEnvironmentVariable
    intent: Delete an environment variable
    question: How do I remove an environment variable?
  - id: updateEnvironmentVariable
    intent: Update an environment variable
    question: How do I change the value of an existing environment variable?
  phrasing_ops: 5
  slug: blue-prism-environment-variables-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Health API from Blue Prism — 1 operation(s) for health.
  name: Blue Prism Health API
  phrasing_intents:
  - id: getApiV7Health
    intent: Check the API health endpoint
    question: Is the Blue Prism API up and responding?
  phrasing_ops: 1
  slug: blue-prism-health-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Licenses API from Blue Prism — 2 operation(s) for licenses.
  name: Blue Prism Licenses API
  phrasing_intents:
  - id: getLicenses
    intent: List licenses
    question: Which licenses are currently active in my Blue Prism tenant?
  - id: createLicense
    intent: Add a license
    question: How do I add a new license to my tenant?
  - id: deleteLicense
    intent: Delete a license
    question: How do I remove a license I no longer need?
  phrasing_ops: 3
  slug: blue-prism-licenses-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Pools API from Blue Prism — 1 operation(s) for pools.
  name: Blue Prism Pools API
  phrasing_intents:
  - id: getResourcePools
    intent: List resource pools
    question: What resource pools are available in Blue Prism?
  phrasing_ops: 1
  slug: blue-prism-pools-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Processes API from Blue Prism — 2 operation(s) for processes.
  name: Blue Prism Processes API
  phrasing_intents:
  - id: GetProcesses
    intent: List processes in the environment
    question: Which processes are defined in my Blue Prism environment?
  - id: getAllProcessGroupItems
    intent: List processes and process groups in the tree
    question: What processes and process groups sit under a given process group?
  phrasing_ops: 2
  slug: blue-prism-processes-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Resources API from Blue Prism — 2 operation(s) for resources.
  name: Blue Prism Resources API
  phrasing_intents:
  - id: getResources
    intent: List resources in the environment
    question: Which resources are available in my Blue Prism environment?
  - id: updateResource
    intent: Retire or unretire a resource
    question: How do I retire a resource so it stops accepting new sessions?
  phrasing_ops: 2
  slug: blue-prism-resources-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The ScheduleLogs API from Blue Prism — 2 operation(s) for schedulelogs.
  name: Blue Prism Schedule Logs API
  phrasing_intents:
  - id: getScheduleLogs
    intent: List logs for all schedules
    question: How do I see the execution logs of every schedule?
  - id: getScheduleLogsById
    intent: List logs for one schedule
    question: What ran in a particular schedule's past runs?
  phrasing_ops: 2
  slug: blue-prism-schedulelogs-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Schedules API from Blue Prism — 14 operation(s) for schedules.
  name: Blue Prism Schedules API
  phrasing_intents:
  - id: getSchedules
    intent: List scheduled tasks
    question: Which tasks are scheduled to run in my environment?
  - id: createSchedule
    intent: Create a scheduled task
    question: How do I schedule a task to run every hour?
  - id: getSchedule
    intent: Get a scheduled task
    question: What interval and time zone does a given schedule use?
  - id: updateSchedule
    intent: Update a scheduled task
    question: Can I change the start date of an existing schedule?
  - id: deleteSchedule
    intent: Delete a scheduled task
    question: How do I delete a scheduled task?
  - id: CloneSchedule
    intent: Clone a scheduled task
    question: Can I copy an existing schedule to a new one?
  - id: startSchedule
    intent: Run a schedule immediately
    question: Can I make a schedule run right now instead of waiting for its next run?
  - id: stopSchedule
    intent: Stop a running schedule
    question: How do I halt a schedule that is currently running?
  phrasing_ops: 23
  slug: blue-prism-schedules-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Sessions API from Blue Prism — 6 operation(s) for sessions.
  name: Blue Prism Sessions API
  phrasing_intents:
  - id: GetSessions
    intent: List running sessions
    question: Which sessions are running on a given resource right now?
  - id: createSession
    intent: Start a session on a resource and process
    question: How do I start a new session on a resource for a process?
  - id: getSession
    intent: Get a session's details
    question: What are the details of a session I started?
  - id: deleteSession
    intent: Delete a pending session
    question: Can I cancel a session that hasn't started yet?
  - id: updateSession
    intent: Change a session's status
    question: Can I change the status of a session?
  - id: getSessionStartUpParameters
    intent: Get a session's start-up parameters
    question: What start-up parameters were passed to a session?
  - id: updateSessionStartupParameters
    intent: Update a session's start-up parameters
    question: Can I change the start-up parameters of a session?
  - id: getSessionLogs
    intent: Get full logs for a session
    question: Where can I see the full log output of a session?
  phrasing_ops: 10
  slug: blue-prism-sessions-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Subscriptions API from Blue Prism — 1 operation(s) for subscriptions.
  name: Blue Prism Subscriptions API
  phrasing_intents:
  - id: updatesubscription
    intent: Update a subscription
    question: How do I change the plan or settings of an existing subscription?
  phrasing_ops: 1
  slug: blue-prism-subscriptions-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The User API from Blue Prism — 1 operation(s) for user.
  name: Blue Prism User API
  phrasing_intents:
  - id: getPermissionsForUser
    intent: List my permissions
    question: Which permissions does the user I'm signed in as have?
  phrasing_ops: 1
  slug: blue-prism-user-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Work Queue Groups API from Blue Prism — 5 operation(s) for work queue groups.
  name: Blue Prism Work Queue Groups API
  phrasing_intents:
  - id: getWorkQueueGroup
    intent: Get a work queue group
    question: How do I see the details of a work queue group?
  - id: updateWorkQueueGroup
    intent: Update a work queue group
    question: How do I rename a work queue group?
  - id: createWorkQueueGroup
    intent: Create a work queue group
    question: How do I create a new work queue group?
  - id: deleteWorkQueueGroup
    intent: Delete a work queue group
    question: How do I delete a work queue group?
  - id: getWorkQueuesInGroup
    intent: List work queues in a group
    question: Which work queues belong to a given work queue group?
  - id: getChildGroupsInWorkQueueGroup
    intent: List child groups of a work queue group
    question: What child groups sit under a work queue group?
  phrasing_ops: 6
  slug: blue-prism-work-queue-groups-api
- baseURL: https://{address}/api/v7
  baseurl_source: declared
  description: The Work Queues API from Blue Prism — 12 operation(s) for work queues.
  name: Blue Prism Work Queues API
  phrasing_intents:
  - id: getWorkqueues
    intent: List work queues
    question: Which work queues exist in my environment?
  - id: createWorkQueue
    intent: Create a work queue
    question: How do I create a new work queue?
  - id: getWorkqueuesLight
    intent: List work queues with light fields
    question: Can I get a quick list of work queues with just basic fields?
  - id: getWorkQueueConfiguration
    intent: List work queue configurations
    question: What work queue configurations are available?
  - id: getWorkQueue
    intent: Get a work queue's details
    question: What are the details of a specific work queue?
  - id: updateWorkQueue
    intent: Change settings of a work queue
    question: Can I rename a work queue or change its settings?
  - id: deleteWorkQueue
    intent: Delete a work queue
    question: How do I delete a work queue?
  - id: getWorkQueueReferences
    intent: List references to a work queue
    question: Which processes and resources reference a given work queue?
  phrasing_ops: 18
  slug: blue-prism-work-queues-api
- baseURL: https://{your.instance}/open-api/1.0
  baseurl_source: declared
  description: The Timezones API from Blue Prism — 1 operation(s) for timezones.
  name: Blue Prism Timezones API
  phrasing_intents:
  - id: getTimezones
    intent: List time zones
    question: Which time zones can I set on a resource?
  phrasing_ops: 1
  slug: blue-prism-timezones-api
artifact_total: 31
asyncapis:
- description: ''
  name: Blue Prism Webhooks
  slug: blue-prism-webhooks
common:
- group: other
  href: https://artifacts.apis.io/blue-prism/capabilities/blue-prism-capability-edges.yml
  title: Blue Prism Business Capability Map
  type: CapabilityMap
  url: capabilities/blue-prism-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.blueprism.com
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.blueprism.com/en-us/home.htm
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.blueprism.com/bp-7-5/en-us/bp-api/api-spec-home.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.blueprism.com/bp-7-5/en-us/Guides/bp-api/api-introduction.htm
- group: operate
  title: ''
  type: Support
  url: https://www.blueprism.com/contact/
- group: operate
  title: ''
  type: Community
  url: https://community.blueprism.com/
- group: company
  title: ''
  type: Blog
  url: https://www.blueprism.com/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blue-prism
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blue-prism-limited
- group: start
  title: ''
  type: Login
  url: https://portal.blueprism.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blueprism.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blueprism.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://www.blueprism.com/partners/find-a-partner/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blueprism.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://documentation.blueprism.com/bp-7-5/en-us/release-notes/rn-home.htm
- group: operate
  href: https://artifacts.apis.io/blue-prism/changelog/blue-prism-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blue-prism-changelog.yml
- group: agent
  href: https://artifacts.apis.io/blue-prism/llms/blue-prism-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blue-prism-llms.txt
- group: agent
  href: https://artifacts.apis.io/blue-prism/well-known/blue-prism-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blue-prism-well-known.yml
- group: auth
  href: https://artifacts.apis.io/blue-prism/well-known/blue-prism-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blue-prism-security.txt
- group: auth
  href: https://artifacts.apis.io/blue-prism/security/blue-prism-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blue-prism-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blue-prism/security/blue-prism-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blue-prism-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blue-prism/security/blue-prism-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blue-prism-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blue-prism/security/blue-prism-trust-center.yml
  title: ''
  type: Compliance
  url: security/blue-prism-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blue-prism/security/blue-prism-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-prism-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blue-prism/authentication/blue-prism-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blue-prism-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blue-prism/scopes/blue-prism-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blue-prism-scopes.yml
- group: design
  href: https://artifacts.apis.io/blue-prism/conventions/blue-prism-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blue-prism-conventions.yml
- group: design
  href: https://artifacts.apis.io/blue-prism/errors/blue-prism-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blue-prism-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blue-prism/data-model/blue-prism-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blue-prism-data-model.yml
- group: design
  href: https://artifacts.apis.io/blue-prism/lifecycle/blue-prism-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blue-prism-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blue-prism/conformance/blue-prism-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blue-prism-conformance.yml
- group: design
  href: https://artifacts.apis.io/blue-prism/asyncapi/blue-prism-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blue-prism-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/blue-prism/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/blue-prism/overlays/blue-prism-enterprise-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blue-prism-enterprise-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/blue-prism/packages/blue-prism-packages.yml
  title: ''
  type: Packages
  url: packages/blue-prism-packages.yml
- group: build
  href: https://artifacts.apis.io/blue-prism/cli/blue-prism-cli.yml
  title: ''
  type: CLI
  url: cli/blue-prism-cli.yml
- group: commercial
  href: https://artifacts.apis.io/blue-prism/plans/blue-prism-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blue-prism-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blue-prism/rate-limits/blue-prism-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blue-prism-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blue-prism/finops/blue-prism-finops.yml
  title: ''
  type: FinOps
  url: finops/blue-prism-finops.yml
- group: commercial
  href: https://artifacts.apis.io/blue-prism/terms/blue-prism-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blue-prism-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blue-prism/privacy/blue-prism-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blue-prism-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blue-prism/compliance/blue-prism-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blue-prism-compliance.yml
- group: other
  href: https://artifacts.apis.io/blue-prism/eligibility/blue-prism-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blue-prism-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blue-prism/ai-preferences/blue-prism-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blue-prism-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blue-prism/data-license/blue-prism-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blue-prism-data-license.yml
created: '2026-03-27'
description: SS&C Blue Prism is an enterprise intelligent-automation vendor whose platform combines robotic process automation, business process management and agentic AI. Its products — Blue Prism Enterprise, Blue Prism Cloud, WorkHQ, Chorus, AI Gateway, Decipher IDP and Process Intelligence — coordinate people, AI agents, digital workers and APIs across regulated, mission-critical workflows. Blue Prism Enterprise publishes a REST contract, the Blue Prism API, covering work queues, sessions, schedules, calendars, processes, runtime resources, licensing and webhook subscriptions. The company was acquired by SS&C Technologies in 2022.
finops:
- has_sources: true
  method: derived
  name: Blue Prism Finops
  primary_unit: ''
  service_category: ''
  slug: blue-prism-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blue-prism.png
layout: provider
modified: '2026-08-29'
name: Blue Prism
nav: Providers
network: true
overview: 'Blue Prism publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Calendars API, Dashboards API, Encryption Schemes API, and 15 more. Tagged areas include AI Automation, RPA, Intelligent Automation, Business Process Management, and Process Orchestration.


  The Blue Prism catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Blue Prism''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 39 more developer resources.'
plans:
- name: Blue Prism Plans Pricing
  plan_count: 0
  slug: blue-prism-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Blue Prism Rate Limits
  slug: blue-prism-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Blue Prism API Rules
  rule_count: 56
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 15
  slug: blue-prism-rules
scopes:
- name: Blue Prism Scopes
  scope_count: 2
  slug: blue-prism-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.25
  coverage:
    artifact_dirs: 41
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 56.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blue-prism/blue-prism-2026-06-20T173529.png
security:
- kind: authentication
  name: Blue Prism Authentication
  slug: blue-prism-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Blue Prism Domain Security
  slug: blue-prism-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Blue Prism Vulnerability Disclosure
  slug: blue-prism-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Blue Prism Trust Center
  slug: blue-prism-trust-center
  summary_line: ISO/IEC 27001, Cyber Essentials
skill_count: 3
skills:
- name: blue-prism-run-a-process-and-read-its-logs
  slug: blue-prism-run-a-process-and-read-its-logs
  url: https://artifacts.apis.io/blue-prism/skills/blue-prism-run-a-process-and-read-its-logs.md
- name: blue-prism-schedule-automation-against-a-calendar
  slug: blue-prism-schedule-automation-against-a-calendar
  url: https://artifacts.apis.io/blue-prism/skills/blue-prism-schedule-automation-against-a-calendar.md
- name: blue-prism-submit-work-and-await-completion
  slug: blue-prism-submit-work-and-await-completion
  url: https://artifacts.apis.io/blue-prism/skills/blue-prism-submit-work-and-await-completion.md
slug: blue-prism
tags:
- AI Automation
- RPA
- Intelligent Automation
- Business Process Management
- Process Orchestration
- AI Agents
- Workflow Automation
- Enterprise Software
website: https://www.blueprism.com
---
