---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 3
  name: Microsoft Sentinel Agentic Access
  operation_count: 95
  slug: microsoft-sentinel-agentic-access
  summary_line: 95 operations · 49 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: The Bookmarks API from Microsoft Sentinel — 1 operation(s) for bookmarks.
  name: Microsoft Sentinel Bookmarks API
  phrasing_intents:
  - id: Bookmarks_List
    intent: List bookmarks in a workspace
    question: Which bookmarks have I saved in my Sentinel workspace?
  - id: Bookmarks_Get
    intent: Get a bookmark
    question: How do I read one saved bookmark?
  - id: Bookmarks_CreateOrUpdate
    intent: Create or update a bookmark
    question: How do I save a bookmark in Sentinel?
  - id: Bookmarks_Delete
    intent: Delete a bookmark
    question: How do I remove a bookmark I saved?
  phrasing_ops: 4
  slug: microsoft-sentinel-bookmarks-api
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: The Incidents API from Microsoft Sentinel — 2 operation(s) for incidents.
  name: Microsoft Sentinel Incidents API
  phrasing_intents:
  - id: Incidents_List
    intent: List incidents in a Sentinel workspace
    question: What security incidents have been opened in my Sentinel workspace?
  - id: Incidents_Get
    intent: Get a Sentinel incident
    question: How do I see the details of one security incident?
  - id: Incidents_CreateOrUpdate
    intent: Create or update a Sentinel incident
    question: How do I open a new incident in Sentinel?
  - id: Incidents_Delete
    intent: Delete a Sentinel incident
    question: How do I close and delete an incident?
  phrasing_ops: 4
  slug: microsoft-sentinel-incidents-api
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: The Alert Rules API from Microsoft Sentinel — 2 operation(s) for alert rules.
  name: Microsoft Sentinel Alert Rules API
  phrasing_intents:
  - id: AlertRules_List
    intent: List alert rules in a workspace
    question: Which alert rules are configured in my Sentinel workspace?
  - id: AlertRules_Get
    intent: Get an alert rule
    question: What kind and conditions does a specific alert rule have?
  - id: AlertRules_CreateOrUpdate
    intent: Create or update an alert rule
    question: How do I create a new detection rule that sends alerts?
  - id: AlertRules_Delete
    intent: Delete an alert rule
    question: How do I delete an alert rule?
  phrasing_ops: 4
  slug: microsoft-sentinel-alert-rules-api
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: The Data Connectors API from Microsoft Sentinel — 1 operation(s) for data connectors.
  name: Microsoft Sentinel Data Connectors API
  phrasing_intents:
  - id: DataConnectors_List
    intent: List data connectors in a workspace
    question: Which data connectors are connected to my Security Insights workspace?
  - id: DataConnectors_Get
    intent: Get a data connector
    question: How do I look up one data connector by its ID?
  - id: DataConnectors_CreateOrUpdate
    intent: Create or update a data connector
    question: How do I connect a new data source to my workspace?
  - id: DataConnectors_Delete
    intent: Delete a data connector
    question: How do I disconnect a data connector from my workspace?
  phrasing_ops: 4
  slug: microsoft-sentinel-data-connectors-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Actions API from Microsoft Sentinel — 2 operation(s) for actions.
  name: Microsoft Sentinel Actions API
  phrasing_intents:
  - id: Actions_ListByAlertRule
    intent: List actions on an alert rule
    question: Which actions are configured on an alert rule?
  - id: Actions_Get
    intent: Get one action on an alert rule
    question: What are the settings of a specific action on an alert rule?
  - id: Actions_CreateOrUpdate
    intent: Create or update an action on an alert rule
    question: How do I add an action to an alert rule?
  - id: Actions_Delete
    intent: Delete an action from an alert rule
    question: How do I stop an action from running on an alert rule?
  phrasing_ops: 4
  slug: microsoft-sentinel-actions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Alert Rule Templates API from Microsoft Sentinel — 2 operation(s) for alert rule templates.
  name: Microsoft Sentinel Alert Rule Templates API
  phrasing_intents:
  - id: AlertRuleTemplates_List
    intent: List alert rule templates in a workspace
    question: Which alert rule templates are available in my Security Insights workspace?
  - id: AlertRuleTemplates_Get
    intent: Get an alert rule template
    question: What does a specific alert rule template contain?
  phrasing_ops: 2
  slug: microsoft-sentinel-alert-rule-templates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The automationRules API from Microsoft Sentinel — 2 operation(s) for automationrules.
  name: Microsoft Sentinel Automation Rules API
  phrasing_intents:
  - id: AutomationRules_List
    intent: List automation rules in a workspace
    question: Which automation rules are set up in my Sentinel workspace?
  - id: AutomationRules_Get
    intent: Get one automation rule
    question: What conditions and actions does a specific automation rule have?
  - id: AutomationRules_CreateOrUpdate
    intent: Create or update an automation rule
    question: How do I create a new playbook rule that runs on alerts?
  - id: AutomationRules_Delete
    intent: Delete an automation rule
    question: How do I remove a playbook rule I no longer need?
  phrasing_ops: 4
  slug: microsoft-sentinel-automationrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectorDefinitions API from Microsoft Sentinel — 2 operation(s) for connectordefinitions.
  name: Microsoft Sentinel Connector Definitions API
  phrasing_intents:
  - id: DataConnectorDefinitions_List
    intent: List data connector definitions
    question: Which data connector definitions are available in my Sentinel workspace?
  - id: DataConnectorDefinitions_Get
    intent: Get a data connector definition
    question: What kind of data connector is a given definition?
  - id: DataConnectorDefinitions_CreateOrUpdate
    intent: Create or update a data connector definition
    question: How do I create a new data connector definition in Sentinel?
  - id: DataConnectorDefinitions_Delete
    intent: Delete a data connector definition
    question: Can I delete a data connector definition I no longer use?
  phrasing_ops: 4
  slug: microsoft-sentinel-connectordefinitions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContentPackages API from Microsoft Sentinel — 2 operation(s) for contentpackages.
  name: Microsoft Sentinel Content Packages API
  phrasing_intents:
  - id: ContentPackages_List
    intent: List installed content packages
    question: Which content packages are installed in my Sentinel workspace?
  - id: ContentPackages_Get
    intent: Get an installed content package
    question: How do I see the details of one installed content package?
  - id: ContentPackage_Install
    intent: Install a content package
    question: How do I install a new content package into my Sentinel workspace?
  - id: ContentPackage_Uninstall
    intent: Uninstall a content package
    question: How do I remove a content package from my Sentinel workspace?
  phrasing_ops: 4
  slug: microsoft-sentinel-contentpackages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContentProductPackages API from Microsoft Sentinel — 2 operation(s) for contentproductpackages.
  name: Microsoft Sentinel Content Product Packages API
  phrasing_intents:
  - id: ProductPackages_List
    intent: List Sentinel content product packages
    question: Which content product packages are available in my Sentinel workspace?
  - id: ProductPackage_Get
    intent: Get a Sentinel content product package
    question: How do I look up one content package by its ID?
  phrasing_ops: 2
  slug: microsoft-sentinel-contentproductpackages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContentProductTemplates API from Microsoft Sentinel — 2 operation(s) for contentproducttemplates.
  name: Microsoft Sentinel Content Product Templates API
  phrasing_intents:
  - id: ProductTemplates_List
    intent: List content product templates
    question: What content product templates are available in my Sentinel workspace?
  - id: ProductTemplate_Get
    intent: Get a content product template
    question: How do I read one product template by its ID?
  phrasing_ops: 2
  slug: microsoft-sentinel-contentproducttemplates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContentTemplates API from Microsoft Sentinel — 2 operation(s) for contenttemplates.
  name: Microsoft Sentinel Content Templates API
  phrasing_intents:
  - id: ContentTemplates_List
    intent: List content templates in a workspace
    question: Which content templates are installed in my Sentinel workspace?
  - id: ContentTemplate_Get
    intent: Get a content template
    question: How do I view the main template of a content template?
  - id: ContentTemplate_Install
    intent: Install a content template
    question: How do I install a new content template into my workspace?
  - id: ContentTemplate_Delete
    intent: Delete an installed content template
    question: How do I remove a content template I no longer use?
  phrasing_ops: 4
  slug: microsoft-sentinel-contenttemplates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IncidentAlerts API from Microsoft Sentinel — 1 operation(s) for incidentalerts.
  name: Microsoft Sentinel Incident Alerts API
  phrasing_intents:
  - id: Incidents_ListAlerts
    intent: List the alerts in an incident
    question: Which alerts triggered a particular incident?
  phrasing_ops: 1
  slug: microsoft-sentinel-incidentalerts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IncidentBookmarks API from Microsoft Sentinel — 1 operation(s) for incidentbookmarks.
  name: Microsoft Sentinel Incident Bookmarks API
  phrasing_intents:
  - id: Incidents_ListBookmarks
    intent: List bookmarks on an incident
    question: Which bookmarks have been added to a particular incident?
  phrasing_ops: 1
  slug: microsoft-sentinel-incidentbookmarks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IncidentComments API from Microsoft Sentinel — 2 operation(s) for incidentcomments.
  name: Microsoft Sentinel Incident Comments API
  phrasing_intents:
  - id: IncidentComments_List
    intent: List comments on an incident
    question: What comments have been added to a Security Insights incident?
  - id: IncidentComments_Get
    intent: Get a single comment on a Security Insights incident
    question: How do I read one comment left on a Security Insights incident?
  - id: IncidentComments_CreateOrUpdate
    intent: Add or update a comment on a Security Insights incident
    question: How do I add a comment to a Security Insights incident?
  - id: IncidentComments_Delete
    intent: Delete a comment from a Security Insights incident
    question: How do I delete a comment from a Security Insights incident?
  phrasing_ops: 4
  slug: microsoft-sentinel-incidentcomments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IncidentEntities API from Microsoft Sentinel — 1 operation(s) for incidententities.
  name: Microsoft Sentinel Incident Entities API
  phrasing_intents:
  - id: Incidents_ListEntities
    intent: List entities found in an incident
    question: Which entities like IPs, domains or files were found in a Security Insights incident?
  phrasing_ops: 1
  slug: microsoft-sentinel-incidententities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IncidentRelations API from Microsoft Sentinel — 2 operation(s) for incidentrelations.
  name: Microsoft Sentinel Incident Relations API
  phrasing_intents:
  - id: IncidentRelations_List
    intent: List relations on an incident
    question: What relations are attached to a Security Insights incident?
  - id: IncidentRelations_Get
    intent: Get a single relation on an incident
    question: What does one specific relation on a Sentinel incident look like?
  - id: IncidentRelations_CreateOrUpdate
    intent: Add or update a relation on an incident
    question: How do I link another entry to an incident?
  - id: IncidentRelations_Delete
    intent: Remove a relation from an incident
    question: Can I unlink an entry from a Sentinel incident?
  phrasing_ops: 4
  slug: microsoft-sentinel-incidentrelations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IncidentTasks API from Microsoft Sentinel — 2 operation(s) for incidenttasks.
  name: Microsoft Sentinel Incident Tasks API
  phrasing_intents:
  - id: IncidentTasks_List
    intent: List tasks on an incident
    question: What tasks have been assigned to a Security Insights incident?
  - id: IncidentTasks_Get
    intent: Get an incident task
    question: How do I read one task on a Security Insights incident?
  - id: IncidentTasks_CreateOrUpdate
    intent: Create or update an incident task
    question: How do I assign a task to someone on a Security Insights incident?
  - id: IncidentTasks_Delete
    intent: Delete an incident task
    question: How do I remove a task from a Security Insights incident?
  phrasing_ops: 4
  slug: microsoft-sentinel-incidenttasks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The manualTrigger API from Microsoft Sentinel — 2 operation(s) for manualtrigger.
  name: Microsoft Sentinel Manual Trigger API
  phrasing_intents:
  - id: Entities_RunPlaybook
    intent: Run a playbook on an entity
    question: How do I trigger a playbook on an entity in Sentinel?
  - id: Incidents_RunPlaybook
    intent: Run a playbook on an incident
    question: How do I kick off a playbook directly from a Sentinel incident?
  phrasing_ops: 2
  slug: microsoft-sentinel-manualtrigger-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Metadata API from Microsoft Sentinel — 2 operation(s) for metadata.
  name: Microsoft Sentinel Metadata API
  phrasing_intents:
  - id: Metadata_List
    intent: List metadata in a workspace
    question: What metadata is stored in my Security Insights workspace?
  - id: Metadata_Get
    intent: Get one metadata item
    question: How do I read a single metadata item by name?
  - id: Metadata_Create
    intent: Create a metadata item
    question: How do I add a new metadata item to a workspace?
  - id: Metadata_Update
    intent: Update a metadata item
    question: How do I change the properties of an existing metadata item?
  - id: Metadata_Delete
    intent: Delete a metadata item
    question: Can I remove a metadata item from a workspace?
  phrasing_ops: 5
  slug: microsoft-sentinel-metadata-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Microsoft Sentinel — 1 operation(s) for operations.
  name: Microsoft Sentinel Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Security Insights provider operations
    question: Which operations does the Security Insights resource provider support?
  phrasing_ops: 1
  slug: microsoft-sentinel-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Repositories API from Microsoft Sentinel — 1 operation(s) for repositories.
  name: Microsoft Sentinel Repositories API
  phrasing_intents:
  - id: SourceControl_listRepositories
    intent: List source control repositories in a workspace
    question: Which repositories are connected to my Security Insights workspace?
  phrasing_ops: 1
  slug: microsoft-sentinel-repositories-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Security ML Analytics Settings API from Microsoft Sentinel — 2 operation(s) for security ml analytics settings.
  name: Microsoft Sentinel Security ML Analytics Settings API
  phrasing_intents:
  - id: SecurityMLAnalyticsSettings_List
    intent: List security machine learning analytics settings
    question: Which machine learning analytics settings are configured for my Sentinel workspace?
  - id: SecurityMLAnalyticsSettings_Get
    intent: Get security machine learning analytics settings
    question: What machine learning analytics settings does my Sentinel workspace use?
  - id: SecurityMLAnalyticsSettings_CreateOrUpdate
    intent: Create or update Security ML analytics settings
    question: How do I turn on machine learning analytics for my Sentinel workspace?
  - id: SecurityMLAnalyticsSettings_Delete
    intent: Delete security machine learning analytics settings
    question: Can I remove the machine learning analytics settings from my workspace?
  phrasing_ops: 4
  slug: microsoft-sentinel-security-ml-analytics-settings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SentinelOnboardingStates API from Microsoft Sentinel — 2 operation(s) for sentinelonboardingstates.
  name: Microsoft Sentinel Sentinel Onboarding States API
  phrasing_intents:
  - id: SentinelOnboardingStates_List
    intent: List Sentinel onboarding states
    question: Which Sentinel onboarding states exist in my workspace?
  - id: SentinelOnboardingStates_Get
    intent: Get a Sentinel onboarding state
    question: What is the current Sentinel onboarding state for my workspace?
  - id: SentinelOnboardingStates_Create
    intent: Create a Sentinel onboarding state
    question: How do I create a new Sentinel onboarding state?
  - id: SentinelOnboardingStates_Delete
    intent: Delete a Sentinel onboarding state
    question: Can I delete a Sentinel onboarding state?
  phrasing_ops: 4
  slug: microsoft-sentinel-sentinelonboardingstates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SourceControls API from Microsoft Sentinel — 3 operation(s) for sourcecontrols.
  name: Microsoft Sentinel Source Controls API
  phrasing_intents:
  - id: SourceControls_List
    intent: List source controls in a workspace
    question: Which source controls are connected to my Sentinel workspace?
  - id: SourceControls_Get
    intent: Get a source control
    question: How do I view one source control in my workspace?
  - id: SourceControls_Create
    intent: Connect a source control to a workspace
    question: How do I connect a GitHub or Azure Repos source control to Sentinel?
  - id: SourceControls_Delete
    intent: Disconnect a source control from a workspace
    question: How do I disconnect a source control from Sentinel?
  phrasing_ops: 4
  slug: microsoft-sentinel-sourcecontrols-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WatchlistItems API from Microsoft Sentinel — 2 operation(s) for watchlistitems.
  name: Microsoft Sentinel Watchlist Items API
  phrasing_intents:
  - id: WatchlistItems_List
    intent: List items in a watchlist
    question: What items are in one of my watchlists?
  - id: WatchlistItems_Get
    intent: Get a watchlist item
    question: How do I look up one item in a watchlist?
  - id: WatchlistItems_CreateOrUpdate
    intent: Add or update a watchlist item
    question: How do I add a domain or IP to a watchlist?
  - id: WatchlistItems_Delete
    intent: Delete a watchlist item
    question: How do I remove an item from a watchlist?
  phrasing_ops: 4
  slug: microsoft-sentinel-watchlistitems-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Watchlists API from Microsoft Sentinel — 2 operation(s) for watchlists.
  name: Microsoft Sentinel Watchlists API
  phrasing_intents:
  - id: Watchlists_List
    intent: List watchlists in a workspace
    question: Which watchlists exist in my Sentinel workspace?
  - id: Watchlists_Get
    intent: Get a watchlist
    question: What are the details of one watchlist?
  - id: Watchlists_CreateOrUpdate
    intent: Create or update a watchlist
    question: How do I create a watchlist from a CSV file?
  - id: Watchlists_Delete
    intent: Delete a watchlist
    question: Can I delete a watchlist I no longer use?
  phrasing_ops: 4
  slug: microsoft-sentinel-watchlists-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Threat Intelligence API from Microsoft Sentinel — 7 operation(s) for threat intelligence.
  name: Microsoft Sentinel Threat Intelligence API
  phrasing_intents:
  - id: ThreatIntelligenceIndicator_CreateIndicator
    intent: Add a threat intelligence indicator
    question: How do I add a known malicious IP as a threat intelligence indicator?
  - id: ThreatIntelligenceIndicators_List
    intent: List threat intelligence indicators
    question: What indicators are in my threat intelligence list?
  - id: ThreatIntelligenceIndicator_Get
    intent: Get a threat intelligence indicator
    question: How do I view one threat intelligence indicator by name?
  - id: ThreatIntelligenceIndicator_Create
    intent: Update a threat intelligence indicator
    question: How do I update an existing threat intelligence indicator?
  - id: ThreatIntelligenceIndicator_Delete
    intent: Delete a threat intelligence indicator
    question: How do I remove a threat intelligence indicator?
  - id: ThreatIntelligenceIndicator_AppendTags
    intent: Add tags to a threat intelligence indicator
    question: How do I tag an existing threat intelligence indicator?
  - id: ThreatIntelligenceIndicator_ReplaceTags
    intent: Replace the tags on a threat intelligence indicator
    question: How do I overwrite all tags on a threat intelligence indicator?
  - id: ThreatIntelligenceIndicatorMetrics_List
    intent: Get threat intelligence indicator counts
    question: How many threat intelligence indicators do I have by type or threat type?
  phrasing_ops: 9
  slug: microsoft-sentinel-threat-intelligence-api
