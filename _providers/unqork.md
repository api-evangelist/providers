---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: negotiable
    cli: na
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 2
  name: Unqork Agentic Access
  operation_count: 94
  slug: unqork-agentic-access
  summary_line: 94 operations · 55 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: 'An application is the parent of a group of one or more elements. An application can be of either ''Module'' (type is `form` in DB) or ''Workflow'' type. ''Module'' type application cannot have workflow but '
  name: Unqork Applications API
  phrasing_intents:
  - id: isInApplication
    intent: Check whether a resource is in an application
    question: Is a given module or workflow in an application?
  - id: applicationsComponentsExport
    intent: Export an application's components as CSV
    question: Can I download the components of an application as a CSV file?
  - id: applicationsSubmissionDataModel
    intent: Get an application's submission data model
    question: What submission data model does an application use?
  - id: applicationsDependencies
    intent: Get an application's module dependency tree
    question: Which modules depend on each other in an application?
  - id: applicationsDataModelsDependencies
    intent: Get an application's data model dependencies
    question: What data models does an application depend on?
  - id: applicationModules
    intent: List the modules in an application
    question: Which modules are tied to an application?
  - id: applicationsUniqueName
    intent: Check whether an application name is unique
    question: Is a given application name already taken?
  - id: applicationsWorkspace
    intent: Get the workspace containing an application
    question: Which workspace contains a given application?
  phrasing_ops: 15
  slug: unqork-applications-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Authentication API from Unqork — 1 operation(s) for authentication.
  name: Unqork Authentication API
  phrasing_intents:
  - id: generateReferString
    intent: Generate an encrypted refer string for login
    question: How do I generate a refer string to send a user to an Unqork resource?
  phrasing_ops: 1
  slug: unqork-authentication-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Credentials API from Unqork — 3 operation(s) for credentials.
  name: Unqork Credentials API
  phrasing_intents:
  - id: credentialsGetAll
    intent: List client credentials
    question: Which client credentials are set up in my Unqork environment?
  - id: credentialsCreate
    intent: Create a client credential
    question: How do I register a new client ID and secret for an application?
  - id: credentialsUpdate
    intent: Update a client credential
    question: Can I rotate the client secret on an existing credential?
  - id: credentialsDeleteById
    intent: Delete a client credential
    question: How do I permanently remove a client credential?
  - id: credentialsRevoke
    intent: Revoke a client credential
    question: How do I revoke a client credential so it can no longer be used?
  phrasing_ops: 5
  slug: unqork-credentials-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Data Collections API from Unqork — 2 operation(s) for data collections.
  name: Unqork Data Collections API
  phrasing_intents:
  - id: getDataCollectionList
    intent: List data collections a module can access
    question: Which data collections can a module read?
  - id: importDataCollection
    intent: Import a CSV into a data collection
    question: How do I load a CSV file into a data collection?
  phrasing_ops: 2
  slug: unqork-data-collections-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Data Model Records API from Unqork — 1 operation(s) for data model records.
  name: Unqork Data Model Records API
  phrasing_intents:
  - id: postModelsValidateFromSchema
    intent: Validate data against a JSON schema
    question: How do I check that my data matches a JSON schema before saving it?
  phrasing_ops: 1
  slug: unqork-data-model-records-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Global Variables API from Unqork — 2 operation(s) for global variables.
  name: Unqork Global Variables API
  phrasing_intents:
  - id: promoteGlobalVariables
    intent: List global variables
    question: Which global variables are set in my Unqork environment?
  - id: createGlobalVariable
    intent: Create a global variable
    question: How do I add a new global variable with a value?
  - id: getGlobalVariable
    intent: Get a global variable
    question: What value is stored in a specific global variable?
  - id: updateGlobalVariable
    intent: Update a global variable
    question: Can I change the value of an existing global variable?
  - id: deleteGlobalVariable
    intent: Delete a global variable
    question: How do I remove a global variable from the environment?
  phrasing_ops: 5
  slug: unqork-global-variables-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The following endpoints are available to "Administrator" users only.
  name: Unqork Groups API
  phrasing_intents:
  - id: getGroups
    intent: List user groups
    question: Which user groups exist in my environment?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: getGroup
    intent: Get a user group
    question: What type is a particular user group?
  - id: updateGroup
    intent: Update a user group
    question: Can I rename an existing user group?
  - id: deleteGroup
    intent: Delete a user group
    question: Are deleted user groups recoverable?
  phrasing_ops: 5
  slug: unqork-groups-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Logs API from Unqork — 1 operation(s) for logs.
  name: Unqork Logs API
  phrasing_intents:
  - id: listAuditLogs
    intent: Get audit logs for a time period
    question: Who changed what in my environment and when?
  phrasing_ops: 1
  slug: unqork-logs-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Modules API from Unqork — 5 operation(s) for modules.
  name: Unqork Modules API
  phrasing_intents:
  - id: getModules
    intent: List modules in an application
    question: Which modules are defined in my Unqork application?
  - id: getModule
    intent: Get a module by ID
    question: What are the details of one specific module?
  - id: restoreDeletedModule
    intent: Restore a soft-deleted module
    question: How do I bring back a module I deleted by mistake?
  - id: executeModule
    intent: Run a module's rules and validations
    question: How do I run a module's validations on a submission?
  - id: apiProxySSEGet
    intent: Call a server-side execute module over HTTPS via GET
    question: Can I call a server-side execute module over HTTPS with a GET request?
  - id: apiProxySSEPost
    intent: Call a server-side execute module over HTTPS via POST
    question: Can I create a submission through a server-side execute module's HTTPS endpoint with POST?
  - id: apiProxySSEPut
    intent: Call a server-side execute module over HTTPS via PUT
    question: Can I update a submission through a server-side execute module's HTTPS endpoint with PUT?
  - id: apiProxySSEPatch
    intent: Call a server-side execute module over HTTPS via PATCH
    question: Can I partially update a submission through a server-side execute module's HTTPS endpoint with PATCH?
  phrasing_ops: 9
  slug: unqork-modules-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The following endpoints are available to "Administrator" users and users with the "Promote" permission for the resource.
  name: Unqork Promotions API
  phrasing_intents:
  - id: getPromotionHosts
    intent: List environments authorized for promotion
    question: Which environments can I promote modules to?
  - id: promoteModule
    intent: Promote a module to an environment
    question: How do I promote a single module to QA?
  - id: promoteDataCollection
    intent: Promote a reference data collection
    question: How do I promote reference data to production?
  - id: promoteApplicationByItems
    intent: Promote an application's items
    question: How do I promote selected modules and workflows of an application?
  - id: promoteStyle
    intent: Promote a style
    question: How do I promote a style to production?
  - id: promoteGroups
    intent: Promote groups to an environment
    question: How do I promote specific groups to an environment?
  - id: promoteRoles
    intent: Promote all roles to an environment
    question: How do I promote every role to a level?
  phrasing_ops: 7
  slug: unqork-promotions-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Query API from Unqork — 1 operation(s) for query.
  name: Unqork Query API
  phrasing_intents:
  - id: postSearchConfigsByQueryIdExecute
    intent: Execute a saved search query
    question: How do I run a saved search query and return its records?
  phrasing_ops: 1
  slug: unqork-query-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Revisions API from Unqork — 4 operation(s) for revisions.
  name: Unqork Revisions API
  phrasing_intents:
  - id: getModuleSubmissionRevisions
    intent: List a module submission's revisions
    question: What changes were made to a module submission over time?
  - id: getModuleSubmissionRevision
    intent: Get one module submission revision
    question: How do I see the transformed data of a single module submission revision?
  - id: getWorkflowSubmissionRevisions
    intent: List a workflow submission's revisions
    question: What changes were made to a workflow submission over time?
  - id: getWorkflowSubmissionRevision
    intent: Get one revision of a workflow submission
    question: Can I read a single change made to a workflow submission?
  phrasing_ops: 4
  slug: unqork-revisions-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Search Configs API from Unqork — 1 operation(s) for search configs.
  name: Unqork Search Configs API
  phrasing_intents:
  - id: postSearchConfigsByQueryIdExecute
    intent: Run a saved search query
    question: How do I run a saved search query and get its results back?
  phrasing_ops: 1
  slug: unqork-search-configs-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Submissions API from Unqork — 8 operation(s) for submissions.
  name: Unqork Submissions API
  phrasing_intents:
  - id: getModuleSubmissions
    intent: List submissions for a module
    question: How do I list all submissions for one module?
  - id: createModuleSubmissions
    intent: Create module submissions
    question: How do I create new submissions for a module?
  - id: updateModuleSubmissions
    intent: Update many module submissions at once
    question: How do I update several submissions in a single call?
  - id: deleteModuleSubmissions
    intent: Delete module submissions
    question: How do I delete several submissions from a module?
  - id: getModuleSubmission
    intent: Get one module submission
    question: How do I fetch a single submission from a module?
  - id: updateModuleSubmission
    intent: Update one module submission
    question: How do I update a single submission in a module?
  - id: deleteModuleSubmission
    intent: Delete one module submission
    question: How do I delete a single submission from a module?
  - id: restoreDeletedModuleSubmission
    intent: Restore a deleted module submission
    question: How do I bring back a submission I soft-deleted from a module?
  phrasing_ops: 16
  slug: unqork-submissions-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: 'The following endpoints are available to "Administrator" users only. Transforms should expect the following input data structure: ***NJK (in):***<br/> Input includes only the `data.rawData` part of th'
  name: Unqork Transforms API
  phrasing_intents:
  - id: getTransforms
    intent: List a module's transforms
    question: What data transforms are defined on a module?
  - id: createTransform
    intent: Create a transform on a module
    question: How do I add a new transform to a module?
  - id: getTransform
    intent: Get a transform on a module
    question: How do I read one transform's definition on a module?
  - id: updateTransform
    intent: Update a transform on a module
    question: Can I change an existing transform's template?
  - id: deleteTransform
    intent: Delete a transform from a module
    question: How do I remove a transform from a module?
  phrasing_ops: 5
  slug: unqork-transforms-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The following endpoints are available to "Administrator" users only.
  name: Unqork Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in the environment
    question: Which users are set up in my Unqork environment?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to Unqork?
  - id: getUser
    intent: Get a user
    question: What role and groups does a particular user have?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's role or groups?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from the environment?
  - id: getUserPasswordStatus
    intent: Check a user's password status
    question: Has a user set their password yet?
  phrasing_ops: 6
  slug: unqork-users-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Workflow API from Unqork — 10 operation(s) for workflow.
  name: Unqork Workflow API
  phrasing_intents:
  - id: listTimerStartNodes
    intent: List timer start nodes and their status
    question: Which timer start nodes are scheduled in my workflow and are they active?
  - id: listTimedEventsBySubmissionId
    intent: List timed events queued for a submission
    question: What timed events have been queued for a particular submission?
  - id: startTimerStartNode
    intent: Start a timer start node
    question: How do I kick off a timer start node so it starts creating workflow submissions on its schedule?
  - id: stopTimerStartNode
    intent: Stop a timer start node
    question: How do I stop a timer start node from creating more workflow submissions?
  - id: runTimerStartNodeOnce
    intent: Run a timer start node once (test run)
    question: Can I trigger a timer start node to run just once for testing?
  - id: createWorkflowSubmission
    intent: Create a workflow submission
    question: How do I kick off a new workflow submission from the start node?
  - id: createWorkflowSubmissionFromStep
    intent: Create a workflow submission from a step
    question: Can I start a workflow submission from a step other than the start node?
  - id: resumeWorkflow
    intent: Resume a workflow after a service task
    question: How do I resume a workflow that stopped at a service task?
  phrasing_ops: 10
  slug: unqork-workflow-api
