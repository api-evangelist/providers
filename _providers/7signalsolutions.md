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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote, OAuth-protected Model Context Protocol server that lets Claude, ChatGPT, Microsoft Copilot and other agents query 7SIGNAL Wi-Fi telemetry and Eyeris AI analysis in natural language. The endpoi
  name: 7SIGNAL MCP Server
  slug: 7signal-mcp-server
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Access API from 7SIGNAL — 1 operation(s) for access.
  name: 7SIGNAL Access API
  phrasing_intents:
  - id: access-summary-get-a1b2
    intent: Get a user's access summary
    question: What access has a given user been granted?
  phrasing_ops: 1
  slug: 7signalsolutions-access-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Adapter Driver Report API from 7SIGNAL — 4 operation(s) for adapter driver report.
  name: 7SIGNAL Adapter Driver Report API
  phrasing_intents:
  - id: adapter-driver-report-list
    intent: List adapter-driver roaming performance
    question: Which adapters and drivers have the worst roaming performance across all organizations?
  - id: adapter-driver-report-summary
    intent: Summarize adapter-driver roaming performance
    question: What are the overall summary statistics for adapter-driver roaming?
  - id: adapter-driver-report-org-list
    intent: List adapter-driver roaming for one org
    question: How do adapters and drivers perform for a single organization?
  - id: adapter-driver-report-org-summary
    intent: Summarize adapter-driver roaming for one org
    question: What are the adapter-driver summary stats for one organization?
  phrasing_ops: 4
  slug: 7signalsolutions-adapter-driver-report-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Alert Rules API from 7SIGNAL — 4 operation(s) for alert rules.
  name: 7SIGNAL Alert Rules API
  phrasing_intents:
  - id: list-alert-rules
    intent: List alert rules
    question: Which alert rules exist for a metric in my organization?
  - id: create-alert-rule
    intent: Create an alert rule
    question: How do I alert when a metric crosses a threshold?
  - id: alert-rules-summary
    intent: Summarize alert rules
    question: How many alert rules does my organization have?
  - id: get-alert-rule
    intent: Fetch an alert rule
    question: What metric and threshold does a specific alert rule use?
  - id: update-alert-rule
    intent: Replace an alert rule
    question: How do I change the threshold on an existing alert rule?
  - id: delete-alert-rule
    intent: Delete an alert rule
    question: How do I remove an alert rule I no longer need?
  - id: patch-alert-rule-enabled
    intent: Enable or disable an alert rule
    question: How do I temporarily silence an alert rule without deleting it?
  phrasing_ops: 7
  slug: 7signalsolutions-alert-rules-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The API Keys API from 7SIGNAL — 2 operation(s) for api keys.
  name: 7SIGNAL API Keys API
  phrasing_intents:
  - id: apikeys-get-e5f6
    intent: List API keys
    question: Which API keys exist in my organization?
  - id: apikeys-post-g7h8
    intent: Create an API key
    question: How do I generate a new API key for my Sapphire group?
  - id: apikeys-with-id-get-i9j0
    intent: Get an API key and its permissions
    question: What permissions does a particular API key have?
  - id: apikeys-with-id-delete-k1l2
    intent: Delete an API key
    question: How do I revoke an API key I no longer need?
  phrasing_ops: 4
  slug: 7signalsolutions-api-keys-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Audit API from 7SIGNAL — 1 operation(s) for audit.
  name: 7SIGNAL Audit API
  phrasing_intents:
  - id: agent-audits
    intent: List agent audit entries
    question: Who changed agent settings and when?
  phrasing_ops: 1
  slug: 7signalsolutions-audit-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Authentication API from 7SIGNAL — 1 operation(s) for authentication.
  name: 7SIGNAL Authentication API
  phrasing_intents:
  - id: oauth2-token-endpoint
    intent: Get a JWT bearer token
    question: How do I get a JWT bearer token for the 7SIGNAL API?
  phrasing_ops: 1
  slug: 7signalsolutions-authentication-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Clients API from 7SIGNAL — 1 operation(s) for clients.
  name: 7SIGNAL Clients API
  phrasing_intents:
  - id: sensor-clients
    intent: List sensor clients
    question: Which sensors have been seen on my network recently?
  phrasing_ops: 1
  slug: 7signalsolutions-clients-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The DefaultConfigurations API from 7SIGNAL — 2 operation(s) for defaultconfigurations.
  name: 7SIGNAL Default Configurations API
  phrasing_intents:
  - id: default-configurations-sensors
    intent: List sensor default configurations
    question: Which sensor default configurations can I attach to a service area?
  - id: default-configuration-sensor
    intent: Fetch a sensor default configuration
    question: How do I see the details of one sensor default configuration?
  phrasing_ops: 2
  slug: 7signalsolutions-defaultconfigurations-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Eyeris API from 7SIGNAL — 3 operation(s) for eyeris.
  name: 7SIGNAL Eyeris API
  phrasing_intents:
  - id: eyeris-stream-qp5E
    intent: Run an Eyeris analysis with streaming results
    question: How do I get Eyeris analysis results streamed back as they come in?
  - id: eyeris-client-analysis-post-y7z8
    intent: Request an Eyeris analysis for a time range
    question: How do I ask Eyeris to analyze a client's data for a specific time period?
  - id: eyeris-client-analysis-with-id-get-a9b0
    intent: Get Eyeris analysis results
    question: How do I fetch the results of an Eyeris analysis once it's done?
  phrasing_ops: 3
  slug: 7signalsolutions-eyeris-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Eyes API from 7SIGNAL — 11 operation(s) for eyes.
  name: 7SIGNAL Eyes API
  phrasing_intents:
  - id: eyes-summary
    intent: Summarize registered Eye Agents and Sensors
    question: What Eye Agents and Sensors are registered in my organization?
  - id: eyes-agents
    intent: List Eye Agents
    question: Which Eye Agents are registered in my organization?
  - id: patch-eyes-agents
    intent: Patch several Eye Agents
    question: Can I update multiple Eye Agents in one request?
  - id: eyes-agents-search
    intent: Search Eye Agents
    question: How do I find an Eye Agent by nickname or MAC address?
  - id: eyes-agent
    intent: Get one Eye Agent
    question: What is the status of a specific Eye Agent?
  - id: patch-eyes-agent
    intent: Rename or license an Eye Agent
    question: Can I change the nickname of an Eye Agent?
  - id: delete-eyes-agent
    intent: Delete an Eye Agent
    question: How do I remove an Eye Agent from my organization?
  - id: eyes-sensors
    intent: List Eye Sensors
    question: Which Eye Sensors are registered?
  phrasing_ops: 16
  slug: 7signalsolutions-eyes-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Groups API from 7SIGNAL — 2 operation(s) for groups.
  name: 7SIGNAL Groups API
  phrasing_intents:
  - id: groups-get-m3n4
    intent: List accessible groups
    question: Which groups can I see across my organization?
  - id: groups-with-id-get-o5p6
    intent: Get a group by UUID
    question: How do I look up one group by its UUID?
  phrasing_ops: 2
  slug: 7signalsolutions-groups-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Impact API from 7SIGNAL — 5 operation(s) for impact.
  name: 7SIGNAL Impact API
  phrasing_intents:
  - id: impact-agents
    intent: List per-agent impact over a time range
    question: How much impact did each agent have over a given time period?
  - id: impact-agents-by-status
    intent: Summarize agent impact by status
    question: What is the total agent impact grouped by impacted-minutes status?
  - id: impact-agents-summary
    intent: Summarize overall agent impact
    question: What is the overall agent impact summary for a time range?
  - id: impact-agents-time-series
    intent: Get agent impact over time as a time series
    question: How has agent impact trended over time?
  - id: impact-locations
    intent: List per-location impact over a time range
    question: How much impact did each location have over a given time period?
  phrasing_ops: 5
  slug: 7signalsolutions-impact-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Incidents (Alerting) API from 7SIGNAL — 5 operation(s) for incidents (alerting).
  name: 7SIGNAL Incidents (Alerting) API
  phrasing_intents:
  - id: list-alerting-incidents
    intent: List alert-rule incidents
    question: Which alert rules have fired incidents in my organization?
  - id: list-alerting-incidents-by-rule
    intent: Count incidents per alert rule
    question: How many incidents did each alert rule fire in a time window?
  - id: alerting-incidents-summary
    intent: Summarize alert-rule incidents
    question: What are the total alert-rule incidents across my organization?
  - id: get-alerting-incident
    intent: Fetch an alert-rule incident
    question: What is the status and duration of a specific alert-rule incident?
  - id: resolve-alerting-incident
    intent: Resolve an alert-rule incident
    question: Can I close an active alert-rule incident manually?
  phrasing_ops: 5
  slug: 7signalsolutions-incidents-alerting-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Incidents API from 7SIGNAL — 2 operation(s) for incidents.
  name: 7SIGNAL Incidents API
  phrasing_intents:
  - id: agent-incidents
    intent: List agent incidents over a time period
    question: Which agent incidents happened at a particular location during a date range?
  - id: agent-incident
    intent: Fetch one agent incident
    question: How do I look up a single agent incident by its ID?
  phrasing_ops: 2
  slug: 7signalsolutions-incidents-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Integration Configs API from 7SIGNAL — 4 operation(s) for integration configs.
  name: 7SIGNAL Integration Configs API
  phrasing_intents:
  - id: meraki-integration-config-get
    intent: List Meraki integration configurations
    question: Which organizations have a Meraki integration configured?
  - id: meraki-integration-config-post
    intent: Create a Meraki integration configuration
    question: How do I connect a Meraki organization to 7SIGNAL?
  - id: meraki-integration-config-with-id-get
    intent: Get a Meraki integration configuration
    question: What are the settings of one Meraki integration?
  - id: meraki-integration-config-with-id-put
    intent: Replace a Meraki integration configuration
    question: How do I overwrite all settings of a Meraki integration?
  - id: meraki-integration-config-with-id-delete
    intent: Delete a Meraki integration configuration
    question: How do I disconnect a Meraki organization from 7SIGNAL?
  - id: servicenow-integration-config-get
    intent: List ServiceNow integration configurations
    question: Which ServiceNow integrations are set up for my organization?
  - id: servicenow-integration-config-post
    intent: Create a ServiceNow integration configuration
    question: How do I connect a ServiceNow instance to 7SIGNAL?
  - id: servicenow-integration-config-with-id-get
    intent: Get a ServiceNow integration configuration
    question: What are the settings of one ServiceNow integration?
  phrasing_ops: 11
  slug: 7signalsolutions-integration-configs-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The KPIs API from 7SIGNAL — 11 operation(s) for kpis.
  name: 7SIGNAL KP Is API
  phrasing_intents:
  - id: agent-kpis-all
    intent: Get KPIs for all agents
    question: What are the key performance indicators for every agent in my organization?
  - id: agent-kpis-by-access-point
    intent: Get KPI data per access point
    question: How is every access point in my network performing?
  - id: agent-kpis-by-adapter-drivers
    intent: Get KPI data per agent adapter and driver
    question: Which adapter drivers show the most agent performance issues?
  - id: agent-kpis-by-location
    intent: Get KPIs for agents by location
    question: How do I see KPIs for agents at each location?
  - id: agent-kpis-by-client-capability
    intent: Get KPIs for agents by client capability
    question: What KPIs do agents show for each client capability?
  - id: sensor-kpis-by-organization
    intent: Get sensor KPIs across my organization
    question: What are the sensor KPIs across my whole organization over the last day?
  - id: sensor-kpis-by-access-point
    intent: Get KPIs for sensors by access point
    question: How do I see KPIs for sensors attached to a specific access point?
  - id: sensor-kpis-by-destination-network-band-location
    intent: Get sensor KPIs for a destination target
    question: What do sensors report for a particular destination target by network and location?
  phrasing_ops: 11
  slug: 7signalsolutions-kpis-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Locations API from 7SIGNAL — 4 operation(s) for locations.
  name: 7SIGNAL Locations API
  phrasing_intents:
  - id: agent-locations-get
    intent: List agent locations
    question: Which agent locations exist in my organization?
  - id: agent-locations-post
    intent: Create an agent location
    question: How do I add a new agent location?
  - id: agent-location-get
    intent: Get an agent location
    question: What are the details of one agent location?
  - id: agent-location-put
    intent: Replace an agent location
    question: How do I overwrite an agent location's details?
  - id: agent-location-delete
    intent: Delete an agent location
    question: How do I delete an agent location?
  - id: sensor-locations-get
    intent: List sensor locations
    question: Which sensor locations exist?
  - id: sensor-locations-post
    intent: Create many sensor locations
    question: How do I create several sensor locations in one call?
  - id: sensor-locations-put
    intent: Update many sensor locations
    question: How do I update several sensor locations at once?
  phrasing_ops: 12
  slug: 7signalsolutions-locations-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Network Keys API from 7SIGNAL — 3 operation(s) for network keys.
  name: 7SIGNAL Network Keys API
  phrasing_intents:
  - id: sensor-network-keys
    intent: List sensor network keys
    question: Which wireless network keys are configured on my sensors?
  - id: PathNetworkKeysSensors-post-nk1s2
    intent: Create a sensor network key
    question: How do I create a new wireless network key for a sensor?
  - id: sensor-network-key-templates
    intent: List sensor network key templates
    question: What pre-built network key templates are available for sensors?
  - id: sensor-network-key
    intent: Get a sensor network key
    question: What are the settings of one sensor network key?
  - id: PathNetworkKeysSensor-put-nk3s4
    intent: Replace a sensor network key
    question: How do I fully replace a sensor network key's settings?
  - id: PathNetworkKeysSensor-delete-nk5s6
    intent: Delete a sensor network key
    question: How do I delete a sensor network key?
  phrasing_ops: 6
  slug: 7signalsolutions-network-keys-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Networks API from 7SIGNAL — 4 operation(s) for networks.
  name: 7SIGNAL Networks API
  phrasing_intents:
  - id: agent-networks
    intent: List agent networks
    question: Which agent networks exist in my organization?
  - id: PathNetworksAgents-post-c1d2
    intent: Create agent networks
    question: How do I create an agent network?
  - id: agent-network
    intent: Get an agent network
    question: What is the name and status of one agent network?
  - id: PathNetworksAgent-put-e3f4
    intent: Replace an agent network
    question: How do I rename an existing agent network?
  - id: PathNetworksAgent-delete-g5h6
    intent: Delete an agent network
    question: How do I delete an agent network?
  - id: sensor-networks
    intent: List sensor networks
    question: Which sensor networks are configured?
  - id: PathNetworksSensors-post-n1s2
    intent: Create a sensor network
    question: How do I create a sensor network?
  - id: sensor-network
    intent: Get a sensor network
    question: What settings does a sensor network have?
  phrasing_ops: 10
  slug: 7signalsolutions-networks-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The OnDemandTests API from 7SIGNAL — 31 operation(s) for ondemandtests.
  name: 7SIGNAL On Demand Tests API
  phrasing_intents:
  - id: on-demand-tests-active-tests-list
    intent: List active on-demand tests
    question: Which on-demand tests are running right now on a sensor?
  - id: on-demand-tests-pcap-list
    intent: List packet capture tests
    question: What packet capture tests have been run on a sensor?
  - id: on-demand-tests-pcap
    intent: Capture packets on a sensor
    question: How do I capture packets from a sensor for a set time?
  - id: on-demand-tests-pcap-status
    intent: Get a packet capture's status
    question: Has my packet capture finished?
  - id: on-demand-tests-pcap-file
    intent: Download a packet capture file
    question: How do I download the packets from a capture test?
  - id: on-demand-tests-ping
    intent: Ping an endpoint from a sensor
    question: How do I ping a server from a sensor?
  - id: on-demand-tests-ping-status
    intent: Get a ping test's status
    question: Is my ping test complete?
  - id: on-demand-tests-ping-gateway
    intent: Ping a sensor's default gateway
    question: How do I ping the default gateway of a sensor?
  phrasing_ops: 31
  slug: 7signalsolutions-ondemandtests-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Organizations API from 7SIGNAL — 3 operation(s) for organizations.
  name: 7SIGNAL Organizations API
  phrasing_intents:
  - id: organizations-get-q7r8
    intent: List organizations
    question: Which organizations can I access?
  - id: organizations-with-id-get-s9t0
    intent: Get an organization
    question: What are the details of one organization?
  - id: organizations-with-id-get-features-get-u1v2
    intent: List an organization's features
    question: Which features are mapped to an organization?
  phrasing_ops: 3
  slug: 7signalsolutions-organizations-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Permissions API from 7SIGNAL — 2 operation(s) for permissions.
  name: 7SIGNAL Permissions API
  phrasing_intents:
  - id: permissions-get-w3x4
    intent: List accessible permissions
    question: Which permission keys are available to me?
  - id: permissions-with-id-get-y5z6
    intent: Get a permission by ID
    question: How do I look up one permission by its UUID?
  phrasing_ops: 2
  slug: 7signalsolutions-permissions-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Roles API from 7SIGNAL — 2 operation(s) for roles.
  name: 7SIGNAL Roles API
  phrasing_intents:
  - id: roles-get-a7b8
    intent: List roles
    question: Which roles are available to me?
  - id: roles-with-id-get-c9d0
    intent: Get a role
    question: What does a specific role contain?
  phrasing_ops: 2
  slug: 7signalsolutions-roles-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Scans API from 7SIGNAL — 2 operation(s) for scans.
  name: 7SIGNAL Scans API
  phrasing_intents:
  - id: scans-agents
    intent: Get scan data for an agent
    question: How do I pull scan data collected by a specific agent over a time range?
  - id: scans-sensors
    intent: Get scan data for a sensor
    question: How do I fetch the scan data a sensor collected over a time window?
  phrasing_ops: 2
  slug: 7signalsolutions-scans-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Summaries API from 7SIGNAL — 1 operation(s) for summaries.
  name: 7SIGNAL Summaries API
  phrasing_intents:
  - id: users-summary-get-i7j8
    intent: Get the logged-in user's summary
    question: What does the logged-in user's summary show?
  phrasing_ops: 1
  slug: 7signalsolutions-summaries-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Targets API from 7SIGNAL — 2 operation(s) for targets.
  name: 7SIGNAL Targets API
  phrasing_intents:
  - id: sensor-targets
    intent: List sensor targets
    question: Which web servers and other endpoints am I monitoring?
  - id: sensor-targets-create
    intent: Create a sensor target
    question: How do I add a web server to monitor?
  - id: sensor-target
    intent: Get a sensor target
    question: What are the details of one sensor target?
  - id: sensor-target-update
    intent: Update a sensor target
    question: How do I change the DNS name of a monitored endpoint?
  - id: sensor-target-delete
    intent: Delete a sensor target
    question: How do I stop monitoring an endpoint?
  phrasing_ops: 5
  slug: 7signalsolutions-targets-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Topologies API from 7SIGNAL — 8 operation(s) for topologies.
  name: 7SIGNAL Topologies API
  phrasing_intents:
  - id: agent-topology-locations
    intent: List agent topology locations
    question: Which agent topology locations are available in my organization?
  - id: agent-topology-location
    intent: Get an agent topology location
    question: What is the configuration of a specific agent topology location?
  - id: sensor-topology-locations
    intent: List sensor topology locations
    question: Which sensor topology locations exist in a given location?
  - id: sensor-topology-location
    intent: Get a sensor topology location
    question: What is the configuration of a specific sensor topology location?
  - id: sensor-topology-service-areas
    intent: List sensor topology service areas
    question: Which service areas exist for sensor topology locations?
  - id: sensor-topology-service-area
    intent: Get a sensor topology service area
    question: What is the configuration of a specific sensor topology service area?
  - id: sensor-topology-access-points
    intent: List sensor topology access points
    question: Which sensor topology access points are available?
  - id: sensor-topology-access-point
    intent: Get a sensor topology access point
    question: What is the configuration of a specific sensor topology access point?
  phrasing_ops: 8
  slug: 7signalsolutions-topologies-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Users API from 7SIGNAL — 9 operation(s) for users.
  name: 7SIGNAL Users API
  phrasing_intents:
  - id: users-get-e1f2
    intent: List users
    question: Who are the users in my 7SIGNAL organization?
  - id: users-post-g3h4
    intent: Invite a user to an organization
    question: How do I invite a new user to my organization?
  - id: users-with-id-get-i5j6
    intent: Get a user
    question: What role and permissions does a specific user have?
  - id: users-with-id-delete-k7l8
    intent: Delete a user
    question: How do I remove a user from my organization?
  - id: users-with-id-get-groups-get-c5d6
    intent: List a user's groups
    question: Which groups is a user mapped to?
  - id: users-with-id-get-groups-put-e7f8
    intent: Replace a user's group mappings
    question: How do I replace all of a user's group mappings?
  - id: users-with-id-get-groups-post-g9h0
    intent: Add groups to a user
    question: How do I add a user to additional groups?
  - id: users-with-id-get-groups-with-id-delete-m5n6
    intent: Remove a group from a user
    question: How do I take a user out of one group?
  phrasing_ops: 18
  slug: 7signalsolutions-users-api