artifact_total: 53
collections:
- collection_type: open
  name: Microsoft Sentinel REST AlertRules API
  slug: open-microsoft-sentinel-alertrules-api
- collection_type: open
  name: Microsoft Sentinel REST AlertRules Bookmarks API
  slug: open-microsoft-sentinel-bookmarks-api
- collection_type: open
  name: Microsoft Sentinel REST AlertRules DataConnectors API
  slug: open-microsoft-sentinel-dataconnectors-api
- collection_type: open
  name: Microsoft Sentinel REST AlertRules Incidents API
  slug: open-microsoft-sentinel-incidents-api
- collection_type: open
  name: Microsoft Sentinel REST AlertRules ThreatIntelligence API
  slug: open-microsoft-sentinel-threatintelligence-api
- collection_type: open
  name: Microsoft Sentinel REST API
  slug: open-microsoft-sentinel
common:
- group: design
  href: https://artifacts.apis.io/microsoft-sentinel/rules/microsoft-sentinel-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-sentinel-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-sentinel/json-ld/microsoft-sentinel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-sentinel-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-sentinel/vocabulary/microsoft-sentinel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-sentinel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-sentinel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-sentinel/data-model/microsoft-sentinel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-sentinel-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-sentinel/conventions/microsoft-sentinel-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-sentinel-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-sentinel/conventions/microsoft-sentinel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-sentinel-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-sentinel/lifecycle/microsoft-sentinel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-sentinel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-sentinel/errors/microsoft-sentinel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-sentinel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-sentinel/conformance/microsoft-sentinel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-sentinel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-sentinel/llms/microsoft-sentinel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-sentinel-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-sentinel/mcp/microsoft-sentinel-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-sentinel-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-sentinel/mcp/microsoft-sentinel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-sentinel-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-sentinel/well-known/microsoft-sentinel-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-sentinel-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-sentinel/well-known/microsoft-sentinel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-sentinel-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-sentinel/hosts/microsoft-sentinel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-sentinel-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-sentinel/integrations/microsoft-sentinel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-sentinel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-sentinel/vendors/microsoft-sentinel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-sentinel-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-sentinel/packages/microsoft-sentinel-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-sentinel-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-sentinel/packages/microsoft-sentinel-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-sentinel-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/en-us/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: auth
  href: https://artifacts.apis.io/microsoft-sentinel/scopes/microsoft-sentinel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-sentinel-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-sentinel/plans/microsoft-sentinel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-sentinel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-sentinel/rate-limits/microsoft-sentinel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-sentinel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-sentinel/finops/microsoft-sentinel-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-sentinel-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-sentinel/capabilities/microsoft-sentinel-capability-edges.yml
  title: Microsoft Sentinel Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-sentinel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-sentinel/agentic-access/microsoft-sentinel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-sentinel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-sentinel/security/microsoft-sentinel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-sentinel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-sentinel/authentication/microsoft-sentinel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-sentinel-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/microsoft-sentinel/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/sentinel/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/microsoft-sentinel/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/sentinel/quickstart-onboard
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/active-directory/develop/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=MicrosoftSentinelBlog
- group: commercial
  href: https://artifacts.apis.io/microsoft-sentinel/terms/microsoft-sentinel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-sentinel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-sentinel/eligibility/microsoft-sentinel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-sentinel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-sentinel/ai-preferences/microsoft-sentinel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-sentinel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-sentinel/data-license/microsoft-sentinel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-sentinel-data-license.yml
