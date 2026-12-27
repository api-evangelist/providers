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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 205
  human_in_the_loop: 11
  name: Instana Agentic Access
  operation_count: 429
  slug: instana-agentic-access
  summary_line: 429 operations · 205 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Action Catalog API from Instana — 5 operation(s) for action catalog.
  name: Instana Action Catalog API
  slug: instana-action-catalog-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Action History API from Instana — 2 operation(s) for action history.
  name: Instana Action History API
  slug: instana-action-history-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The AI Management API from Instana — 4 operation(s) for ai management.
  name: Instana AI Management API
  slug: instana-ai-management-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Apdex Report API from Instana — 1 operation(s) for apdex report.
  name: Instana Apdex Report API
  slug: instana-apdex-report-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Apdex Settings API from Instana — 3 operation(s) for apdex settings.
  name: Instana Apdex Settings API
  slug: instana-apdex-settings-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'API Tokens are unique strings that are used to authenticate and authorize access to the API. These are used to secure API endpoints and ensure that only authorized users can access certain functions. '
  name: Instana API Token API
  slug: instana-api-token-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The API endpoints of this group can be used to manage Application alert configurations. ## Parameters: - **id:** ID of the application alert config which needs to be updated. - **name:** Name for the '
  name: Instana Application Alert Configuration API
  slug: instana-application-alert-configuration-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The API endpoints of this group expose our analyze functionality. It includes: **Grouped Metrics** Two group endpoints to retrieve metrics for traces and calls. **List of traces and its detailed infor'
  name: Instana Application Analyze API
  slug: instana-application-analyze-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The endpoints of this group retrieve all available resources to query application metrics. It includes: **Catalog for Application Tags** Showing a list of tags which is used for building a query in va'
  name: Instana Application Catalog API
  slug: instana-application-catalog-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The endpoints of this group retrieve the metrics for defined applications, discovered services and endpoints. ### Mandatory Parameters **metrics** A list of metric objects that define which metric sho'
  name: Instana Application Metrics API
  slug: instana-application-metrics-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The API endpoints of this group provides insights into resources created and discovered. It includes: **Application Perspectives** Returns a list of predefined application perspectives, offering an or'
  name: Instana Application Resources API
  slug: instana-application-resources-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The API endpoints of this group provides a way to create, read, update, delete (CRUD) for various configuration settings. It includes: **Application Perspectives Configuration** Set of APIs which perf'
  name: Instana Application Settings API
  slug: instana-application-settings-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Application Topology API from Instana — 1 operation(s) for application topology.
  name: Instana Application Topology API
  slug: instana-application-topology-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Audit Log API from Instana — 2 operation(s) for audit log.
  name: Instana Audit Log API
  slug: instana-audit-log-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Authentication API from Instana — 4 operation(s) for authentication.
  name: Instana Authentication API
  slug: instana-authentication-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Business Monitoring API from Instana — 5 operation(s) for business monitoring.
  name: Instana Business Monitoring API
  slug: instana-business-monitoring-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: You can use these API endpoints to manage custom dashboards. We recommend that you leverage the `Edit as JSON` feature found within our user interface to construct the desired request payloads. Specif
  name: Instana Custom Dashboards API
  slug: instana-custom-dashboards-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Custom Entities API from Instana — 2 operation(s) for custom entities.
  name: Instana Custom Entities API
  slug: instana-custom-entities-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The End User Monitoring API from Instana — 1 operation(s) for end user monitoring.
  name: Instana End User Monitoring API
  slug: instana-end-user-monitoring-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Event Settings API from Instana — 37 operation(s) for event settings.
  name: Instana Event Settings API
  slug: instana-event-settings-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Events API from Instana — 4 operation(s) for events.
  name: Instana Events API
  slug: instana-events-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The API endpoints of this group can be used to manage Global Application alert configurations. ## Parameters: All parameters and deprecated parameters are similar to Application Alert Configuration ex'
  name: Instana Global Application Alert Configuration API
  slug: instana-global-application-alert-configuration-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: Groups are used to permit individual users to perform specific actions and get visibility to an access scope. Each user can be assigned to multiple groups, every one coming with its associated permiss
  name: Instana Groups API
  slug: instana-groups-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Health API from Instana — 2 operation(s) for health.
  name: Instana Health API
  slug: instana-health-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: Endpoints of this group can be used to list and configure host agents.
  name: Instana Host Agent API
  slug: instana-host-agent-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Infrastructure Alert Configuration API from Instana — 6 operation(s) for infrastructure alert configuration.
  name: Instana Infrastructure Alert Configuration API
  slug: instana-infrastructure-alert-configuration-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'This endpoint group exposes the functions that are used by the Instana **Analyze Infrastructure** dashboards. Two of the endpoints provide a [list of entity types](#operation/getAvailablePlugins) and '
  name: Instana Infrastructure Analyze API
  slug: instana-infrastructure-analyze-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The endpoints of this group retrieve all available resources to query infrastructure metrics.
  name: Instana Infrastructure Catalog API
  slug: instana-infrastructure-catalog-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'This endpoint retrieves the metrics for infrastructure components. ### Mandatory Parameters **plugin:** Plugins are entities'' for which we collect metrics, for example : "Host", "Cassandra node", "Cas'
  name: Instana Infrastructure Metrics API
  slug: instana-infrastructure-metrics-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Infrastructure Resources API from Instana — 5 operation(s) for infrastructure resources.
  name: Instana Infrastructure Resources API
  slug: instana-infrastructure-resources-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Infrastructure Topology API from Instana — 2 operation(s) for infrastructure topology.
  name: Instana Infrastructure Topology API
  slug: instana-infrastructure-topology-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Log Alert Configuration API from Instana — 6 operation(s) for log alert configuration.
  name: Instana Log Alert Configuration API
  slug: instana-log-alert-configuration-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Logging Analyze API from Instana — 1 operation(s) for logging analyze.
  name: Instana Logging Analyze API
  slug: instana-logging-analyze-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: '### Maintenance Windows Maintenance windows allow you to mute alerts. ### Types of Maintenance Configurations **One-Time**: Executed once at a fixed scheduled time, after which the configuration expir'
  name: Instana Maintenance Configuration API
  slug: instana-maintenance-configuration-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Mobile App Analyze API from Instana — 2 operation(s) for mobile app analyze.
  name: Instana Mobile App Analyze API
  slug: instana-mobile-app-analyze-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Mobile App Catalog API from Instana — 3 operation(s) for mobile app catalog.
  name: Instana Mobile App Catalog API
  slug: instana-mobile-app-catalog-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Mobile App Configuration API from Instana — 11 operation(s) for mobile app configuration.
  name: Instana Mobile App Configuration API
  slug: instana-mobile-app-configuration-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Mobile App Metrics API from Instana — 3 operation(s) for mobile app metrics.
  name: Instana Mobile App Metrics API
  slug: instana-mobile-app-metrics-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Policies API from Instana — 3 operation(s) for policies.
  name: Instana Policies API
  slug: instana-policies-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'These APIs can be used to create, update, delete and fetch releases. ## Mandatory Parameters when sending a request: 1. **Create release** - `name` and `start` are mandatory parameters to create a rel'
  name: Instana Releases API
  slug: instana-releases-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Roles API from Instana — 2 operation(s) for roles.
  name: Instana Roles API
  slug: instana-roles-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Service Levels Alert Configuration API from Instana — 6 operation(s) for service levels alert configuration.
  name: Instana Service Levels Alert Configuration API
  slug: instana-service-levels-alert-configuration-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Service Levels Objective(SLO) Configurations API from Instana — 3 operation(s) for service levels objective(slo) configurations.
  name: Instana Service Levels Objective(SLO) Configurations API
  slug: instana-service-levels-objective-slo-configurations-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Service Levels Objective(SLO) Report API from Instana — 1 operation(s) for service levels objective(slo) report.
  name: Instana Service Levels Objective(SLO) Report API
  slug: instana-service-levels-objective-slo-report-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Session Settings API from Instana — 1 operation(s) for session settings.
  name: Instana Session Settings API
  slug: instana-session-settings-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The SLI Report API from Instana — 1 operation(s) for sli report.
  name: Instana SLI Report API
  slug: instana-sli-report-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: '## Deprecated Parameters **tagFilters** The list of tag filters. It is replaced by **tagFilterExpression**'
  name: Instana SLI Settings API
  slug: instana-sli-settings-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The SLO Correction Configurations API from Instana — 2 operation(s) for slo correction configurations.
  name: Instana SLO Correction Configurations API
  slug: instana-slo-correction-configurations-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The SLO Correction Windows API from Instana — 1 operation(s) for slo correction windows.
  name: Instana SLO Correction Windows API
  slug: instana-slo-correction-windows-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The API endpoints of this group can be used to manage alert configurations for Synthetic Monitoring. ## Parameters: - **id:** ID of the alert configuration. - **name:** Name for the synthetic alert co'
  name: Instana Synthetic Alert Configuration API
  slug: instana-synthetic-alert-configuration-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The API endpoints of this group can fetch, update and delete the synthetic endpoint configuration rules. **Note:** There are some following restrictions to use `matchSpecification` parameter for Synth
  name: Instana Synthetic Calls API
  slug: instana-synthetic-calls-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Synthetic Catalog API from Instana — 2 operation(s) for synthetic catalog.
  name: Instana Synthetic Catalog API
  slug: instana-synthetic-catalog-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The endpoints of this group retrieve metrics for Synthetic test results. ### Mandatory Parameters **metrics** A list of metric objects that define which metric should be returned, with the defined agg'
  name: Instana Synthetic Metrics API
  slug: instana-synthetic-metrics-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The API endpoints of this group can be used to manage Synthetic Locations, Synthetic Tests and Synthetic Credentials. ## Synthetic Location Properties: - **id** Unique identifier of the location resou'
  name: Instana Synthetic Settings API
  slug: instana-synthetic-settings-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The endpoints of this group retrieve the results for defined Synthetic tests. **Note on names in TagFilter/TagFilterExpression**: From R243, the name used in a TagFilter or a TagFilterExpression has t'
  name: Instana Synthetic Test Playback Results API
  slug: instana-synthetic-test-playback-results-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Teams API from Instana — 2 operation(s) for teams.
  name: Instana Teams API
  slug: instana-teams-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Usage API from Instana — 5 operation(s) for usage.
  name: Instana Usage API
  slug: instana-usage-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The User API from Instana — 7 operation(s) for user.
  name: Instana User API
  slug: instana-user-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: 'The following four endpoints expose our analyze functionality. ## Mandatory Parameters : **type** **group (only for group Endpoints)** It is mandatory to select a tag by which the beacons are grouped '
  name: Instana Website Analyze API
  slug: instana-website-analyze-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The endpoints of this group retrieve all available resources to query website metrics.
  name: Instana Website Catalog API
  slug: instana-website-catalog-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Website Configuration API from Instana — 10 operation(s) for website configuration.
  name: Instana Website Configuration API
  slug: instana-website-configuration-api