- baseURL: https://mcp-v2.7signal.com/mcp
  baseurl_source: declared
  description: The Access Points API from 7SIGNAL — 4 operation(s) for access points.
  name: 7SIGNAL Access Points API
  phrasing_intents:
  - id: agent-access-points
    intent: List agent-managed access points
    question: Which wireless access points are managed by my agents?
  - id: PathAccessPointsAgents-post-n7p8
    intent: Create agent access points
    question: How do I register new access points that agents manage?
  - id: agent-access-point
    intent: Get an agent access point
    question: What are the details of one agent-managed access point?
  - id: PathAccessPointsAgent-put-q9r0
    intent: Replace an agent access point
    question: How do I overwrite an agent access point's details completely?
  - id: PathAccessPointsAgent-patch-s1t2
    intent: Update an agent access point
    question: How do I rename an agent-managed access point?
  - id: PathAccessPointsAgent-delete-u3v4
    intent: Delete an agent access point
    question: How do I delete an access point my agents manage?
  - id: sensor-access-points
    intent: List sensor access points
    question: Which access points are managed by my sensors?
  - id: sensor-access-point
    intent: Get a sensor access point
    question: What are the details of one sensor-managed access point?
  phrasing_ops: 10
  slug: 7signalsolutions-access-points-api
- baseURL: https://mcp-v2.7signal.com/mcp
  baseurl_source: declared
  description: The Change Events API from 7SIGNAL — 1 operation(s) for change events.
  name: 7SIGNAL Change Events API
  phrasing_intents:
  - id: sensor-change-events
    intent: List change events for a sensor or network element
    question: What changed on a specific access point or eye over a time range?
  phrasing_ops: 1
  slug: 7signalsolutions-change-events-api
