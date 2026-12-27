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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: Axiom Agentic Access
  operation_count: 78
  slug: axiom-co-agentic-access
  summary_line: 78 operations · 44 acting
api_count: 2
apis:
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Mark deployments, incidents, and events on charts.
  name: Axiom Annotations API
  phrasing_intents:
  - id: getV2Annotations
    intent: List annotations
    question: How do I list annotations on my datasets?
  - id: postV2Annotations
    intent: Create an annotation
    question: How do I annotate a time range on a dataset?
  - id: getV2AnnotationsById
    intent: Get an annotation
    question: How do I read one annotation by ID?
  - id: putV2AnnotationsById
    intent: Update an annotation
    question: How do I change an existing annotation?
  - id: deleteV2AnnotationsById
    intent: Delete an annotation
    question: How do I remove an annotation?
  phrasing_ops: 5
  slug: axiom-co-annotations-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Collections of charts and visualizations.
  name: Axiom Dashboards API
  phrasing_intents:
  - id: getDashboards
    intent: List dashboards
    question: Which dashboards do I have access to?
  - id: postV2Dashboards
    intent: Create a dashboard
    question: How do I create a new dashboard with charts?
  - id: getV2DashboardsById
    intent: Get a dashboard
    question: What charts and layout does a specific dashboard have?
  - id: putV2DashboardsById
    intent: Update a dashboard
    question: How do I change the charts on an existing dashboard?
  - id: deleteV2DashboardsById
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer use?
  phrasing_ops: 5
  slug: axiom-co-dashboards-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Manage the datasets that store ingested event data.
  name: Axiom Datasets API
  phrasing_intents:
  - id: getV1Datasets
    intent: List datasets
    question: Which datasets exist in my Axiom organization?
  - id: postV1Datasets
    intent: Create a dataset for events
    question: How do I create a new dataset to store ingested events?
  - id: getV1DatasetsById
    intent: Get a dataset by ID or name
    question: How do I look up one dataset by its name?
  - id: putV1DatasetsById
    intent: Update a dataset's description
    question: Can I change the description of an existing dataset?
  - id: deleteV1DatasetsById
    intent: Delete a dataset and its data
    question: How do I permanently delete a dataset with all its data?
  - id: postV1DatasetsByIdTrim
    intent: Delete old data from a dataset
    question: How do I keep only the most recent data in a dataset?
  phrasing_ops: 6
  slug: axiom-co-datasets-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Inspect and annotate dataset fields.
  name: Axiom Fields API
  phrasing_intents:
  - id: getFieldsForDataset
    intent: List a dataset's discovered fields
    question: What fields has Axiom discovered in my dataset?
  - id: getFieldForDataset
    intent: Get metadata for one dataset field
    question: What type and unit does a specific field in my dataset have?
  - id: updateFieldForDataset
    intent: Update a dataset field's metadata
    question: How do I change the unit or description of a column in a dataset?
  phrasing_ops: 3
  slug: axiom-co-fields-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Send logs, traces, and events into a dataset.
  name: Axiom Ingest API
  phrasing_intents:
  - id: ingestIntoDataset
    intent: Send events into a dataset
    question: How do I send log events into an Axiom dataset?
  phrasing_ops: 1
  slug: axiom-co-ingest-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: APL-backed alert monitors.
  name: Axiom Monitors API
  phrasing_intents:
  - id: getV2Monitors
    intent: List configured monitors
    question: Which thresholds and match monitors are configured in Axiom?
  - id: postV2Monitors
    intent: Create a threshold or match monitor
    question: How do I create a monitor that alerts when a log pattern matches?
  - id: getV2MonitorsById
    intent: Get a monitor
    question: What query and threshold does a specific monitor use?
  - id: putV2MonitorsById
    intent: Update a monitor
    question: How do I change the query of an existing monitor?
  - id: deleteV2MonitorsById
    intent: Delete a monitor
    question: How do I delete a monitor I no longer need?
  - id: getV2MonitorsByIdHistory
    intent: Get a monitor's run history
    question: Did my monitor fire in the last run?
  phrasing_ops: 6
  slug: axiom-co-monitors-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Notification channels monitors dispatch through.
  name: Axiom Notifiers API
  phrasing_intents:
  - id: getNotifiers
    intent: List configured notifiers
    question: Which alert notifiers are configured in Axiom?
  - id: createNotifier
    intent: Create a notifier
    question: How do I set up a new email or Slack alert notifier?
  - id: getNotifier
    intent: Get a notifier
    question: What type and properties does one of my notifiers have?
  - id: updateNotifier
    intent: Update a notifier
    question: How do I change the email address on an existing notifier?
  - id: deleteNotifier
    intent: Delete a notifier
    question: How do I remove an alert notifier I no longer use?
  phrasing_ops: 5
  slug: axiom-co-notifiers-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Organization-level settings.
  name: Axiom Organizations API
  phrasing_intents:
  - id: getOrgs
    intent: List organizations I belong to
    question: Which Axiom organizations does my API key belong to?
  - id: getOrg
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: updateOrg
    intent: Update an organization's configuration
    question: How do I change the plan or name of an organization?
  phrasing_ops: 3
  slug: axiom-co-organizations-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Run APL queries across datasets.
  name: Axiom Query API
  phrasing_intents:
  - id: queryDataset
    intent: Run a legacy structured query on a dataset
    question: How do I run a structured query against one Axiom dataset?
  - id: queryApl
    intent: Run an APL query across datasets
    question: How do I run an Axiom Processing Language query across several datasets?
  phrasing_ops: 2
  slug: axiom-co-query-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Saved, shareable APL queries.
  name: Axiom Starred Queries API
  phrasing_intents:
  - id: getStarredQueries
    intent: List my starred queries
    question: Which APL queries have I starred?
  - id: createStarredQuery
    intent: Star an APL query
    question: How do I save a query so I can find it again later?
  - id: getStarredQuery
    intent: Get a starred query
    question: What does a particular starred query contain?
  - id: updateStarredQuery
    intent: Rename or edit a starred query
    question: Can I change the name or query text of a saved query?
  - id: deleteStarredQuery
    intent: Unstar a query
    question: How do I remove a query from my starred list?
  phrasing_ops: 5
  slug: axiom-co-starred-queries-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Scoped API tokens used to authenticate requests.
  name: Axiom Tokens API
  phrasing_intents:
  - id: getTokens
    intent: List API tokens
    question: Which API tokens exist in my organization?
  - id: createToken
    intent: Create an API token
    question: How do I create a scoped ingest-only API token?
  - id: getToken
    intent: Get an API token
    question: What scopes does a particular API token have?
  - id: deleteToken
    intent: Delete an API token
    question: How do I revoke an API token we no longer use?
  - id: regenerateToken
    intent: Regenerate an API token's secret
    question: How do I rotate the secret of an existing API token?
  phrasing_ops: 5
  slug: axiom-co-tokens-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Current user and organization members.
  name: Axiom Users API
  phrasing_intents:
  - id: getCurrentUserV1
    intent: Get the current user (v1)
    question: Which user does my API key belong to, v1?
  - id: getV2User
    intent: Get the current user
    question: Who am I logged in as on the v2 API?
  - id: getV2Users
    intent: List organization members
    question: Who are the other members of my organization?
  - id: getV2UsersById
    intent: Get an organization member
    question: How do I look up one user by ID?
  - id: deleteV2UsersById
    intent: Remove a member from the organization
    question: How do I remove someone from my organization?
  phrasing_ops: 5
  slug: axiom-co-users-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: Derived fields computed from an APL expression at query time.
  name: Axiom Virtual Fields API
  phrasing_intents:
  - id: getVirtualFields
    intent: List a dataset's virtual fields
    question: What virtual fields are defined on a dataset?
  - id: createVirtualField
    intent: Create a virtual field
    question: How do I create a computed field from an APL expression?
  - id: getVirtualField
    intent: Get a virtual field
    question: What expression does a particular virtual field use?
  - id: updateVirtualField
    intent: Update a virtual field
    question: Can I change the expression of an existing virtual field?
  - id: deleteVirtualField
    intent: Delete a virtual field
    question: How do I remove a computed field I no longer need?
  phrasing_ops: 5
  slug: axiom-co-virtual-fields-api
