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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: WorkBoard Agentic Access
  operation_count: 68
  slug: workboard-agentic-access
  summary_line: 68 operations · 35 acting
api_count: 2
apis:
- description: SCIM 2.0 provisioning API for organization users — create, read, update (title and manager), and disable. Groups, bulk operations, and filtering are not supported. Authenticated with an admin-requeste
  name: WorkBoard SCIM API
  slug: workboard-scim-api
- baseURL: https://www.myworkboard.com/wb/apis
  baseurl_source: declared
  description: The Activity (Action Items) API from WorkBoard — 2 operation(s) for activity (action items).
  name: WorkBoard Activity (Action Items) API
  phrasing_intents:
  - id: getActivity
    intent: List action items
    question: Which action items are on my list?
  - id: postActivity
    intent: Create an action item
    question: How do I add a new action item to a workstream?
  - id: getActivityByAiIdPath
    intent: Get an action item
    question: What are the details of one action item?
  - id: putActivityByAiIdPath
    intent: Update an action item
    question: How do I change the owner or due date of an action item?
  phrasing_ops: 4
  slug: workboard-activity-action-items-api
- baseURL: https://www.myworkboard.com/wb/apis
  baseurl_source: declared
  description: Read and write custom field values on Objectives, Key Results, Work Items, and Users
  name: WorkBoard Custom Attributes API
  phrasing_intents:
  - id: CustomAttributesController_getDefinitions
    intent: List custom field definitions
    question: What custom fields are defined in my WorkBoard org?
  - id: CustomAttributesController_getObjectsForAttribute
    intent: Find objects with a custom field value
    question: Which objectives or key results have a particular custom field set?
  - id: CustomAttributesController_getObjectiveAttributes
    intent: Get custom field values on an objective
    question: What custom field values are set on an objective?
  - id: CustomAttributesController_createObjectiveAttributeValue
    intent: Set a custom field value on an objective
    question: How do I set a custom field value on an objective for the first time?
  - id: CustomAttributesController_setObjectiveAttributeValue
    intent: Update an objective's custom field value
    question: How do I change an existing custom field value on an objective?
  - id: CustomAttributesController_deleteObjectiveAttributeValue
    intent: Clear an objective's custom field value
    question: How do I clear a custom field value from an objective?
  - id: CustomAttributesController_getKeyResultAttributes
    intent: Get custom field values on a key result
    question: What custom field values are set on a key result?
  - id: CustomAttributesController_createKeyResultAttributeValue
    intent: Set a custom field value on a key result
    question: How do I set a custom field value on a key result for the first time?
  phrasing_ops: 18
  slug: workboard-custom-attributes-api
- baseURL: https://www.myworkboard.com/wb/apis
  baseurl_source: declared
  description: The Goal (Objective) API from WorkBoard — 5 operation(s) for goal (objective).
  name: WorkBoard Goal (Objective) API
  phrasing_intents:
  - id: getGoal
    intent: List goals by owner or status
    question: Which goals does a particular user own?
  - id: postGoal
    intent: Create a goal and its metrics
    question: How do I create a goal for a user in my organization?
  - id: getGoalByGoalIdPath
    intent: Get one goal by ID
    question: What are the details of a single goal?
  - id: getGoalByGoalIdPathMetricByMetricIdPath
    intent: Get one metric on a goal
    question: What data is recorded for one metric on a goal?
  - id: getGoalByGoalIdPathPillars
    intent: Get a goal's strategies and pillars
    question: Which strategies and pillars support a goal?
  - id: getGoalByGoalIdPathAlignment
    intent: List goals aligned to or depending on a goal
    question: Which goals are aligned with a given goal?
  phrasing_ops: 6
  slug: workboard-goal-objective-api