- baseURL: https://{unit}-{tenant}.instana.io
  baseurl_source: declared
  description: The Website Metrics API from Instana — 3 operation(s) for website metrics.
  name: Instana Website Metrics API
  slug: instana-website-metrics-api
artifact_total: 302
collections:
- collection_type: open
  name: Instana REST API documentation Action Catalog API
  slug: open-instana-action-catalog-api
- collection_type: open
  name: Instana REST API documentation Action History API
  slug: open-instana-action-history-api
- collection_type: open
  name: Instana REST API documentation AI Management API
  slug: open-instana-ai-management-api
- collection_type: open
  name: Instana REST API documentation Apdex Report API
  slug: open-instana-apdex-report-api
- collection_type: open
  name: Instana REST API documentation Apdex Settings API
  slug: open-instana-apdex-settings-api
- collection_type: open
  name: Instana REST API documentation API Token API
  slug: open-instana-api-token-api
- collection_type: open
  name: Instana REST API documentation Application Alert Configuration API
  slug: open-instana-application-alert-configuration-api
- collection_type: open
  name: Instana REST API documentation Application Analyze API
  slug: open-instana-application-analyze-api
- collection_type: open
  name: Instana REST API documentation Application Catalog API
  slug: open-instana-application-catalog-api
- collection_type: open
  name: Instana REST API documentation Application Metrics API
  slug: open-instana-application-metrics-api
