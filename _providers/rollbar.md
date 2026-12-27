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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Rollbar Agentic Access
  operation_count: 50
  slug: rollbar-agentic-access
  summary_line: 50 operations · 22 acting
api_count: 4
apis:
- baseURL: https://api.rollbar.com
  baseurl_source: declared
  description: Rollbar supports outbound webhook notifications for real-time event-driven integrations. Webhooks deliver payload data when errors occur, items are resolved, or deployment events happen, enabling inte
  name: Rollbar Webhooks
  slug: rollbar-webhooks
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Manage project access tokens used for authentication and authorization when interacting with the API.
  name: Rollbar Access Tokens API
  phrasing_intents:
  - id: listProjectAccessTokens
    intent: List a project's access tokens
    question: Which access tokens exist for a Rollbar project?
  - id: createProjectAccessToken
    intent: Create an access token for a project
    question: How do I create a new access token for a project?
  - id: updateProjectAccessToken
    intent: Update a project access token
    question: Can I rename an existing project access token?
  phrasing_ops: 3
  slug: rollbar-access-tokens-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Manage deployment records in Rollbar. Report new deploys, update their status, and retrieve deployment history for a project.
  name: Rollbar Deploys API
  phrasing_intents:
  - id: createDeploy
    intent: Report a deployment
    question: How do I tell Rollbar which Git revision was deployed?
  - id: getDeploy
    intent: Get a deployment
    question: What status is a particular deployment in?
  - id: updateDeploy
    intent: Mark a deployment as succeeded or failed
    question: How do I mark a long-running deploy as succeeded?
  - id: listDeploys
    intent: List deployments
    question: Which deploys went out to production?
  phrasing_ops: 4
  slug: rollbar-deploys-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Manage invitations to join teams within a Rollbar account.
  name: Rollbar Invites API
  phrasing_intents:
  - id: listTeamInvites
    intent: List pending team invitations
    question: Who has been invited to my team but hasn't accepted yet?
  - id: inviteUserToTeam
    intent: Invite a user to a team
    question: How do I invite a teammate to a Rollbar team?
  - id: getInvite
    intent: Get a team invitation
    question: Has a particular team invite been sent?
  - id: cancelInvite
    intent: Cancel a pending team invitation
    question: Can I withdraw an invitation before the person accepts?
  phrasing_ops: 4
  slug: rollbar-invites-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Manage error and message items tracked by Rollbar. Items represent unique errors or messages grouped by fingerprint.
  name: Rollbar Items API
  phrasing_intents:
  - id: createItem
    intent: Report an error or message to Rollbar
    question: How do I send an error or message to Rollbar from my own code?
  - id: listAllItems
    intent: List all items in the project
    question: What errors have been reported in my project?
  - id: getItemById
    intent: Get an item by its internal ID
    question: How do I look up an item using its internal item ID?
  - id: updateItem
    intent: Resolve, mute or reassign an item
    question: How do I mark an error as resolved?
  - id: getItemByCounter
    intent: Get an item by its project counter
    question: How do I open an item using the number from its URL?
  phrasing_ops: 5
  slug: rollbar-items-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Query metrics for specific items including occurrence counts and aggregate statistics.
  name: Rollbar Items Metrics API
  phrasing_intents:
  - id: getItemsMetrics
    intent: Get metrics for a list of items
    question: How do I get resolution time and occurrence counts for a list of items?
  phrasing_ops: 1
  slug: rollbar-items-metrics-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Manage webhook notification rules and configuration for a project.
  name: Rollbar Notifications API
  phrasing_intents:
  - id: getWebhookConfig
    intent: Get the webhook notification URL
    question: What URL is Rollbar sending webhook notifications to?
  - id: updateWebhookConfig
    intent: Change the webhook notification URL
    question: How do I point Rollbar webhooks at a new URL?
  - id: listWebhookRules
    intent: List webhook notification rules
    question: Which webhook rules are configured for my project?
  - id: createWebhookRule
    intent: Create a webhook notification rule
    question: How do I send webhooks only for errors from one environment?
  - id: getWebhookRule
    intent: Get one webhook notification rule
    question: How do I see the filters on a single webhook rule?
  - id: updateWebhookRule
    intent: Update a webhook notification rule
    question: How do I change the filters on an existing webhook rule?
  - id: deleteWebhookRule
    intent: Delete a webhook notification rule
    question: How do I stop Rollbar from sending webhooks for a rule?
  phrasing_ops: 7
  slug: rollbar-notifications-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Retrieve individual occurrences of errors and messages. Each occurrence represents a single instance of an item happening.
  name: Rollbar Occurrences API
  phrasing_intents:
  - id: listItemOccurrences
    intent: List all occurrences of an item
    question: How do I see every occurrence of one error item?
  - id: listProjectOccurrences
    intent: List all occurrences in a project
    question: What are all the occurrences across my whole project?
  - id: getOccurrence
    intent: Get one occurrence
    question: How do I look up a single occurrence by its instance ID?
  phrasing_ops: 3
  slug: rollbar-occurrences-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Query occurrence count metrics over time with filtering, grouping, and aggregation capabilities.
  name: Rollbar Occurrences Metrics API
  phrasing_intents:
  - id: getOccurrencesMetrics
    intent: Get error occurrence metrics over time
    question: How many errors occurred in my app over a time range?
  phrasing_ops: 1
  slug: rollbar-occurrences-metrics-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Manage projects within a Rollbar account. Projects are the top-level organizational unit for error tracking.
  name: Rollbar Projects API
  phrasing_intents:
  - id: listAllProjects
    intent: List all projects in the account
    question: Which Rollbar projects exist in my account?
  - id: createProject
    intent: Create a new project
    question: How do I create a new Rollbar project?
  - id: getProject
    intent: Get a project's details
    question: What are the details of one project?
  - id: deleteProject
    intent: Delete a project and its data
    question: How do I delete a project and all of its data?
  phrasing_ops: 4
  slug: rollbar-projects-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Query time-to-resolution metrics for projects, filterable by environment, level, and framework.
  name: Rollbar Resolution Time Metrics API
  phrasing_intents:
  - id: getResolutionTimeMetrics
    intent: Get time-to-resolve metrics for projects
    question: How long do my errors take to resolve across projects?
  phrasing_ops: 1
  slug: rollbar-resolution-time-metrics-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Submit, list, and retrieve results for RQL (Rollbar Query Language) jobs. RQL provides a SQL-like interface for querying error and deployment data.
  name: Rollbar RQL Jobs API
  phrasing_intents:
  - id: listRqlJobs
    intent: List RQL query jobs
    question: Which RQL jobs have I run against my project?
  - id: createRqlJob
    intent: Run an RQL query as a job
    question: How do I run a SQL-like query against my error and deployment data?
  - id: getRqlJob
    intent: Get an RQL job
    question: Has my RQL query job finished yet?
  - id: getRqlJobResults
    intent: Get results of a completed RQL job
    question: Where do I get the rows returned by a finished RQL query?
  phrasing_ops: 4
  slug: rollbar-rql-jobs-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Upload JavaScript source maps to enable readable stack traces for minified code.
  name: Rollbar Source Maps API
  phrasing_intents:
  - id: uploadSourceMap
    intent: Upload a JavaScript source map
    question: How do I map minified JavaScript stack traces back to my source code?
  phrasing_ops: 1
  slug: rollbar-source-maps-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Manage teams and team membership within a Rollbar account. Teams control access to projects.
  name: Rollbar Teams API
  phrasing_intents:
  - id: listAllTeams
    intent: List all teams in the account
    question: Which teams exist in my Rollbar account?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for my account?
  - id: getTeam
    intent: Get a team
    question: What are the details of one team?
  - id: deleteTeam
    intent: Delete a team
    question: How do I delete a team?
  - id: listTeamProjects
    intent: List a team's projects
    question: Which projects does a team have access to?
  - id: assignProjectToTeam
    intent: Assign a project to a team
    question: How do I give a team access to a project?
  - id: removeProjectFromTeam
    intent: Remove a project from a team
    question: How do I revoke a team's access to a project?
  - id: assignUserToTeam
    intent: Assign a user to a team
    question: How do I add a user to a team?
  phrasing_ops: 10
  slug: rollbar-teams-api