artifact_total: 34
asyncapis:
- description: ''
  name: Unqork Webhooks
  slug: unqork-webhooks
collections:
- collection_type: open
  name: Unqork Customer API
  slug: open-unqork-customer-api
common:
- group: operate
  href: https://artifacts.apis.io/unqork/rate-limits/unqork-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unqork-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://unqork.com/resource-center/feed/
- group: commercial
  href: https://artifacts.apis.io/unqork/plans/unqork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unqork-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/unqork/capabilities/unqork-capability-edges.yml
  title: Unqork Business Capability Map
  type: CapabilityMap
  url: capabilities/unqork-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/unqork/overlays/unqork-customer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unqork-customer-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unqork/mcp/unqork-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/unqork-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unqork/agentic-access/unqork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unqork-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unqork/security/unqork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unqork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unqork.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.unqork.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unqork.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.unqork.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.unqork.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://community.unqork.com/
- group: company
  title: ''
  type: Blog
  url: https://unqork.com/resource-center/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unqork-external
- group: start
  title: ''
  type: SignUp
  url: https://community.unqork.com/member/register
- group: commercial
  title: ''
  type: Pricing
  url: https://unqork.com/pricing-meeting-request/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unqork.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unqork.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unqork.com/
- group: auth
  title: ''
  type: Security
  url: https://unqork.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://unqork.com/security-compliance/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.unqork.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.unqork.io/docs/unqork-release-notes