- baseURL: https://www.myworkboard.com/wb/apis
  baseurl_source: declared
  description: The Metric (Key Result) API from WorkBoard — 6 operation(s) for metric (key result).
  name: WorkBoard Metric (Key Result) API
  phrasing_intents:
  - id: getMetric
    intent: List metrics (key results)
    question: Which metrics do I have access to?
  - id: getMetricByMetricIdPath
    intent: Get a metric
    question: How do I read one metric's details?
  - id: putMetricByMetricIdPath
    intent: Update a metric's progress
    question: How do I record progress on a metric?
  - id: putMetricByMetricIdPathConfidence
    intent: Set a metric's confidence score
    question: How do I record confidence in a metric?
  - id: getMetricByMetricIdPathTags
    intent: List tags on a metric
    question: Which tags are on a metric?
  - id: putMetricByMetricIdPathTags
    intent: Add tags to a metric
    question: How do I tag a metric?
  - id: deleteMetricByMetricIdPathTags
    intent: Remove tags from a metric
    question: How do I untag a metric?
  - id: getMetricKrtags
    intent: List tags across several metrics
    question: Which tags are used across a list of metrics?
  phrasing_ops: 10
  slug: workboard-metric-key-result-api
- baseURL: https://www.myworkboard.com/wb/apis
  baseurl_source: declared
  description: The Tags API from WorkBoard — 4 operation(s) for tags.
  name: WorkBoard Tags API
  phrasing_intents:
  - id: getMetricByMetricIdPathTags
    intent: List tags on a metric
    question: Which tags are mapped to a given metric?
  - id: putMetricByMetricIdPathTags
    intent: Add tags to a metric
    question: How do I tag a metric with several tags at once?
  - id: deleteMetricByMetricIdPathTags
    intent: Remove tags from a metric
    question: Can I untag a metric by removing specific tags?
  - id: getMetricTags
    intent: List metrics tagged with a tag
    question: Which metrics carry a particular tag?
  - id: postMetricTags
    intent: Tag multiple metrics at once
    question: Can I apply several tags to many metrics in one request?
  - id: getTags
    intent: List key result tags
    question: What key result tags exist in the system?
  - id: getTagsByTagIdPath
    intent: Get a key result tag
    question: What are the attributes of one key result tag?
  phrasing_ops: 7
  slug: workboard-tags-api
- baseURL: https://www.myworkboard.com/wb/apis
  baseurl_source: declared
  description: The Team API from WorkBoard — 4 operation(s) for team.
  name: WorkBoard Team API
  phrasing_intents:
  - id: getTeam
    intent: List teams I belong to
    question: Which teams am I a member of?
  - id: postTeam
    intent: Create a functional team
    question: How do I create a new functional team?
  - id: patchTeam
    intent: Delete a team
    question: How do I delete a team and all its workstreams?
  - id: getTeamByTeamIdPath
    intent: Get a team by its path ID
    question: What are the details of a team when I know its path ID?
  - id: putTeamByTeamIdPath
    intent: Update a team
    question: How do I rename a team or change its members?
  - id: getTeamByTeamIdPathWorkstream
    intent: List a team's workstreams
    question: Which workstreams belong to a team?
  - id: getTeamByTeamIdPathActivity
    intent: List a team's action items
    question: What action items belong to a team?
  phrasing_ops: 7
  slug: workboard-team-api
- baseURL: https://www.myworkboard.com/wb/apis
  baseurl_source: declared
  description: The User API from WorkBoard — 2 operation(s) for user.
  name: WorkBoard User API
  phrasing_intents:
  - id: getUser
    intent: Get the user profile for the token
    question: How do I see the user profile my token belongs to?
  - id: postUser
    intent: Create a user as a Data-Admin
    question: How do I add a new user to WorkBoard?
  - id: patchUser
    intent: Deactivate a user
    question: How do I deactivate a user?
  - id: getUserByUserIdPath
    intent: Get a user by user_id_path
    question: How do I fetch a user when I only have their user_id_path?
  - id: putUserByUserIdPath
    intent: Update or reactivate a user
    question: How do I change a user's time zone or cell number?
  phrasing_ops: 5
  slug: workboard-user-api
- baseURL: https://www.myworkboard.com/wb/apis
  baseurl_source: declared
  description: The User Goals (User Objectives) API from WorkBoard — 2 operation(s) for user goals (user objectives).
  name: WorkBoard User Goals (User Objectives) API
  phrasing_intents:
  - id: getUserByUserIdPathGoal
    intent: List a user's goals
    question: What goals does a given user have?
  - id: getUserByUserIdPathGoalByGoalIdPath
    intent: Get one user goal
    question: How do I read a single goal of a user?
  phrasing_ops: 2
  slug: workboard-user-goals-user-objectives-api