- baseURL: https://mcp-v2.7signal.com/mcp
  baseurl_source: declared
  description: The Service Areas API from 7SIGNAL — 6 operation(s) for service areas.
  name: 7SIGNAL Service Areas API
  phrasing_intents:
  - id: agent-service-areas-get
    intent: List agent service areas
    question: Which agent service areas exist in my organization?
  - id: agent-service-areas-post
    intent: Create several agent service areas
    question: Can I create multiple agent service areas at once?
  - id: agent-service-areas-put
    intent: Update several agent service areas
    question: Can I update many agent service areas in one request?
  - id: agent-service-areas-delete
    intent: Delete several agent service areas
    question: Can I delete many agent service areas in one request?
  - id: agent-service-area-get
    intent: Get an agent service area
    question: What is the name and address of one agent service area?
  - id: agent-service-area-put
    intent: Rename or re-address an agent service area
    question: Can I rename an agent service area?
  - id: agent-service-area-delete
    intent: Delete an agent service area
    question: Can I delete one agent service area?
  - id: sensor-service-areas
    intent: List sensor service areas
    question: Which sensor service areas exist for a location?
  phrasing_ops: 15
  slug: 7signalsolutions-service-areas-api
- baseURL: https://mcp-v2.7signal.com/mcp
  baseurl_source: declared
  description: The Time Series API from 7SIGNAL — 13 operation(s) for time series.
  name: 7SIGNAL Time Series API
  phrasing_intents:
  - id: time-series-agents-discrete
    intent: Get discrete time series for agents
    question: How do I get discrete time series for agents over a time range?
  - id: time-series-agents-discrete-group-by
    intent: Page through agent time series aggregated by dimension
    question: How do I get per-device time series for agents in a time range?
  - id: time-series-agents-histogram
    intent: Page through agent histogram time series
    question: Can I see a histogram of agent time series for one metric?
  - id: time-series-agents-numeric-summary
    intent: Get numeric summary time series for agents
    question: How do I get numeric summary time series for agents?
  - id: time-series-agents-overall-numeric-summary
    intent: Get overall numeric summary time series for agents
    question: How do I get one overall numeric summary of agent time series?
  - id: time-series-agents-numeric
    intent: Page through agent time series with numeric aggregation
    question: How do I get numeric-aggregated time series for agents across a time range?
  - id: time-series-agents-numeric-group-by
    intent: Page through agent time series grouped by dimension
    question: Can I get agent numeric time series grouped by dimension?
  - id: time-series-agents-metric-types
    intent: List metric types for agents
    question: What metric types are available for agents?
  phrasing_ops: 13
  slug: 7signalsolutions-time-series-api