- group: learn
  title: ''
  type: Training
  url: https://academy.unqork.com/
- group: agent
  href: https://artifacts.apis.io/unqork/llms/unqork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unqork-llms.txt
- group: auth
  href: https://artifacts.apis.io/unqork/security/unqork-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unqork-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/unqork/lifecycle/unqork-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unqork-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/unqork/changelog/unqork-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unqork-changelog.yml
- group: design
  href: https://artifacts.apis.io/unqork/conformance/unqork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unqork-conformance.yml
- group: build
  href: https://artifacts.apis.io/unqork/packages/unqork-packages.yml
  title: ''
  type: Packages
  url: packages/unqork-packages.yml
- group: start
  href: https://artifacts.apis.io/unqork/sandbox/unqork-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unqork-sandbox.yml
- group: design
  href: https://artifacts.apis.io/unqork/components/unqork-components.yml
  title: ''
  type: Components
  url: components/unqork-components.yml
- group: design
  href: https://artifacts.apis.io/unqork/asyncapi/unqork-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unqork-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/unqork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/unqork/terms/unqork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unqork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unqork/privacy/unqork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unqork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unqork/compliance/unqork-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unqork-compliance.yml
- group: other
  href: https://artifacts.apis.io/unqork/eligibility/unqork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unqork-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/unqork/ai-preferences/unqork-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unqork-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/unqork/data-license/unqork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unqork-data-license.yml