- collection_type: open
  name: Instana REST API documentation Application Resources API
  slug: open-instana-application-resources-api
- collection_type: open
  name: Instana REST API documentation Application Settings API
  slug: open-instana-application-settings-api
- collection_type: open
  name: Instana REST API documentation Application Topology API
  slug: open-instana-application-topology-api
- collection_type: open
  name: Instana REST API documentation Audit Log API
  slug: open-instana-audit-log-api
- collection_type: open
  name: Instana REST API documentation Authentication API
  slug: open-instana-authentication-api
- collection_type: open
  name: Instana REST API documentation Business Monitoring API
  slug: open-instana-business-monitoring-api
- collection_type: open
  name: Instana REST API documentation Custom Dashboards API
  slug: open-instana-custom-dashboards-api
- collection_type: open
  name: Instana REST API documentation Custom Entities API
  slug: open-instana-custom-entities-api
- collection_type: open
  name: Instana REST API documentation End User Monitoring API
  slug: open-instana-end-user-monitoring-api
- collection_type: open
  name: Instana REST API documentation Event Settings API
  slug: open-instana-event-settings-api
- collection_type: open
  name: Instana REST API documentation Events API
  slug: open-instana-events-api
- collection_type: open
  name: Instana REST API documentation Global Application Alert Configuration API
  slug: open-instana-global-application-alert-configuration-api
- collection_type: open
  name: Instana REST API documentation Groups API
  slug: open-instana-groups-api
- collection_type: open
  name: Instana REST API documentation Health API
  slug: open-instana-health-api
- collection_type: open
  name: Instana REST API documentation Host Agent API
  slug: open-instana-host-agent-api
- collection_type: open
  name: Instana REST API documentation Infrastructure Alert Configuration API
  slug: open-instana-infrastructure-alert-configuration-api
- collection_type: open
  name: Instana REST API documentation Infrastructure Analyze API
  slug: open-instana-infrastructure-analyze-api
- collection_type: open
  name: Instana REST API documentation Infrastructure Catalog API
  slug: open-instana-infrastructure-catalog-api
- collection_type: open
  name: Instana REST API documentation Infrastructure Metrics API
  slug: open-instana-infrastructure-metrics-api