- baseURL: https://www.myworkboard.com/wb/apis
  baseurl_source: declared
  description: The Webhook API from WorkBoard — 1 operation(s) for webhook.
  name: WorkBoard Webhook API
  phrasing_intents:
  - id: postHookByWebhookHash
    intent: Update a metric's progress via webhook
    question: How do I push data from my app into a WorkBoard metric?
  phrasing_ops: 1
  slug: workboard-webhook-api
- baseURL: https://www.myworkboard.com/wb/apis
  baseurl_source: declared
  description: '[WorkBoard''s help center documentation on Workstreams.](https://support.workboard.com/hc/en-us/articles/115005163567-Workstreams#workstreams-0-0)'
  name: WorkBoard Workstream API
  phrasing_intents:
  - id: getWorkstream
    intent: List workstreams I can see
    question: Which workstreams can I see with my token?
  - id: postWorkstream
    intent: Create a team workstream
    question: How do I create a new workstream for a team?
  - id: putWorkstreamByWsIdPath
    intent: Update a workstream
    question: How do I change a workstream's name or dates?
  - id: patchWorkstreamByWsIdPath
    intent: Delete a workstream and its action items
    question: How do I delete a workstream along with all its action items?
  - id: getWorkstreamByWsIdPathActivity
    intent: List action items in a workstream
    question: What action items belong to a workstream?
  phrasing_ops: 5
  slug: workboard-workstream-api
- baseURL: https://myworkboard.com/wb/apis/scim
  baseurl_source: declared
  description: WorkBoard's help center documentation on Datastreams.
  name: WorkBoard Data Stream API
  phrasing_intents:
  - id: getStream
    intent: List datastreams I can access
    question: Which datastreams can I subscribe to?
  - id: postStream
    intent: Create a datastream
    question: How do I create a new datastream?
  - id: postStreamByStreamId
    intent: Push data into a datastream
    question: How do I send data into a datastream?
  phrasing_ops: 3
  slug: workboard-data-stream-api
artifact_total: 34
asyncapis:
- description: ''
  name: Workboard Webhooks
  slug: workboard-webhooks
collections:
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) Activity (Action Items) API
  slug: open-workboard-activity-action-items-api
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) custom-attributes API
  slug: open-workboard-custom-attributes-api
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) Datastream API
  slug: open-workboard-datastream-api
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) Goal (Objective) API
  slug: open-workboard-goal-objective-api
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) Metric (Key Result) API
  slug: open-workboard-metric-key-result-api
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) Tags API
  slug: open-workboard-tags-api
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) Team API
  slug: open-workboard-team-api
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) User API
  slug: open-workboard-user-api
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) User Goals (User Objectives) API
  slug: open-workboard-user-goals-user-objectives-api
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) Webhook API
  slug: open-workboard-webhook-api
- collection_type: open
  name: WorkBoard External Public Activity (Action Items) Activity (Action Items) Workstream API
  slug: open-workboard-workstream-api
common:
- group: other
  href: https://artifacts.apis.io/workboard/capabilities/workboard-capability-edges.yml
  title: WorkBoard Business Capability Map
  type: CapabilityMap
  url: capabilities/workboard-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/workboard/overlays/workboard-external-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workboard-external-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/workboard/agentic-access/workboard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workboard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workboard/security/workboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workboard-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workboard/authentication/workboard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workboard-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.workboard.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.myworkboard.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.myworkboard.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.workboard.com/developer
- group: operate
  title: ''
  type: Support
  url: https://support.myworkboard.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.workboard.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workboard
- group: start
  title: ''
  type: Login
  url: https://www.myworkboard.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workboard.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workboard.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://workboard.statuspage.io/
- group: design
  href: https://artifacts.apis.io/workboard/lifecycle/workboard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workboard-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/workboard/changelog/workboard-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/workboard-changelog.yml
- group: agent
  title: WorkBoard MCP Server
  type: MCPServer
  url: https://www.myworkboard.com/wb/mcp