created: '2026-07-31'
description: Unqork is an enterprise application development platform — a no-code / "codeless" platform-as-a-service used by banks, insurers, healthcare organizations and government agencies to build and operate complex, regulated business applications without hand-written application code. Creators assemble applications from modules, workflows, components and data models in the Unqork Designer, and the platform exposes a REST Customer API (documented as OpenAPI 3.0.3 at developers.unqork.io) that lets external systems manage submissions, modules, applications, workflows, users, groups, promotions, transforms, global variables and API access credentials in an Unqork environment. The API is served per-tenant at https://{subdomain}.unqork.io/api/1.0, secured with OAuth 2.0 client-credentials and password grants issued through API Access Management, and the platform ships on a quarterly GA release cadence with weekly patch releases.
finops:
- has_sources: true
  method: derived
  name: Unqork Finops
  primary_unit: ''
  service_category: ''
  slug: unqork-finops
  template: true
image: https://developers.unqork.io/unqork-logo.png
layout: provider
modified: '2026-10-06'
name: Unqork
nav: Providers
network: true
overview: 'Unqork publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Applications API, Authentication API, Credentials API, and 14 more. Tagged areas include Company, No-Code, Low-Code, Application Development, and Enterprise Software.


  The Unqork catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Unqork''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 35 more developer resources.'
plans:
- name: Unqork Plans Pricing
  plan_count: 0
  slug: unqork-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Unqork Rate Limits
  slug: unqork-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Unqork API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 7
  slug: unqork-rules
scopes:
- name: Unqork Scopes
  scope_count: 1
  slug: unqork-scopes
  summary_line: 1 scope · clientCredentials/password
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.34
      facet: regulatory
      mean: 16.6
      score: 45.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.63
  coverage:
    artifact_dirs: 43
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 59.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 64.3
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 45.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unqork/unqork-2026-08-17T082627.png
security:
- kind: authentication
  name: Unqork Authentication
  slug: unqork-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Unqork Domain Security
  slug: unqork-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Unqork Vulnerability Disclosure
  slug: unqork-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Unqork Trust Center
  slug: unqork-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2013, HIPAA, FedRAMP, GDPR
skill_count: 5
skills:
- name: Authenticate to Unqork and read submission data
  slug: unqork-authenticate-and-read-submissions
  url: https://artifacts.apis.io/unqork/skills/unqork-authenticate-and-read-submissions.md
- name: Create, execute and correct an Unqork submission
  slug: unqork-create-and-execute-submission
  url: https://artifacts.apis.io/unqork/skills/unqork-create-and-execute-submission.md
- name: Start, resume and schedule an Unqork workflow
  slug: unqork-drive-a-workflow
  url: https://artifacts.apis.io/unqork/skills/unqork-drive-a-workflow.md
- name: Manage Unqork API credentials, users and access
  slug: unqork-manage-api-credentials-and-access
  url: https://artifacts.apis.io/unqork/skills/unqork-manage-api-credentials-and-access.md
- name: Promote Unqork configuration across environments
  slug: unqork-promote-across-environments
  url: https://artifacts.apis.io/unqork/skills/unqork-promote-across-environments.md
slug: unqork
tags:
- Company
- No-Code
- Low-Code
- Application Development
- Enterprise Software
- Platform-as-a-Service
- Workflows
- Financial Services
- Insurance
- Government
- Application Modernization
website: https://unqork.com/
---