- baseURL: https://api.rollbar.com/api/1
  baseurl_source: declared
  description: Retrieve user information within a Rollbar account.
  name: Rollbar Users API
  phrasing_intents:
  - id: listAllUsers
    intent: List all users in the account
    question: Who are all the users in my Rollbar account?
  - id: getUser
    intent: Get a user by ID
    question: How do I look up one user's details by their user ID?
  phrasing_ops: 2
  slug: rollbar-users-api
artifact_total: 128
asyncapis:
- description: Rollbar's webhook notification system delivers real-time event notifications to configured endpoints when errors, deployments, and other significant events occur. Webhooks are triggered based on confi
  name: Rollbar Webhook Events
  slug: rollbar-webhooks-asyncapi
collections:
- collection_type: postman
  name: Rollbar Deployment Access Tokens API
  slug: postman-rollbar-access-tokens-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Deploys API
  slug: postman-rollbar-deploys-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Invites API
  slug: postman-rollbar-invites-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Items API
  slug: postman-rollbar-items-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Items Metrics API
  slug: postman-rollbar-items-metrics-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Notifications API
  slug: postman-rollbar-notifications-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Occurrences API
  slug: postman-rollbar-occurrences-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Occurrences Metrics API
  slug: postman-rollbar-occurrences-metrics-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Projects API
  slug: postman-rollbar-projects-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Resolution Time Metrics API
  slug: postman-rollbar-resolution-time-metrics-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens RQL Jobs API
  slug: postman-rollbar-rql-jobs-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Source Maps API
  slug: postman-rollbar-source-maps-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Teams API
  slug: postman-rollbar-teams-api