- collection_type: open
  name: Instana REST API documentation Infrastructure Resources API
  slug: open-instana-infrastructure-resources-api
- collection_type: open
  name: Instana REST API documentation Infrastructure Topology API
  slug: open-instana-infrastructure-topology-api
- collection_type: open
  name: Instana REST API documentation Log Alert Configuration API
  slug: open-instana-log-alert-configuration-api
- collection_type: open
  name: Instana REST API documentation Logging Analyze API
  slug: open-instana-logging-analyze-api
- collection_type: open
  name: Instana REST API documentation Maintenance Configuration API
  slug: open-instana-maintenance-configuration-api
- collection_type: open
  name: Instana REST API documentation Mobile App Analyze API
  slug: open-instana-mobile-app-analyze-api
- collection_type: open
  name: Instana REST API documentation Mobile App Catalog API
  slug: open-instana-mobile-app-catalog-api
- collection_type: open
  name: Instana REST API documentation Mobile App Configuration API
  slug: open-instana-mobile-app-configuration-api
- collection_type: open
  name: Instana REST API documentation Mobile App Metrics API
  slug: open-instana-mobile-app-metrics-api
- collection_type: open
  name: Instana REST API documentation Policies API
  slug: open-instana-policies-api
- collection_type: open
  name: Instana REST API documentation Releases API
  slug: open-instana-releases-api
- collection_type: open
  name: Instana REST API documentation Roles API
  slug: open-instana-roles-api
- collection_type: open
  name: Instana REST API documentation Service Levels Alert Configuration API
  slug: open-instana-service-levels-alert-configuration-api
- collection_type: open
  name: Instana REST API documentation Service Levels Objective(SLO) Configurations API
  slug: open-instana-service-levels-objective-slo-configurations-api
- collection_type: open
  name: Instana REST API documentation Service Levels Objective(SLO) Report API
  slug: open-instana-service-levels-objective-slo-report-api
- collection_type: open
  name: Instana REST API documentation Session Settings API
  slug: open-instana-session-settings-api
- collection_type: open
  name: Instana REST API documentation SLI Report API
  slug: open-instana-sli-report-api
- collection_type: open
  name: Instana REST API documentation SLI Settings API
  slug: open-instana-sli-settings-api
- collection_type: open
  name: Instana REST API documentation SLO Correction Configurations API
  slug: open-instana-slo-correction-configurations-api
- collection_type: open
  name: Instana REST API documentation SLO Correction Windows API
  slug: open-instana-slo-correction-windows-api
- collection_type: open
  name: Instana REST API documentation Synthetic Alert Configuration API
  slug: open-instana-synthetic-alert-configuration-api
- collection_type: open
  name: Instana REST API documentation Synthetic Calls API
  slug: open-instana-synthetic-calls-api
- collection_type: open
  name: Instana REST API documentation Synthetic Catalog API
  slug: open-instana-synthetic-catalog-api
- collection_type: open
  name: Instana REST API documentation Synthetic Metrics API
  slug: open-instana-synthetic-metrics-api
- collection_type: open
  name: Instana REST API documentation Synthetic Settings API
  slug: open-instana-synthetic-settings-api
- collection_type: open
  name: Instana REST API documentation Synthetic Test Playback Results API
  slug: open-instana-synthetic-test-playback-results-api
- collection_type: open
  name: Instana REST API documentation Teams API
  slug: open-instana-teams-api
- collection_type: open
  name: Instana REST API documentation Usage API
  slug: open-instana-usage-api
- collection_type: open
  name: Instana REST API documentation User API
  slug: open-instana-user-api
- collection_type: open
  name: Instana REST API documentation Website Analyze API
  slug: open-instana-website-analyze-api
- collection_type: open
  name: Instana REST API documentation Website Catalog API
  slug: open-instana-website-catalog-api
- collection_type: open
  name: Instana REST API documentation Website Configuration API
  slug: open-instana-website-configuration-api
- collection_type: open
  name: Instana REST API documentation Website Metrics API
  slug: open-instana-website-metrics-api
- collection_type: open
  name: Instana REST API documentation
  slug: open-instana
common:
- group: agent
  href: https://artifacts.apis.io/instana/agentic-access/instana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instana-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/instana/rules/instana-rules.yml
  title: ''
  type: Spectral
  url: rules/instana-rules.yml
- group: design
  href: https://artifacts.apis.io/instana/json-ld/instana-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/instana-context.jsonld
- group: design
  href: https://artifacts.apis.io/instana/vocabulary/instana-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instana-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/instana/data-model/instana-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instana-data-model.yml
- group: design
  href: https://artifacts.apis.io/instana/conventions/instana-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instana-conventions.yml
- group: auth
  href: https://artifacts.apis.io/instana/security/instana-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/instana-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/instana/lifecycle/instana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instana-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/instana/errors/instana-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instana-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instana/conformance/instana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instana-conformance.yml