created: '2024-01-01'
description: Microsoft Sentinel is a cloud-native security information and event management (SIEM) and security orchestration, automation, and response (SOAR) solution. It provides REST APIs for managing incidents, analytics rules, threat intelligence, and automation playbooks.
finops:
- has_sources: true
  method: derived
  name: Microsoft Sentinel Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-sentinel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-sentinel.png
json_schemas:
- name: GenericList
  property_count: 1
  slug: microsoft-sentinel-generic-list
- name: GenericObject
  property_count: 0
  slug: microsoft-sentinel-generic-object
- name: ThreatIntelligenceAppendTags
  property_count: 1
  slug: microsoft-sentinel-threat-intelligence-append-tags
- name: ThreatIntelligenceFilteringCriteria
  property_count: 13
  slug: microsoft-sentinel-threat-intelligence-filtering-criteria
- name: ThreatIntelligenceIndicatorModel
  property_count: 7
  slug: microsoft-sentinel-threat-intelligence-indicator-model
- name: ThreatIntelligenceInformationList
  property_count: 2
  slug: microsoft-sentinel-threat-intelligence-information-list
- name: ThreatIntelligenceInformation
  property_count: 6
  slug: microsoft-sentinel-threat-intelligence-information
- name: ThreatIntelligenceMetricsList
  property_count: 1
  slug: microsoft-sentinel-threat-intelligence-metrics-list