- baseURL: https://api.axiom.co
  baseurl_source: declared
  description: The Edge API from Axiom — 3 operation(s) for edge.
  name: Axiom Edge API
  phrasing_intents:
  - id: postV1EdgeQuery
    intent: Run an APL query on the edge deployment
    question: How do I run an APL query against my edge deployment?
  - id: postV1EdgeQueryBatch
    intent: Run a batch of edge queries
    question: Can I send several APL queries to the edge in one request?
  - id: postV1EdgeMetrics
    intent: Run an MPL query on the edge deployment
    question: How do I run an MPL query against the edge deployment?
  phrasing_ops: 3
  slug: axiom-co-edge-api
- baseURL: https://api.axiom.co
  baseurl_source: declared
  description: The Groups API from Axiom — 2 operation(s) for groups.
  name: Axiom Groups API
  phrasing_intents:
  - id: getGroups
    intent: List log groups
    question: Which log groups exist in my account?
  - id: postGroups
    intent: Create a log group
    question: How do I create a new log group?
  - id: getGroupsById
    intent: Retrieve a log group
    question: What are the details of one log group?
  - id: putGroupsById
    intent: Update a log group
    question: How do I rename or edit a log group?
  - id: deleteGroupsById
    intent: Delete a log group
    question: How do I delete a log group?
  phrasing_ops: 5
  slug: axiom-co-groups-api