artifact_total: 47
asyncapis:
- description: ''
  name: 7Signalsolutions Webhooks
  slug: 7signalsolutions-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://7signal.com/feed.xml
- group: other
  href: https://artifacts.apis.io/7signalsolutions/capabilities/7signalsolutions-capability-edges.yml
  title: 7SIGNAL Business Capability Map
  type: CapabilityMap
  url: capabilities/7signalsolutions-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/7signalsolutions/overlays/7signalsolutions-gateway-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/7signalsolutions-gateway-v2-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/7signalsolutions/security/7signalsolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7signalsolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://7signal.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-v2.7signal.com/swagger-ui/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/7Signal/API-Examples/blob/develop/docs/README.md
- group: docs
  title: ''
  type: APIReference
  url: https://api-v2.7signal.com/swagger-ui/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/7Signal/API-Examples/blob/develop/docs/01-authentication.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/7Signal
- group: operate
  title: ''
  type: Support
  url: https://7signal.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://7signal.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://7signal.com/mobile-eye/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://7signal.com/schedule-a-demo/
- group: start
  title: ''
  type: Login
  url: https://start.7signal.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://7signal.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://7signal.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://7signal.com/status/
- group: operate
  href: https://artifacts.apis.io/7signalsolutions/lifecycle/7signalsolutions-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/7signalsolutions-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/7signalsolutions/lifecycle/7signalsolutions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/7signalsolutions-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/7signalsolutions/changelog/7signalsolutions-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/7signalsolutions-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/7signalsolutions/plans/7signalsolutions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/7signalsolutions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/7signalsolutions/rate-limits/7signalsolutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/7signalsolutions-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/7signalsolutions/packages/7signalsolutions-packages.yml
  title: ''
  type: Packages
  url: packages/7signalsolutions-packages.yml