jsonld:
- class_count: 1
  name: Microsoft Sentinel Context
  property_count: 1
  slug: microsoft-sentinel-context
layout: provider
mcp_servers:
- description: Remote MCP server at sentinel.microsoft.com requiring OAuth; 12 tools listed.
  name: Microsoft Sentinel MCP server
  slug: microsoft-sentinel-mcp-server
modified: '2026-05-19'
name: Microsoft Sentinel
nav: Providers
network: true
overview: 'Microsoft Sentinel publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Bookmarks API, Incidents API, Alert Rules API, and 25 more. Tagged areas include Microsoft, Security, SIEM, SOAR, and Threat Detection.


  The Microsoft Sentinel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Sentinel''s developer surface includes changelog, authentication, developer portal, documentation, pricing, getting-started guide, support, and 40 more developer resources.'
plans:
- name: Microsoft Sentinel Plans Pricing
  plan_count: 2
  slug: microsoft-sentinel-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 12
  name: Microsoft Sentinel Rate Limits
  slug: microsoft-sentinel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Microsoft Sentinel API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 8
  slug: microsoft-sentinel-rules
scopes:
- name: Microsoft Sentinel Scopes
  scope_count: 1
  slug: microsoft-sentinel-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 55.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.3
  coverage:
    artifact_dirs: 41
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 57.6
    discoverability: 91.7
    operational_transparency: 71.4
  previous_composite: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/microsoft-sentinel/microsoft-sentinel-2026-06-20T185532.png
security:
- kind: authentication
  name: Microsoft Sentinel Authentication
  slug: microsoft-sentinel-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Microsoft Sentinel Domain Security
  slug: microsoft-sentinel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: triage-sentinel-incident
  slug: microsoft-sentinel-triage-incident
  url: https://artifacts.apis.io/microsoft-sentinel/skills/microsoft-sentinel-triage-incident.md
slug: microsoft-sentinel
tags:
- Microsoft
- Security
- SIEM
- SOAR
- Threat Detection
website: https://azure.microsoft.com/en-us/products/microsoft-sentinel/
---