- collection_type: postman
  name: Rollbar Deployment Access Tokens Users API
  slug: postman-rollbar-users-api
- collection_type: open
  name: Rollbar Deployment Access Tokens API
  slug: open-rollbar-access-tokens-api
- collection_type: open
  name: Rollbar Deployment API
  slug: open-rollbar-deployment-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Deploys API
  slug: open-rollbar-deploys-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Invites API
  slug: open-rollbar-invites-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Items API
  slug: open-rollbar-items-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Items Metrics API
  slug: open-rollbar-items-metrics-api
- collection_type: open
  name: Rollbar Metrics API
  slug: open-rollbar-metrics-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Notifications API
  slug: open-rollbar-notifications-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Occurrences API
  slug: open-rollbar-occurrences-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Occurrences Metrics API
  slug: open-rollbar-occurrences-metrics-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Projects API
  slug: open-rollbar-projects-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Resolution Time Metrics API
  slug: open-rollbar-resolution-time-metrics-api
- collection_type: open
  name: Rollbar REST API
  slug: open-rollbar-rest-api
- collection_type: open
  name: Rollbar RQL API
  slug: open-rollbar-rql-api
- collection_type: open
  name: Rollbar Deployment Access Tokens RQL Jobs API
  slug: open-rollbar-rql-jobs-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Source Maps API
  slug: open-rollbar-source-maps-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Teams API
  slug: open-rollbar-teams-api
- collection_type: open
  name: Rollbar Deployment Access Tokens Users API
  slug: open-rollbar-users-api
common:
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rollbar.com/reference
- group: design
  href: https://artifacts.apis.io/rollbar/rules/rollbar-rules.yml
  title: ''
  type: Spectral
  url: rules/rollbar-rules.yml
- group: design
  href: https://artifacts.apis.io/rollbar/rules/rollbar-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rollbar-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/rollbar/rules/rollbar-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rollbar-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/rollbar/json-ld/rollbar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rollbar-context.jsonld
- group: design
  href: https://artifacts.apis.io/rollbar/vocabulary/rollbar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rollbar-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rollbar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rollbar/asyncapi/rollbar-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/rollbar-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/rollbar/data-model/rollbar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rollbar-data-model.yml
- group: design
  href: https://artifacts.apis.io/rollbar/errors/rollbar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rollbar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rollbar/conformance/rollbar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rollbar-conformance.yml