- baseURL: https://api.axiom.co
  baseurl_source: declared
  description: The Mapfields API from Axiom — 1 operation(s) for mapfields.
  name: Axiom Mapfields API
  phrasing_intents:
  - id: getMapfields
    intent: List map fields
    question: Which map fields are defined for my datasets?
  - id: postMapfields
    intent: Create a map field
    question: How do I add a new map field for my logs?
  - id: putMapfields
    intent: Replace the map fields list
    question: How do I overwrite the entire list of map fields?
  - id: deleteMapfields
    intent: Delete map fields
    question: How do I remove map fields I no longer need?
  phrasing_ops: 4
  slug: axiom-co-mapfields-api
- baseURL: https://api.axiom.co
  baseurl_source: declared
  description: The Roles API from Axiom — 2 operation(s) for roles.
  name: Axiom Roles API
  phrasing_intents:
  - id: getRoles
    intent: List all roles
    question: What roles exist in my Axiom account?
  - id: postRoles
    intent: Create a role
    question: How do I create a new role for my team?
  - id: getRolesById
    intent: Retrieve a role
    question: How do I look up one role by ID?
  - id: putRolesById
    intent: Update a role
    question: How do I change the permissions of an existing role?
  - id: deleteRolesById
    intent: Delete a role
    question: How do I delete a role I no longer need?
  phrasing_ops: 5
  slug: axiom-co-roles-api
- baseURL: https://api.axiom.co
  baseurl_source: declared
  description: The Views API from Axiom — 2 operation(s) for views.
  name: Axiom Views API
  phrasing_intents:
  - id: getViews
    intent: List saved views
    question: Which saved views do I have in Axiom?
  - id: createView
    intent: Create a saved view
    question: How do I save a query as a view?
  - id: getView
    intent: Retrieve a saved view
    question: How do I open one saved view?
  - id: updateView
    intent: Update a saved view
    question: Can I edit a saved view?
  - id: deleteView
    intent: Delete a saved view
    question: How do I delete a saved view?
  phrasing_ops: 5
  slug: axiom-co-views-api
- description: Axiom's hosted remote Model Context Protocol server (HTTP transport) at mcp.axiom.co, OAuth-protected per RFC 9728, for querying datasets with APL from agents.
  name: Axiom MCP Server
  slug: axiom-co-mcp-server
- baseURL: https://api.axiom.co/v2/
  baseurl_source: declared
  description: The labels API from Axiom — 3 operation(s) for labels.
  name: Axiom Labels API
  slug: axiom-co-labels-api
- baseURL: https://api.axiom.co/v2/
  baseurl_source: declared
  description: The orgs API from Axiom — 3 operation(s) for orgs.
  name: Axiom Orgs API
  slug: axiom-co-orgs-api