- group: design
  href: https://artifacts.apis.io/7signalsolutions/conformance/7signalsolutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/7signalsolutions-conformance.yml
- group: auth
  href: https://artifacts.apis.io/7signalsolutions/conformance/7signalsolutions-conformance.yml
  title: ''
  type: Compliance
  url: conformance/7signalsolutions-conformance.yml
- group: agent
  href: https://artifacts.apis.io/7signalsolutions/well-known/7signalsolutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/7signalsolutions-well-known.yml
- group: agent
  href: https://artifacts.apis.io/7signalsolutions/llms/7signalsolutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/7signalsolutions-llms.txt
- group: agent
  href: https://artifacts.apis.io/7signalsolutions/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/7signalsolutions/terms/7signalsolutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/7signalsolutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/7signalsolutions/privacy/7signalsolutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/7signalsolutions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/7signalsolutions/eligibility/7signalsolutions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/7signalsolutions-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/7signalsolutions/data-license/7signalsolutions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/7signalsolutions-data-license.yml
created: '2026-09-05'
description: 7SIGNAL is an enterprise wireless and wired network experience monitoring platform, headquartered in Independence, Ohio, that measures Wi-Fi and network performance from the client's point of view using vendor-agnostic Sapphire Eye hardware sensors and Mobile Eye software agents installed on endpoints. The 7SIGNAL Platform exposes a public REST API gateway at api-v2.7signal.com covering agents and sensors, locations, service areas, networks and access points, time-series KPIs, on-demand tests (ping, traceroute, iPerf3, speedtest, MOS, packet capture), RF scans, impact and experience scores, alert rules and incidents with email/webhook/ServiceNow delivery, and Eyeris AI analysis over Server-Sent Events. It also publishes a remote, OAuth-protected MCP server so Claude, ChatGPT and Copilot agents can query live Wi-Fi telemetry in natural language.
finops:
- has_sources: true
  method: derived
  name: 7SIGNAL Finops
  primary_unit: ''
  service_category: ''
  slug: 7signalsolutions-finops
  template: true