- group: other
  href: https://artifacts.apis.io/rollbar/overlays/rollbar-access-tokens-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rollbar-access-tokens-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rollbar/llms/rollbar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rollbar-llms.txt
- group: agent
  href: https://artifacts.apis.io/rollbar/well-known/rollbar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rollbar-well-known.yml
- group: other
  href: https://artifacts.apis.io/rollbar/hosts/rollbar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rollbar-hosts.yml
- group: build
  href: https://artifacts.apis.io/rollbar/integrations/rollbar-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rollbar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rollbar/vendors/rollbar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rollbar-vendors.yml
- group: build
  href: https://artifacts.apis.io/rollbar/packages/rollbar-packages.yml
  title: ''
  type: SDKs
  url: packages/rollbar-packages.yml
- group: build
  href: https://artifacts.apis.io/rollbar/packages/rollbar-packages.yml
  title: ''
  type: Packages
  url: packages/rollbar-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rollbar.com/
- group: auth
  title: ''
  type: Security
  url: https://rollbar.com/factory/security
- group: company
  title: ''
  type: Newsroom
  url: https://rollbar.com/press/
- group: start
  title: ''
  type: Login
  url: https://app.rollbar.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rollbar.com/docs/getting-started
- group: commercial
  href: https://artifacts.apis.io/rollbar/plans/rollbar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rollbar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rollbar/rate-limits/rollbar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rollbar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rollbar/finops/rollbar-finops.yml
  title: ''
  type: FinOps
  url: finops/rollbar-finops.yml
- group: other
  href: https://artifacts.apis.io/rollbar/capabilities/rollbar-capability-edges.yml
  title: Rollbar Business Capability Map
  type: CapabilityMap
  url: capabilities/rollbar-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/rollbar/overview
- group: agent
  href: https://artifacts.apis.io/rollbar/agentic-access/rollbar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rollbar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rollbar/security/rollbar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rollbar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rollbar/authentication/rollbar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rollbar-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://rollbar.com/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rollbar
- group: company
  title: ''
  type: Website
  url: https://rollbar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rollbar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rollbar.com/reference/getting-started-1
- group: start
  title: ''
  type: Portal
  url: https://explorer.docs.rollbar.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://rollbar.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rollbar
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rollbar.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rollbar.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://rollbar.com/support/
- group: docs
  href: https://artifacts.apis.io/rollbar/openapi/_original/rollbar-rest-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/rollbar-rest-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/rollbar/openapi/_original/rollbar-deployment-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/rollbar-deployment-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/rollbar/openapi/_original/rollbar-metrics-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/rollbar-metrics-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/rollbar/openapi/_original/rollbar-rql-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/rollbar-rql-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/rollbar/asyncapi/rollbar-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/rollbar-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/rollbar/json-schema/rollbar-item-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rollbar-item-schema.json
- group: docs
  href: https://artifacts.apis.io/rollbar/json-schema/rollbar-occurrence-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rollbar-occurrence-schema.json
- group: docs
  href: https://artifacts.apis.io/rollbar/json-schema/rollbar-deploy-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rollbar-deploy-schema.json
- group: docs
  href: https://artifacts.apis.io/rollbar/json-schema/rollbar-webhook-payload-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rollbar-webhook-payload-schema.json
- group: design
  href: https://artifacts.apis.io/rollbar/json-ld/rollbar-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/rollbar-context.jsonld
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/rollbar/rollbar-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.rollbar.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/rollbar/terms/rollbar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rollbar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rollbar/privacy/rollbar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rollbar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rollbar/eligibility/rollbar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rollbar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rollbar/ai-preferences/rollbar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rollbar-ai-preferences.yml
coverage:
  checked: '2026-12-11'
  detail: Docs at https://docs.rollbar.com returned HTTP 429, preventing retrieval of a machine‑readable spec.
  evidence:
  - status: 429
    url: https://docs.rollbar.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-02'