- group: agent
  href: https://artifacts.apis.io/instana/llms/instana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instana-llms.txt
- group: build
  href: https://artifacts.apis.io/instana/mcp/instana-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/instana-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/instana/mcp/instana-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/instana-mcp.yml
- group: auth
  href: https://artifacts.apis.io/instana/well-known/instana-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/instana-security.txt
- group: agent
  href: https://artifacts.apis.io/instana/well-known/instana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instana-well-known.yml
- group: other
  href: https://artifacts.apis.io/instana/hosts/instana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instana-hosts.yml
- group: build
  href: https://artifacts.apis.io/instana/integrations/instana-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/instana-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/instana/vendors/instana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instana-vendors.yml
- group: build
  href: https://artifacts.apis.io/instana/packages/instana-packages.yml
  title: ''
  type: SDKs
  url: packages/instana-packages.yml
- group: build
  href: https://artifacts.apis.io/instana/packages/instana-packages.yml
  title: ''
  type: Packages
  url: packages/instana-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ibm.com/search?q=getting%20started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ibm.com/apis/catalog/instana--instana-rest-api/Introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instana
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibm.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibm.com/us-en/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.ibm.com/account/reg/signup?formid=urx-52345
- group: auth
  href: https://artifacts.apis.io/instana/authentication/instana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instana-authentication.yml
- group: operate
  href: https://artifacts.apis.io/instana/rate-limits/instana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/instana-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/instana/finops/instana-finops.yml
  title: ''
  type: FinOps
  url: finops/instana-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/products/instana/pricing
- group: commercial
  href: https://artifacts.apis.io/instana/plans/instana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instana-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/instana/capabilities/instana-capability-edges.yml
  title: Instana Business Capability Map
  type: CapabilityMap
  url: capabilities/instana-capability-edges.yml
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: auth
  href: https://artifacts.apis.io/instana/security/instana-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/instana-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/instana/security/instana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instana-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/instana
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/products/instana
- group: docs
  title: ''
  type: Documentation
  url: https://www.ibm.com/docs/en/instana-observability/current
- group: operate
  title: ''
  type: Support
  url: https://www.ibm.com/mysupport
created: '2024-07-02'
description: Instana is an enterprise observability and application performance monitoring platform that provides automated full-stack visibility and AI-powered APM. Instana offers a public REST API for programmatic access to monitoring data, configurations, and integrations.
finops:
- has_sources: false
  method: generated
  name: Instana Finops
  primary_unit: request
  service_category: API
  slug: instana-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instana.png
json_schemas:
- name: AccessLogResponse
  property_count: 2
  slug: instana-access-log-response
- name: ActionInstanceRequest
  property_count: 7
  slug: instana-action-instance-request
- name: ActionInstance
  property_count: 26
  slug: instana-action-instance
- name: ActionMatch
  property_count: 5
  slug: instana-action-match
- name: Action
  property_count: 10
  slug: instana-action
- name: ActionSearchSpace
  property_count: 4
  slug: instana-action-search-space
- name: AgentConfigurationUpdate
  property_count: 3
  slug: instana-agent-configuration-update
- name: AlertingConfigurationWithLastUpdated
  property_count: 8
  slug: instana-alerting-configuration-with-last-updated
- name: ApdexConfigurationInput
  property_count: 2
  slug: instana-apdex-configuration-input
- name: ApdexConfiguration
  property_count: 4
  slug: instana-apdex-configuration
- name: ApdexReport
  property_count: 4
  slug: instana-apdex-report
- name: ApiCreateGroup
  property_count: 3
  slug: instana-api-create-group
- name: ApiCreateRole
  property_count: 3
  slug: instana-api-create-role
- name: ApiGroup
  property_count: 4
  slug: instana-api-group
- name: ApiRole
  property_count: 4
  slug: instana-api-role
- name: ApiTag
  property_count: 2
  slug: instana-api-tag
- name: ApiTeam
  property_count: 5
  slug: instana-api-team
- name: ApiToken
  property_count: 94
  slug: instana-api-token
- name: ApplicationAlertConfig
  property_count: 21
  slug: instana-application-alert-config
- name: ApplicationAlertConfigWithMetadata
  property_count: 26
  slug: instana-application-alert-config-with-metadata
- name: ApplicationConfig
  property_count: 7
  slug: instana-application-config
- name: ApplicationMetricResult
  property_count: 5
  slug: instana-application-metric-result
- name: ApplicationResult
  property_count: 4
  slug: instana-application-result
- name: AuditLogUiResponse
  property_count: 2
  slug: instana-audit-log-ui-response
- name: BusinessActivity
  property_count: 9
  slug: instana-business-activity
- name: BusinessPerspectiveConfig
  property_count: 4
  slug: instana-business-perspective-config
- name: CallGroupsResult
  property_count: 6
  slug: instana-call-groups-result
- name: ConfigVersion
  property_count: 5
  slug: instana-config-version