- baseURL: https://api.axiom.co/v2/
  baseurl_source: declared
  description: The rbac API from Axiom — 4 operation(s) for rbac.
  name: Axiom Rbac API
  slug: axiom-co-rbac-api
- baseURL: https://api.axiom.co/v2/
  baseurl_source: declared
  description: The starred API from Axiom — 2 operation(s) for starred.
  name: Axiom Starred API
  slug: axiom-co-starred-api
- baseURL: https://api.axiom.co/v2/
  baseurl_source: declared
  description: The vfields API from Axiom — 2 operation(s) for vfields.
  name: Axiom Vfields API
  slug: axiom-co-vfields-api
artifact_total: 91
asyncapis:
- description: 'Axiom delivers monitor-triggered alerts to user-configured HTTP endpoints via the Custom Webhook Notifier. A monitor (match, threshold, or anomaly) runs a periodic query over event data, and when its '
  name: Axiom Custom Webhook Notifier
  slug: axiom-co-custom-webhook-asyncapi
collections:
- collection_type: open
  name: Axiom Annotations API
  slug: open-axiom-co-annotations-api
- collection_type: open
  name: Axiom Annotations Dashboards API
  slug: open-axiom-co-dashboards-api
- collection_type: open
  name: Axiom Annotations Datasets API
  slug: open-axiom-co-datasets-api
- collection_type: open
  name: Axiom Annotations Fields API
  slug: open-axiom-co-fields-api
- collection_type: open
  name: Axiom Annotations Ingest API
  slug: open-axiom-co-ingest-api
- collection_type: open
  name: Axiom Annotations Monitors API
  slug: open-axiom-co-monitors-api
- collection_type: open
  name: Axiom Annotations Notifiers API
  slug: open-axiom-co-notifiers-api
- collection_type: open
  name: Axiom Annotations Organizations API
  slug: open-axiom-co-organizations-api
- collection_type: open
  name: Axiom Annotations Query API
  slug: open-axiom-co-query-api
- collection_type: open
  name: Axiom Annotations Starred Queries API
  slug: open-axiom-co-starred-queries-api
- collection_type: open
  name: Axiom Annotations Tokens API
  slug: open-axiom-co-tokens-api
- collection_type: open
  name: Axiom Annotations Users API
  slug: open-axiom-co-users-api
- collection_type: open
  name: Axiom Annotations Virtual Fields API
  slug: open-axiom-co-virtual-fields-api
- collection_type: open
  name: Axiom API
  slug: open-axiom-co
common:
- group: build
  href: https://artifacts.apis.io/axiom-co/packages/axiom-co-packages.yml
  title: ''
  type: SDKs
  url: packages/axiom-co-packages.yml
- group: build
  href: https://artifacts.apis.io/axiom-co/packages/axiom-co-packages.yml
  title: ''
  type: Packages
  url: packages/axiom-co-packages.yml
- group: agent
  href: https://artifacts.apis.io/axiom-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/axiom-co/cli/axiom-co-cli.yml
  title: ''
  type: CLI
  url: cli/axiom-co-cli.yml
- group: operate
  href: https://artifacts.apis.io/axiom-co/changelog/axiom-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/axiom-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/axiom-co/conventions/axiom-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/axiom-co-conventions.yml
- group: other
  href: https://artifacts.apis.io/axiom-co/overlays/axiom-co-annotations-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/axiom-co-annotations-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/axiom-co/llms/axiom-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axiom-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/axiom-co/well-known/axiom-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/axiom-co-security.txt
- group: auth
  href: https://artifacts.apis.io/axiom-co/well-known/axiom-co-play-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/axiom-co-play-security.txt
- group: auth
  href: https://artifacts.apis.io/axiom-co/well-known/axiom-co-auth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/axiom-co-auth-security.txt
- group: auth
  href: https://artifacts.apis.io/axiom-co/well-known/axiom-co-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/axiom-co-api-security.txt
- group: agent
  href: https://artifacts.apis.io/axiom-co/well-known/axiom-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axiom-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/axiom-co/hosts/axiom-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axiom-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/axiom-co/vendors/axiom-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axiom-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axiom.co/terms