description: Rollbar is a real-time error tracking and monitoring platform for software teams. It automatically captures exceptions and errors from web, mobile, and server-side applications, groups them by root cause, and provides actionable alerts to speed up debugging. Rollbar provides SDKs for over a dozen platforms including JavaScript, Python, PHP, Ruby, Go, Swift, .NET, and Java. The REST API enables programmatic management of projects, items, occurrences, deployments, teams, notifications, and source maps. The RQL (Rollbar Query Language) provides SQL-like queries for error analysis.
examples:
- key_count: 5
  name: Rollbar Create Item Example
  slug: rollbar-create-item-example
- key_count: 5
  name: Rollbar List Items Example
  slug: rollbar-list-items-example
features:
- 'Free: 5K occurrences + 1K replays/month'
- 'Essentials: 10K-50M occurrences/mo, 4K credits, 90-day retention'
- 'Advanced: 8K credits, adaptive alerts, RQL/Metrics API, SCIM, 180-day retention'
- 'Enterprise: 80M+ occurrences, Slack channel, custom retention, priority SLAs'
- Real-time feed and alerts
- Intelligent error grouping (RQL)
- Stack traces with source maps and breadcrumbs
- Deploy and version tracking
- Item ingest tier-based limit
- 'REST API: 5,000 req/min (read)'
- 'Bulk Resolve API: 1,000 items/request'
- Webhooks for new items, deploys, occurrences
- OAuth 2.0 + project tokens
- 30+ language SDKs
- Adaptive alerts on Advanced+
- RQL (Rollbar Query Language) for advanced querying
finops:
- has_sources: true
  method: derived
  name: Rollbar Finops
  primary_unit: subscription
  service_category: ''
  slug: rollbar-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rollbar.png
json_schemas:
- name: AccessTokenListResponse
  property_count: 2
  slug: rollbar-access-token-list-response
- name: AccessTokenResponse
  property_count: 2
  slug: rollbar-access-token-response
- name: CreateAccessTokenRequest
  property_count: 4
  slug: rollbar-create-access-token-request
- name: CreateDeployRequest
  property_count: 6
  slug: rollbar-create-deploy-request
- name: CreateDeployResponse
  property_count: 2
  slug: rollbar-create-deploy-response
- name: CreateInviteRequest
  property_count: 1
  slug: rollbar-create-invite-request
- name: CreateItemRequest
  property_count: 2
  slug: rollbar-create-item-request
- name: CreateProjectRequest
  property_count: 2
  slug: rollbar-create-project-request
- name: CreateRqlJobRequest
  property_count: 2
  slug: rollbar-create-rql-job-request
- name: CreateTeamRequest
  property_count: 2
  slug: rollbar-create-team-request
- name: CreateWebhookRuleRequest
  property_count: 3
  slug: rollbar-create-webhook-rule-request
- name: DeployListResponse
  property_count: 2
  slug: rollbar-deploy-list-response
- name: DeployResponse
  property_count: 2
  slug: rollbar-deploy-response
- name: Rollbar Deploy
  property_count: 11
  slug: rollbar-deploy
- name: InviteListResponse
  property_count: 2
  slug: rollbar-invite-list-response
- name: InviteResponse
  property_count: 2
  slug: rollbar-invite-response
- name: ItemListResponse
  property_count: 2
  slug: rollbar-item-list-response
- name: ItemResponse
  property_count: 2
  slug: rollbar-item-response
- name: Rollbar Item
  property_count: 20
  slug: rollbar-item
- name: ItemsMetricsRequest
  property_count: 5
  slug: rollbar-items-metrics-request
- name: MetricsResponse
  property_count: 2
  slug: rollbar-metrics-response
- name: OccurrenceListResponse
  property_count: 2
  slug: rollbar-occurrence-list-response
- name: OccurrenceResponse
  property_count: 2
  slug: rollbar-occurrence-response
- name: Rollbar Occurrence
  property_count: 5
  slug: rollbar-occurrence
- name: OccurrencesMetricsRequest
  property_count: 5
  slug: rollbar-occurrences-metrics-request
- name: ProjectListResponse
  property_count: 2
  slug: rollbar-project-list-response
- name: ProjectResponse
  property_count: 2
  slug: rollbar-project-response
- name: ResolutionTimeMetricsRequest
  property_count: 6
  slug: rollbar-resolution-time-metrics-request