- name: CorrectionConfiguration
  property_count: 9
  slug: instana-correction-configuration
- name: Correction
  property_count: 5
  slug: instana-correction
- name: CursorPaginatedBusinessActivityItem
  property_count: 3
  slug: instana-cursor-paginated-business-activity-item
- name: CustomDashboardPreview
  property_count: 4
  slug: instana-custom-dashboard-preview
- name: CustomDashboard
  property_count: 4
  slug: instana-custom-dashboard
- name: CustomDashboardWithUserSpecificInformation
  property_count: 6
  slug: instana-custom-dashboard-with-user-specific-information
- name: CustomEntityModel
  property_count: 6
  slug: instana-custom-entity-model
- name: CustomEntityWithMetadata
  property_count: 4
  slug: instana-custom-entity-with-metadata
- name: DashboardApiToken
  property_count: 2
  slug: instana-dashboard-api-token
- name: EditUser
  property_count: 1
  slug: instana-edit-user
- name: EndpointConfig
  property_count: 5
  slug: instana-endpoint-config
- name: EndpointMetricResult
  property_count: 5
  slug: instana-endpoint-metric-result
- name: EndpointResult
  property_count: 4
  slug: instana-endpoint-result
- name: EventResult
  property_count: 18
  slug: instana-event-result
- name: GeoLocationConfiguration
  property_count: 2
  slug: instana-geo-location-configuration
- name: GetActivities
  property_count: 5
  slug: instana-get-activities
- name: GetApplications
  property_count: 11
  slug: instana-get-applications
- name: GetAvailableMetricsQuery
  property_count: 4
  slug: instana-get-available-metrics-query
- name: GetAvailablePluginsQuery
  property_count: 2
  slug: instana-get-available-plugins-query
- name: GetCallGroups
  property_count: 9
  slug: instana-get-call-groups
- name: GetCombinedMetrics
  property_count: 6
  slug: instana-get-combined-metrics
- name: GetDynamicParameterValues
  property_count: 3
  slug: instana-get-dynamic-parameter-values
- name: GetEndpoints
  property_count: 11
  slug: instana-get-endpoints
- name: GetInfrastructureGroupsQuery
  property_count: 8
  slug: instana-get-infrastructure-groups-query
- name: GetInfrastructureQuery
  property_count: 8
  slug: instana-get-infrastructure-query
- name: GetMetricsResult
  property_count: 7
  slug: instana-get-metrics-result
- name: GetMobileAppBeaconGroups
  property_count: 8
  slug: instana-get-mobile-app-beacon-groups
- name: GetMobileAppBeacons
  property_count: 4
  slug: instana-get-mobile-app-beacons
- name: GetMobileAppMetrics
  property_count: 4
  slug: instana-get-mobile-app-metrics
- name: GetMobileAppMetricsV2
  property_count: 4
  slug: instana-get-mobile-app-metrics-v2
- name: GetPayloadKeysResult
  property_count: 1
  slug: instana-get-payload-keys-result
- name: GetServices
  property_count: 10
  slug: instana-get-services
- name: GetSnapshotsQuery
  property_count: 2
  slug: instana-get-snapshots-query
- name: GetTestResultAnalytic
  property_count: 8
  slug: instana-get-test-result-analytic
- name: GetTestResultList
  property_count: 7
  slug: instana-get-test-result-list
- name: GetTestResult
  property_count: 10
  slug: instana-get-test-result
- name: GetTestSummaryResult
  property_count: 6
  slug: instana-get-test-summary-result
- name: GetTraceGroups
  property_count: 9
  slug: instana-get-trace-groups
- name: GetWebsiteBeaconGroups
  property_count: 8
  slug: instana-get-website-beacon-groups
- name: GetWebsiteBeacons
  property_count: 4
  slug: instana-get-website-beacons
- name: GetWebsiteMetrics
  property_count: 4
  slug: instana-get-website-metrics
- name: GetWebsiteMetricsV2
  property_count: 4
  slug: instana-get-website-metrics-v2
- name: GlobalApplicationAlertConfigWithMetadata
  property_count: 26
  slug: instana-global-application-alert-config-with-metadata
- name: GlobalApplicationsAlertConfig
  property_count: 19
  slug: instana-global-applications-alert-config
- name: GroupMappingOverview
  property_count: 5
  slug: instana-group-mapping-overview
- name: GroupMapping
  property_count: 5
  slug: instana-group-mapping
- name: HealthState
  property_count: 2
  slug: instana-health-state
- name: HttpEndpointConfig
  property_count: 4
  slug: instana-http-endpoint-config
- name: IdentityProviderPatch
  property_count: 1
  slug: instana-identity-provider-patch
- name: InfraAlertConfig
  property_count: 16
  slug: instana-infra-alert-config
- name: InfraAlertConfigWithMetadata
  property_count: 21
  slug: instana-infra-alert-config-with-metadata