image: https://7signal.com/images/brand-assets/7signal-share.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-v2.7signal.com requiring OAuth.
  name: 7SIGNAL MCP Server
  slug: 7signal-mcp-server
modified: '2026-10-06'
name: 7SIGNAL
nav: Providers
network: true
overview: '7SIGNAL publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Access API, Adapter Driver Report API, Alert Rules API, and 30 more. Tagged areas include Wireless Network Monitoring, Wi-Fi Experience Monitoring, Digital Experience Monitoring, Network Performance Monitoring, and Network Observability.


  The 7SIGNAL catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  7SIGNAL''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: 7SIGNAL Plans Pricing
  plan_count: 0
  slug: 7signalsolutions-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: 7SIGNAL Rate Limits
  slug: 7signalsolutions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: 7SIGNAL API Rules
  rule_count: 65
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 16
  slug: 7signalsolutions-rules
scopes:
- name: 7SIGNAL Scopes
  scope_count: 10
  slug: 7signalsolutions-scopes
  summary_line: 10 scopes · clientCredentials/authorization_code
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.59
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 57.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/7signalsolutions/7signalsolutions-2026-10-11T092305.png
security:
- kind: authentication
  name: 7SIGNAL Authentication
  slug: 7signalsolutions-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: 7SIGNAL Domain Security
  slug: 7signalsolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: 7signal-authenticate
  slug: 7signalsolutions-authenticate
  url: https://artifacts.apis.io/7signalsolutions/skills/7signalsolutions-authenticate.md
- name: 7signal-manage-alert-rules
  slug: 7signalsolutions-manage-alert-rules
  url: https://artifacts.apis.io/7signalsolutions/skills/7signalsolutions-manage-alert-rules.md
- name: 7signal-query-wifi-experience
  slug: 7signalsolutions-query-wifi-experience
  url: https://artifacts.apis.io/7signalsolutions/skills/7signalsolutions-query-wifi-experience.md
- name: 7signal-run-on-demand-test
  slug: 7signalsolutions-run-on-demand-test
  url: https://artifacts.apis.io/7signalsolutions/skills/7signalsolutions-run-on-demand-test.md
- name: 7signal-triage-agent-experience
  slug: 7signalsolutions-triage-agent-experience
  url: https://artifacts.apis.io/7signalsolutions/skills/7signalsolutions-triage-agent-experience.md
slug: 7signalsolutions
tags:
- Wireless Network Monitoring
- Wi-Fi Experience Monitoring
- Digital Experience Monitoring
- Network Performance Monitoring
- Network Observability
- AIOps
- IT Operations
- Endpoint Monitoring
- Time Series
- MCP
- Agent-Native
- Company
website: https://7signal.com/
---