- name: RqlJobListResponse
  property_count: 2
  slug: rollbar-rql-job-list-response
- name: RqlJobResponse
  property_count: 2
  slug: rollbar-rql-job-response
- name: RqlJobResultResponse
  property_count: 2
  slug: rollbar-rql-job-result-response
- name: TeamListResponse
  property_count: 2
  slug: rollbar-team-list-response
- name: TeamResponse
  property_count: 2
  slug: rollbar-team-response
- name: UpdateAccessTokenRequest
  property_count: 4
  slug: rollbar-update-access-token-request
- name: UpdateDeployRequest
  property_count: 2
  slug: rollbar-update-deploy-request
- name: UpdateItemRequest
  property_count: 5
  slug: rollbar-update-item-request
- name: UpdateWebhookConfigRequest
  property_count: 3
  slug: rollbar-update-webhook-config-request
- name: UploadSourceMapRequest
  property_count: 4
  slug: rollbar-upload-source-map-request
- name: UserListResponse
  property_count: 2
  slug: rollbar-user-list-response
- name: UserResponse
  property_count: 2
  slug: rollbar-user-response
- name: WebhookConfigResponse
  property_count: 2
  slug: rollbar-webhook-config-response
- name: Rollbar Webhook Payload
  property_count: 2
  slug: rollbar-webhook-payload
- name: WebhookRuleListResponse
  property_count: 2
  slug: rollbar-webhook-rule-list-response
- name: WebhookRuleResponse
  property_count: 2
  slug: rollbar-webhook-rule-response
json_structures:
- name: Rollbar Item Structure
  property_count: 0
  slug: rollbar-item-structure
jsonld:
- class_count: 0
  name: Rollbar Context
  property_count: 8
  slug: rollbar-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at docs.rollbar.com over HTTP.
  name: Rollbar MCP Server
  slug: rollbar
modified: '2026-05-19'
name: Rollbar
nav: Providers
network: true
overview: 'Rollbar publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Webhooks, Access Tokens API, Deploys API, and 12 more. Tagged areas include Error Tracking, Monitoring, Debugging, DevOps, and Application Performance.


  The Rollbar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Rollbar''s developer surface includes API reference, getting-started guide, authentication, engineering blog, documentation, developer portal, pricing, and 52 more developer resources.'
plans:
- name: Rollbar Plans Pricing
  plan_count: 4
  slug: rollbar-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Rollbar Rate Limits
  slug: rollbar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Rollbar — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: rollbar-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Rollbar — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: rollbar-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Rollbar API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 6
  slug: rollbar-rules
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.43
  coverage:
    artifact_dirs: 44
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 69.7
    developer_ergonomics: 65.7
    discoverability: 91.7
    operational_transparency: 42.9
  previous_composite: 66.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rollbar/rollbar-2026-06-20T193208.png
security:
- kind: authentication
  name: Rollbar Authentication
  slug: rollbar-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rollbar Domain Security
  slug: rollbar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: rollbar-create-and-retrieve-item
  slug: rollbar-create-and-retrieve-item
  url: https://artifacts.apis.io/rollbar/skills/rollbar-create-and-retrieve-item.md
- name: rollbar-create-team-and-assign-resources
  slug: rollbar-create-team-and-assign-resources
  url: https://artifacts.apis.io/rollbar/skills/rollbar-create-team-and-assign-resources.md
- name: rollbar-deploy-create-and-get
  slug: rollbar-deploy-create-and-get
  url: https://artifacts.apis.io/rollbar/skills/rollbar-deploy-create-and-get.md
- name: rollbar-manage-webhook-notifications
  slug: rollbar-manage-webhook-notifications
  url: https://artifacts.apis.io/rollbar/skills/rollbar-manage-webhook-notifications.md
- name: rollbar-project-manage
  slug: rollbar-project-manage
  url: https://artifacts.apis.io/rollbar/skills/rollbar-project-manage.md
slug: rollbar
tags:
- Error Tracking
- Monitoring
- Debugging
- DevOps
- Application Performance
- Developer Tools
website: https://rollbar.com/
---