- name: InfrastructureEntitiesResult
  property_count: 5
  slug: instana-infrastructure-entities-result
- name: InfrastructureGroupsResult
  property_count: 5
  slug: instana-infrastructure-groups-result
- name: InfrastructureMetricResult
  property_count: 1
  slug: instana-infrastructure-metric-result
- name: InstanaVersionInfo
  property_count: 3
  slug: instana-instana-version-info
- name: InvitationResponse
  property_count: 1
  slug: instana-invitation-response
- name: InvitationResult
  property_count: 2
  slug: instana-invitation-result
- name: Invitation
  property_count: 4
  slug: instana-invitation
- name: IpMaskingConfiguration
  property_count: 1
  slug: instana-ip-masking-configuration
- name: LLMEgressGateway
  property_count: 19
  slug: instana-llmegress-gateway
- name: LogAlertConfig
  property_count: 13
  slug: instana-log-alert-config
- name: LogAlertConfigWithMetadata
  property_count: 18
  slug: instana-log-alert-config-with-metadata
- name: LogVolumeUsageResult
  property_count: 1
  slug: instana-log-volume-usage-result
- name: MaintenanceConfig
  property_count: 4
  slug: instana-maintenance-config
- name: MaintenanceConfigV2
  property_count: 8
  slug: instana-maintenance-config-v2
- name: MaintenanceConfigV2WithStateAndOccurrence
  property_count: 11
  slug: instana-maintenance-config-v2-with-state-and-occurrence
- name: MaintenanceConfigWithLastUpdated
  property_count: 5
  slug: instana-maintenance-config-with-last-updated
- name: ManualServiceConfig
  property_count: 6
  slug: instana-manual-service-config
- name: MetricAPIResult
  property_count: 2
  slug: instana-metric-apiresult
- name: MetricDescription
  property_count: 6
  slug: instana-metric-description
- name: MetricInstance
  property_count: 6
  slug: instana-metric-instance
- name: MetricsResult
  property_count: 1
  slug: instana-metrics-result
- name: MobileAppAlertConfig
  property_count: 16
  slug: instana-mobile-app-alert-config
- name: MobileAppBeaconGroupsResult
  property_count: 6
  slug: instana-mobile-app-beacon-groups-result
- name: MobileAppBeaconResult
  property_count: 6
  slug: instana-mobile-app-beacon-result
- name: MobileAppMetricResult
  property_count: 1
  slug: instana-mobile-app-metric-result
- name: MobileAppMonitoringBeacon
  property_count: 91
  slug: instana-mobile-app-monitoring-beacon
- name: MobileAppMonitoringMetricDescription
  property_count: 10
  slug: instana-mobile-app-monitoring-metric-description
- name: MobileApp
  property_count: 2
  slug: instana-mobile-app
- name: MonitoringState
  property_count: 5
  slug: instana-monitoring-state
- name: NewApplicationConfig
  property_count: 6
  slug: instana-new-application-config
- name: NewBusinessPerspectiveConfig
  property_count: 3
  slug: instana-new-business-perspective-config
- name: PaginatedResult
  property_count: 4
  slug: instana-paginated-result
- name: PluginResult
  property_count: 2
  slug: instana-plugin-result
- name: Policy
  property_count: 6
  slug: instana-policy
- name: PostSnapshotsResult
  property_count: 2
  slug: instana-post-snapshots-result
- name: Release
  property_count: 4
  slug: instana-release
- name: ReleaseWithMetadata
  property_count: 7
  slug: instana-release-with-metadata
- name: SearchFieldResult
  property_count: 5
  slug: instana-search-field-result
- name: ServiceConfig
  property_count: 6
  slug: instana-service-config
- name: ServiceLevelsAlertConfig
  property_count: 12
  slug: instana-service-levels-alert-config
- name: ServiceLevelseAlertConfigWithMetadata
  property_count: 17
  slug: instana-service-levelse-alert-config-with-metadata
- name: ServiceMap
  property_count: 2
  slug: instana-service-map
- name: ServiceMetricResult
  property_count: 5
  slug: instana-service-metric-result
- name: ServiceResult
  property_count: 4
  slug: instana-service-result
- name: SessionSettings
  property_count: 2
  slug: instana-session-settings
- name: SliConfiguration
  property_count: 5
  slug: instana-sli-configuration
- name: SliConfigurationWithLastUpdated
  property_count: 6
  slug: instana-sli-configuration-with-last-updated
- name: SliReport
  property_count: 7
  slug: instana-sli-report
- name: SloReport
  property_count: 13
  slug: instana-slo-report
- name: SLOConfigWithRBACTag
  property_count: 10
  slug: instana-sloconfig-with-rbactag
- name: SnapshotItem
  property_count: 8
  slug: instana-snapshot-item
- name: SnapshotResult
  property_count: 1
  slug: instana-snapshot-result
- name: SoftwareVersion
  property_count: 8
  slug: instana-software-version