- group: operate
  title: ''
  type: Support
  url: https://axiom.co/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.axiom.co
- group: auth
  title: ''
  type: Security
  url: https://axiom.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axiom.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://axiom.co/pricing
- group: start
  title: ''
  type: Login
  url: https://axiom.co/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://axiom.co/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://axiom.co/docs/reference/edge-deployments
- group: start
  title: ''
  type: GettingStarted
  url: https://axiom.co/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/axiom-co/scopes/axiom-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/axiom-co-scopes.yml
- group: auth
  href: https://artifacts.apis.io/axiom-co/security/axiom-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/axiom-co-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/axiom-co/rules/axiom-co-rules.yml
  title: ''
  type: Spectral
  url: rules/axiom-co-rules.yml
- group: design
  href: https://artifacts.apis.io/axiom-co/json-ld/axiom-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axiom-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/axiom-co/vocabulary/axiom-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axiom-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/axiom-co/asyncapi/axiom-co-custom-webhook-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/axiom-co-custom-webhook-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/axiom-co/data-model/axiom-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/axiom-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/axiom-co/errors/axiom-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/axiom-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/axiom-co/conformance/axiom-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axiom-co-conformance.yml
- group: build
  href: https://artifacts.apis.io/axiom-co/integrations/axiom-co-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/axiom-co-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/axiom-co/capabilities/axiom-co-capability-edges.yml
  title: Axiom Business Capability Map
  type: CapabilityMap
  url: capabilities/axiom-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/axiom-co/agentic-access/axiom-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axiom-co-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/axiom-co/security/axiom-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axiom-co-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/axiom-co/authentication/axiom-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axiom-co-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/axiomhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/axiomhq
- group: company
  title: ''
  type: Website
  url: https://axiom.co/
- group: docs
  title: ''
  type: Documentation
  url: https://axiom.co/docs
- group: commercial
  href: https://artifacts.apis.io/axiom-co/plans/axiom-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axiom-co-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/axiom-co/rate-limits/axiom-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/axiom-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/axiom-co/finops/axiom-co-finops.yml
  title: ''
  type: FinOps
  url: finops/axiom-co-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://axiom.co/blog/feed.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/axiomhq/skills
- group: company
  title: ''
  type: Blog
  url: https://axiom.co/blog
- group: company
  title: ''
  type: Website
  url: https://www.axiom.co/
coverage:
  checked: '2026-12-08'
  detail: No OpenAPI or other machine-readable contract was found at the API host endpoints.
  evidence:
  - status: 404
    url: https://api.axiom.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-02'