- group: agent
  href: https://artifacts.apis.io/workboard/mcp/workboard-mcp.yml
  title: WorkBoard MCP Server manifest
  type: MCPServer
  url: mcp/workboard-mcp.yml
- group: agent
  href: https://artifacts.apis.io/workboard/skills/_index.yml
  title: WorkBoard Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/workboard/llms/workboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workboard-llms.txt
- group: build
  href: https://artifacts.apis.io/workboard/packages/workboard-packages.yml
  title: ''
  type: Packages
  url: packages/workboard-packages.yml
- group: agent
  href: https://artifacts.apis.io/workboard/well-known/workboard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workboard-well-known.yml
- group: design
  href: https://artifacts.apis.io/workboard/conformance/workboard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workboard-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.workboard.com/security
- group: auth
  href: https://artifacts.apis.io/workboard/security/workboard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workboard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workboard/security/workboard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workboard-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.workboard.com/security
- group: design
  href: https://artifacts.apis.io/workboard/errors/workboard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workboard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workboard/conventions/workboard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workboard-conventions.yml
- group: design
  href: https://artifacts.apis.io/workboard/data-model/workboard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workboard-data-model.yml
- group: design
  href: https://artifacts.apis.io/workboard/asyncapi/workboard-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/workboard-webhooks.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.workboard.com/products/integrations
- group: commercial
  href: https://artifacts.apis.io/workboard/terms/workboard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workboard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workboard/privacy/workboard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workboard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workboard/compliance/workboard-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workboard-compliance.yml
- group: other
  href: https://artifacts.apis.io/workboard/eligibility/workboard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workboard-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/workboard/data-license/workboard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workboard-data-license.yml
created: '2026-07-17'
description: WorkBoard (WorkBoardAI) is an AI-native strategy, OKR, and strategic portfolio management platform used by enterprises like Cisco, AstraZeneca, and Mercedes-Benz to connect strategy pillars, outcomes, investments, and OKRs. Its External REST API (v1) exposes users, teams, goals (objectives), metrics (key results), action items, workstreams, and datastreams; the Public API v2 manages custom attributes; a SCIM 2.0 API handles user provisioning; and a published MCP server gives AI agents scoped access to OKRs, KPIs, scorecards, business reviews, and meetings.
image: https://img.cdn.myworkboard.com/wb/images/icons/login_logo.png
layout: provider
mcp_servers:
- description: ''
  name: WorkBoard MCP Server
  slug: workboard-mcp-server
modified: '2026-07-21'
name: WorkBoard
nav: Providers
network: true
overview: 'WorkBoard publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Activity (Action Items) API, Custom Attributes API, Goal (Objective) API, and 9 more. Tagged areas include OKRs, Strategy Execution, Goals, Key Results, and Enterprise.


  The WorkBoard catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  WorkBoard''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 32 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: WorkBoard API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 9
  slug: workboard-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.63
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 61.5
    developer_ergonomics: 41.3
    discoverability: 68.3
    operational_transparency: 50.0
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.9
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workboard/workboard-2026-08-17T082939.png
security:
- kind: authentication
  name: WorkBoard Authentication
  slug: workboard-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: WorkBoard Domain Security
  slug: workboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WorkBoard Vulnerability Disclosure
  slug: workboard-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: WorkBoard Trust Center
  slug: workboard-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, GDPR
skill_count: 3
skills:
- name: Manage custom attributes in WorkBoard
  slug: workboard-custom-attributes
  url: https://artifacts.apis.io/workboard/skills/workboard-custom-attributes.md
- name: Update OKR progress in WorkBoard
  slug: workboard-okr-progress-update
  url: https://artifacts.apis.io/workboard/skills/workboard-okr-progress-update.md
- name: Build a team OKR report from WorkBoard
  slug: workboard-team-okr-report
  url: https://artifacts.apis.io/workboard/skills/workboard-team-okr-report.md
slug: workboard
tags:
- OKRs
- Strategy Execution
- Goals
- Key Results
- Enterprise
- AI Agents
- Performance Management
- Strategic Portfolio Management
website: https://www.workboard.com/developer
---