- name: SourceMapUploadConfig
  property_count: 5
  slug: instana-source-map-upload-config
- name: SourceMapUploadConfigs
  property_count: 2
  slug: instana-source-map-upload-configs
- name: SyntheticAlertConfig
  property_count: 10
  slug: instana-synthetic-alert-config
- name: SyntheticAlertConfigWithMetadata
  property_count: 15
  slug: instana-synthetic-alert-config-with-metadata
- name: SyntheticCallConfig
  property_count: 2
  slug: instana-synthetic-call-config
- name: SyntheticCallWithDefaultsConfig
  property_count: 3
  slug: instana-synthetic-call-with-defaults-config
- name: SyntheticCredential
  property_count: 13
  slug: instana-synthetic-credential
- name: SyntheticDatacenter
  property_count: 13
  slug: instana-synthetic-datacenter
- name: SyntheticLocation
  property_count: 15
  slug: instana-synthetic-location
- name: SyntheticTestCICDItem
  property_count: 12
  slug: instana-synthetic-test-cicditem
- name: SyntheticTest
  property_count: 25
  slug: instana-synthetic-test
- name: SyntheticTestUpdate
  property_count: 12
  slug: instana-synthetic-test-update
- name: TagCatalog
  property_count: 2
  slug: instana-tag-catalog
- name: Tag
  property_count: 9
  slug: instana-tag
- name: TestResultDetailData
  property_count: 9
  slug: instana-test-result-detail-data
- name: TestResultListResult
  property_count: 4
  slug: instana-test-result-list-result
- name: Topology
  property_count: 2
  slug: instana-topology
- name: TraceActivityTreeNodeDetails
  property_count: 16
  slug: instana-trace-activity-tree-node-details
- name: TraceDownloadResult
  property_count: 6
  slug: instana-trace-download-result
- name: TraceGroupsResult
  property_count: 6
  slug: instana-trace-groups-result
- name: UsageResult
  property_count: 2
  slug: instana-usage-result
- name: UserBasicResult
  property_count: 3
  slug: instana-user-basic-result
- name: UserResult
  property_count: 6
  slug: instana-user-result
- name: UsersResult
  property_count: 2
  slug: instana-users-result
- name: ValidatedAlertingConfiguration
  property_count: 11
  slug: instana-validated-alerting-configuration
- name: ValidatedMaintenanceConfigV2WithStateAndOccurrence
  property_count: 13
  slug: instana-validated-maintenance-config-v2-with-state-and-occurrence
- name: ValidatedMaintenanceConfigWithStatus
  property_count: 7
  slug: instana-validated-maintenance-config-with-status
- name: WebsiteAlertConfig
  property_count: 16
  slug: instana-website-alert-config
- name: WebsiteAlertConfigWithMetadata
  property_count: 21
  slug: instana-website-alert-config-with-metadata
- name: WebsiteBeaconGroupsResult
  property_count: 6
  slug: instana-website-beacon-groups-result
- name: WebsiteBeaconResult
  property_count: 6
  slug: instana-website-beacon-result
- name: WebsiteMonitoringBeacon
  property_count: 105
  slug: instana-website-monitoring-beacon
- name: WebsiteMonitoringMetricDescription
  property_count: 9
  slug: instana-website-monitoring-metric-description
- name: Website
  property_count: 3
  slug: instana-website
- name: WithMetadata
  property_count: 21
  slug: instana-with-metadata
jsonld:
- class_count: 120
  name: Instana Context
  property_count: 345
  slug: instana-context
layout: provider
mcp_servers:
- description: IBM Instana's open-source (Apache-2.0) MCP server bridging MCP clients to the Instana REST API. Supports Streamable HTTP and stdio transports, but the user runs it themselves against their own Instana
  name: Instana MCP Server
  slug: instana-mcp-server
modified: '2026-08-21'
name: Instana
nav: Providers
network: true
overview: 'Instana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including Action Catalog API, Action History API, AI Management API, and 59 more. Tagged areas include APM, Infrastructure, Monitoring, Observability, and Tracing.


  The Instana catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Instana''s developer surface includes getting-started guide, signup flow, authentication, pricing, documentation, support, and 33 more developer resources.'
plans:
- name: Instana Plans Pricing
  plan_count: 7
  slug: instana-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Instana Rate Limits
  slug: instana-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Instana API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 13
  slug: instana-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.72
  coverage:
    artifact_dirs: 32
    catalog_earned: 76.8
    catalog_earned_first_party: 12.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 53.5
    discoverability: 81.7
    operational_transparency: 19.0
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 62
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/instana/instana-2026-06-20T183421.png
security:
- kind: authentication
  name: Instana Authentication
  slug: instana-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Instana Domain Security
  slug: instana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Instana Vulnerability Disclosure
  slug: instana-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: instana
tags:
- APM
- Infrastructure
- Monitoring
- Observability
- Tracing
website: https://www.ibm.com/products/instana
---