description: Axiom is a log management, event data, and observability platform that ingests, stores, and queries large volumes of logs, traces, and events at low cost. Data is loaded into datasets and queried with the Axiom Processing Language (APL). The REST API (base https://api.axiom.co, US region; https://api.eu.axiom.co for EU) exposes ingest, APL query, datasets, fields, annotations, monitors, notifiers, dashboards, virtual fields, starred queries, API tokens, users, and organizations, with v1 and v2 endpoint families and Bearer token authentication.
finops:
- has_sources: true
  method: generated
  name: Axiom Finops
  primary_unit: ''
  service_category: Observability and Log Management
  slug: axiom-co-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/axiom-co.png
json_schemas:
- name: AlertHistory
  property_count: 6
  slug: axiom-co-alert-history
- name: Annotation
  property_count: 8
  slug: axiom-co-annotation
- name: AplQueryRequest
  property_count: 3
  slug: axiom-co-apl-query-request
- name: DashboardResource
  property_count: 13
  slug: axiom-co-dashboard-resource
- name: Dashboard
  property_count: 5
  slug: axiom-co-dashboard
- name: DatasetCreateRequest
  property_count: 2
  slug: axiom-co-dataset-create-request
- name: Dataset
  property_count: 5
  slug: axiom-co-dataset
- name: DatasetUpdateRequest
  property_count: 1
  slug: axiom-co-dataset-update-request
- name: Field
  property_count: 5
  slug: axiom-co-field
- name: Group
  property_count: 5
  slug: axiom-co-group
- name: GroupWithID
  property_count: 6
  slug: axiom-co-group-with-id
- name: IngestStatus
  property_count: 6
  slug: axiom-co-ingest-status
- name: LabelAssignmentResult
  property_count: 2
  slug: axiom-co-label-assignment-result
- name: LabelAssignmentsReplace
  property_count: 2
  slug: axiom-co-label-assignments-replace
- name: LabelDetails
  property_count: 6
  slug: axiom-co-label-details
- name: LabelSummary
  property_count: 5
  slug: axiom-co-label-summary
- name: LabelUpdate
  property_count: 3
  slug: axiom-co-label-update
- name: Monitor
  property_count: 10
  slug: axiom-co-monitor
- name: MonitorWithId
  property_count: 37
  slug: axiom-co-monitor-with-id
- name: NewAnnotation
  property_count: 7
  slug: axiom-co-new-annotation
- name: NewLabel
  property_count: 3
  slug: axiom-co-new-label
- name: Notifier
  property_count: 4
  slug: axiom-co-notifier
- name: Org
  property_count: 14
  slug: axiom-co-org
- name: Organization
  property_count: 4
  slug: axiom-co-organization
- name: PostOrg
  property_count: 2
  slug: axiom-co-post-org
- name: ProvisionOrgResponse
  property_count: 6
  slug: axiom-co-provision-org-response
- name: ProvisionOrg
  property_count: 2
  slug: axiom-co-provision-org
- name: QueryResult
  property_count: 3
  slug: axiom-co-query-result
- name: Role
  property_count: 6
  slug: axiom-co-role
- name: RoleWithID
  property_count: 7
  slug: axiom-co-role-with-id
- name: StarredQuery
  property_count: 5
  slug: axiom-co-starred-query
- name: StarredQueryWithId
  property_count: 7
  slug: axiom-co-starred-query-with-id
- name: TokenCreateRequest
  property_count: 5
  slug: axiom-co-token-create-request
- name: TokenCreated
  property_count: 7
  slug: axiom-co-token-created
- name: Token
  property_count: 6
  slug: axiom-co-token
- name: UpdateOrg
  property_count: 1
  slug: axiom-co-update-org
- name: User
  property_count: 4
  slug: axiom-co-user
- name: View
  property_count: 8
  slug: axiom-co-view
- name: VirtualField
  property_count: 6
  slug: axiom-co-virtual-field
- name: VirtualFieldWithId
  property_count: 7
  slug: axiom-co-virtual-field-with-id
jsonld:
- class_count: 18
  name: Axiom Co Context
  property_count: 45
  slug: axiom-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.axiom.co over HTTP.
  name: Axiom MCP Server
  slug: axiom
modified: '2026-07-02'
name: Axiom
nav: Providers
network: true
overview: 'Axiom publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Annotations API, Dashboards API, Datasets API, and 21 more. Tagged areas include Observability, Log Management, Event Data, Logs, and Tracing.


  The Axiom catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Axiom''s developer surface includes CLI, changelog, support, pricing, API reference, getting-started guide, authentication, and 43 more developer resources.'
plans:
- name: Axiom Plans Pricing
  plan_count: 3
  slug: axiom-co-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: Axiom Rate Limits
  slug: axiom-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Axiom API Rules
  rule_count: 67
  severity_counts:
    error: 52
    hint: 0
    info: 6
    warn: 9
  slug: axiom-co-rules
scopes:
- name: Axiom Scopes
  scope_count: 44
  slug: axiom-co-scopes
  summary_line: 44 scopes · authorizationCode
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 57.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.02
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 65.7
    discoverability: 85.0
    operational_transparency: 57.1
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/axiom-co/axiom-co-2026-10-11T181759.png
security:
- kind: authentication
  name: Axiom Authentication
  slug: axiom-co-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Axiom Domain Security
  slug: axiom-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Axiom Vulnerability Disclosure
  slug: axiom-co-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-data
  slug: axiom-co-get-data
  url: https://artifacts.apis.io/axiom-co/skills/axiom-co-get-data.md
slug: axiom-co
tags:
- Observability
- Log Management
- Event Data
- Logs
- Tracing
- Analytics
- APL
- Cloud-Native
- Logging
- Monitoring
- Telemetry
website: https://axiom.co/
---
