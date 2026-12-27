---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 0
  name: Catchpoint Agentic Access
  operation_count: 145
  slug: catchpoint-agentic-access
  summary_line: 145 operations · 54 acting
api_count: 1
apis:
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Account API from Catchpoint — 1 operation(s) for account.
  name: Catchpoint Account API
  phrasing_intents:
  - id: getV2AccountActivity
    intent: Get account activity for a month
    question: How much account activity did I have last month?
  phrasing_ops: 1
  slug: catchpoint-account-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Alerts API from Catchpoint — 2 operation(s) for alerts.
  name: Catchpoint Alerts API
  phrasing_intents:
  - id: getV2TestsAlertsByAlertIds
    intent: Get details for specific alerts
    question: How do I look up a few alert details by their IDs?
  - id: getV2TestsAlerts
    intent: List test alerts
    question: Which tests are alerting right now?
  - id: patchV2TestsAlerts
    intent: Assign, acknowledge or drop an alert
    question: Can I acknowledge a Catchpoint alert so my team knows someone is looking at it?
  phrasing_ops: 3
  slug: catchpoint-alerts-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Assertions API from Catchpoint — 1 operation(s) for assertions.
  name: Catchpoint Assertions API
  phrasing_intents:
  - id: getV2Assertions
    intent: Get assertions by ID
    question: Can I fetch several assertions by their IDs?
  - id: postV2Assertions
    intent: Create an assertion
    question: How do I create a new assertion with a payload?
  - id: patchV2Assertions
    intent: Update an assertion
    question: Can I change just one field of an existing assertion?
  - id: deleteV2Assertions
    intent: Delete assertions by ID
    question: Can I delete several assertions at once?
  phrasing_ops: 4
  slug: catchpoint-assertions-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The CommandControl API from Catchpoint — 1 operation(s) for commandcontrol.
  name: Catchpoint CommandControl API
  phrasing_intents:
  - id: getV2Commandcontrol
    intent: List external IPs and hostnames of servers
    question: Which external IPs and hostnames can I use to reach Catchpoint servers?
  phrasing_ops: 1
  slug: catchpoint-commandcontrol-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Contacts API from Catchpoint — 3 operation(s) for contacts.
  name: Catchpoint Contacts API
  phrasing_intents:
  - id: getV2ContactsByContactIds
    intent: Look up contacts by ID
    question: Can I fetch several contacts at once by their IDs?
  - id: getV2Contacts
    intent: List contacts
    question: Which users are set up as contacts in Catchpoint?
  - id: deleteV2Contacts
    intent: Delete contacts
    question: How do I remove a contact by email?
  - id: postV2Contacts
    intent: Create a contact
    question: How do I add a new user as a contact?
  - id: patchV2ContactsByContactId
    intent: Update fields on an existing contact
    question: How do I change a single property on an existing Catchpoint contact?
  phrasing_ops: 5
  slug: catchpoint-contacts-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Credentials API from Catchpoint — 3 operation(s) for credentials.
  name: Catchpoint Credentials API
  phrasing_intents:
  - id: getV2LibraryCredentialsByIds
    intent: Get credential details by ID
    question: Can I fetch several credentials from the library by their IDs at once?
  - id: deleteV2LibraryCredentialsByIds
    intent: Delete credentials by ID
    question: How do I remove credentials from the library by their IDs?
  - id: getV2LibraryCredentials
    intent: Find credentials by type or usage
    question: Which passwords or tokens are stored in the credential library?
  - id: postV2LibraryCredentials
    intent: Create a credential
    question: How do I add a new password or token to the credential library?
  - id: patchV2LibraryCredentialsById
    intent: Update a library credential
    question: Can I change just one field of a saved credential instead of sending the whole thing?
  phrasing_ops: 5
  slug: catchpoint-credentials-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Divisions API from Catchpoint — 1 operation(s) for divisions.
  name: Catchpoint Divisions API
  phrasing_intents:
  - id: getV2Divisions
    intent: List divisions
    question: Which divisions exist in my account?
  phrasing_ops: 1
  slug: catchpoint-divisions-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The EndpointDevice API from Catchpoint — 7 operation(s) for endpointdevice.
  name: Catchpoint EndpointDevice API
  phrasing_intents:
  - id: getV2EndpointsDeviceByUserIds
    intent: Get endpoint device details by user ID
    question: How do I see the endpoint devices for a user?
  - id: getV2EndpointsDevice
    intent: List endpoint devices
    question: Which endpoint devices are active in my division?
  - id: getV2EndpointsDeviceStatusByUserIds
    intent: Get endpoint device status by user ID
    question: Is a user's endpoint device active or inactive?
  - id: patchV2EndpointsDeviceStatus
    intent: Set endpoint device status
    question: How do I deactivate an endpoint device?
  - id: getV2EndpointsDeviceLabelByUserIds
    intent: Get endpoint device labels by user ID
    question: Which labels are attached to a user's endpoint devices?
  - id: patchV2EndpointsDeviceLabel
    intent: Update endpoint device labels
    question: How do I change the label on an endpoint device?
  - id: patchV2EndpointsDeviceByUserId
    intent: Update an endpoint device's properties
    question: How do I change a single property of an endpoint device?
  phrasing_ops: 7
  slug: catchpoint-endpointdevice-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The EndpointDevicePerformance API from Catchpoint — 3 operation(s) for endpointdeviceperformance.
  name: Catchpoint EndpointDevicePerformance API
  phrasing_intents:
  - id: getV2EndpointsDeviceExplorerEnumeration
    intent: Enumerate endpoint device performance dimensions and metrics
    question: What dimensions and metrics can I pull for endpoint device performance?
  - id: getV2EndpointsDeviceExplorerRaw
    intent: Get raw endpoint device performance data
    question: How do I pull raw performance data for endpoint devices over a time range?
  - id: getV2EndpointsDeviceExplorerAggregated
    intent: Get aggregated endpoint device performance data
    question: How do I get endpoint device performance data aggregated over time intervals?
  phrasing_ops: 3
  slug: catchpoint-endpointdeviceperformance-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Folder API from Catchpoint — 3 operation(s) for folder.
  name: Catchpoint Folder API
  phrasing_intents:
  - id: getV2FoldersByFolderIds
    intent: Get several folders by ID
    question: How do I fetch the full details of a few folders at once?
  - id: getV2Folders
    intent: List folders
    question: Which folders exist under a product or division?
  - id: postV2Folders
    intent: Create a folder
    question: How do I create a new folder for a product?
  - id: patchV2FoldersByFolderId
    intent: Update a folder property
    question: How do I change one property of an existing folder?
  phrasing_ops: 4
  slug: catchpoint-folder-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Insights API from Catchpoint — 4 operation(s) for insights.
  name: Catchpoint Insights API
  phrasing_intents:
  - id: getV2InsightsByInsightTokens
    intent: Get details for tracepoint and indicator insights
    question: Can I fetch the details of several tracepoint and indicator insights at once?
  - id: getV2InsightsInsights
    intent: List tracepoint and indicator insights
    question: Which tracepoint and indicator insights are active?
  - id: postV2Insights
    intent: Create a tracepoint or indicator insight
    question: How do I create a new tracepoint or indicator insight?
  - id: patchV2InsightsByInsightTypeByInsightToken
    intent: Update an existing insight
    question: Can I edit an existing tracepoint or indicator insight without resending the whole object?
  phrasing_ops: 4
  slug: catchpoint-insights-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Instances API from Catchpoint — 6 operation(s) for instances.
  name: Catchpoint Instances API
  phrasing_intents:
  - id: getV2InstancesByNodeIds
    intent: Get instances on a node
    question: Which instances are running on a given Enterprise Node?
  - id: getV2Instances
    intent: List instances
    question: What instances exist in my division?
  - id: postV2Instances
    intent: Create an instance on a node
    question: How do I add a new instance to an existing node?
  - id: patchV2InstancesByInstanceId
    intent: Update an enterprise node instance
    question: Can I change just one property of an existing enterprise node instance?
  - id: getV2InstancesStatusByInstanceIds
    intent: Check instance statuses
    question: Are these instances active or inactive?
  - id: patchV2InstancesStatus
    intent: Set instance statuses
    question: How do I deactivate several instances at once?
  - id: getV2InstancesHardwareByNodeId
    intent: Get instance hardware usage
    question: How much CPU and memory are my instances using?
  phrasing_ops: 7
  slug: catchpoint-instances-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The InstantTest API from Catchpoint — 4 operation(s) for instanttest.
  name: Catchpoint InstantTest API
  phrasing_intents:
  - id: postV2Instanttests
    intent: Run an instant test on demand
    question: How do I run an instant test on public nodes right now?
  - id: getV2InstanttestsConfigurationByInstantTestId
    intent: Get an instant test's configuration
    question: What settings were used when an instant test was created?
  - id: getV2InstanttestsByInstantTestId
    intent: Get instant test results for a node
    question: How did an instant test perform on a specific node?
  - id: postV2InstanttestsByTestId
    intent: Run an existing instant test by ID
    question: How do I run an instant test I already have by its test ID?
  phrasing_ops: 4
  slug: catchpoint-instanttest-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The InternetWeather API from Catchpoint — 1 operation(s) for internetweather.
  name: Catchpoint InternetWeather API
  phrasing_intents:
  - id: getV2IwOutages
    intent: List internet service outages
    question: Which cities and countries have had internet outages in the last hour?
  phrasing_ops: 1
  slug: catchpoint-internetweather-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Label API from Catchpoint — 3 operation(s) for label.
  name: Catchpoint Label API
  phrasing_intents:
  - id: getV2LabelsByLabelKeyIds
    intent: Get label details by key ID
    question: How do I look up the details of several labels by their key IDs?
  - id: getV2Labels
    intent: List labels
    question: What labels exist in my account or division?
  - id: postV2Labels
    intent: Create a label
    question: How do I create a new label with a name and color?
  - id: patchV2LabelsByLabelKeyId
    intent: Update a label
    question: How do I change the color of an existing label?
  - id: deleteV2LabelsByLabelKeyId
    intent: Delete labels by key ID
    question: How do I delete labels using their key IDs?
  phrasing_ops: 5
  slug: catchpoint-label-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Node API from Catchpoint — 13 operation(s) for node.
  name: Catchpoint Node API
  phrasing_intents:
  - id: getV2NodesByNodeIds
    intent: Get details of specific nodes by ID
    question: Can I look up the details of a few enterprise nodes by their IDs?
  - id: getV2Nodes
    intent: List enterprise nodes in a client or division
    question: Which enterprise nodes belong to my client or division?
  - id: getV2NodesAll
    intent: List all nodes of every network type
    question: Can I get every node across all network types at once?
  - id: getV2NodesStateByNodeIds
    intent: Check whether nodes are paused
    question: Are the nodes I passed paused?
  - id: patchV2NodesState
    intent: Pause or resume nodes
    question: Can I pause a node so it stops running?
  - id: getV2NodesStatusByNodeIds
    intent: Check whether nodes are active or inactive
    question: Is a node active or inactive?
  - id: patchV2NodesStatus
    intent: Set a node's active or inactive status
    question: Can I mark a node as inactive?
  - id: patchV2NodesByNodeId
    intent: Update properties of an enterprise node
    question: Can I change an existing node's settings through the API?
  phrasing_ops: 14
  slug: catchpoint-node-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The NodeUtilization API from Catchpoint — 6 operation(s) for nodeutilization.
  name: Catchpoint NodeUtilization API
  phrasing_intents:
  - id: getV2NodesTestrunByNodeId
    intent: List tests that ran on an enterprise node
    question: Which tests ran on a particular enterprise node in the last hour?
  - id: getV2NodesRunrateByNodeId
    intent: Get an enterprise node's run rate and slippage
    question: How often is an enterprise node running its tests, and by how much is it slipping?
  - id: getV2NodesCapacityutilizationByNodeId
    intent: Get an enterprise node's capacity utilization
    question: What percentage of capacity is an enterprise node using?
  - id: getV2NodesErrorsByNodeId
    intent: Get error counts for an enterprise node
    question: How many errors has an enterprise node reported?
  - id: getV2NodesTestruncountByNodeId
    intent: Count tests run on an enterprise node
    question: How many tests has an enterprise node run?
  - id: getV2NodesTesttimeByNodeId
    intent: Get average test time for an enterprise node
    question: How long do tests take on an enterprise node?
  phrasing_ops: 6
  slug: catchpoint-nodeutilization-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Product API from Catchpoint — 3 operation(s) for product.
  name: Catchpoint Product API
  phrasing_intents:
  - id: getV2ProductsByProductIds
    intent: Get product details by product ID
    question: How do I look up a product's settings by its product ID?
  - id: postV2Products
    intent: Create a product
    question: How do I create a new product?
  - id: getV2Products
    intent: List products matching criteria
    question: Which products are currently active?
  - id: patchV2ProductsByProductId
    intent: Update a product property
    question: How do I change an existing product's status?
  phrasing_ops: 4
  slug: catchpoint-product-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The RealUser API from Catchpoint — 6 operation(s) for realuser.
  name: Catchpoint RealUser API
  phrasing_intents:
  - id: getV2RealuserFavoritechart
    intent: List real user favorite charts
    question: Which real user favorite charts are saved for my division?
  - id: getV2RealuserFavoritechartByFavoritechartIds
    intent: Get real user favorite chart details
    question: How do I see the details of a real user favorite chart by its ID?
  - id: getV2RealuserFavoritechartDataByFavoriteChartId
    intent: Get real user favorite chart data
    question: How do I pull real user favorite chart data for a time range?
  - id: getV2RealuserExplorerDataBySiteIds
    intent: Get real user explorer data for sites
    question: How do I get real user explorer data for specific sites?
  - id: getV2RealuserFavoritechartDefaultdataByFavoriteChartId
    intent: Get default data of a favorite chart
    question: What default data was set on a real user favorite chart?
  - id: getV2RealuserExplorerEnumeration
    intent: Enumerate real user explorer options
    question: What dimensions, metrics and time intervals can I use in real user explorer data?
  phrasing_ops: 6
  slug: catchpoint-realuser-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The RecentErrors API from Catchpoint — 2 operation(s) for recenterrors.
  name: Catchpoint RecentErrors API
  phrasing_intents:
  - id: getV2TestsErrorsRawByTestIds
    intent: Get raw errors for test IDs
    question: Can I pull raw error data for specific tests in the last 3 hours?
  - id: getV2TestsErrorsRaw
    intent: Get raw test errors
    question: Can I get raw error data for a time window?
  phrasing_ops: 2
  slug: catchpoint-recenterrors-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The SLA API from Catchpoint — 4 operation(s) for sla.
  name: Catchpoint SLA API
  phrasing_intents:
  - id: getV2SlapurgeitemsByIds
    intent: Get SLA purge items by ID
    question: Can I look up SLA purge items by their IDs?
  - id: getV2Slapurgeitems
    intent: List SLA purge items
    question: Which SLA purge items are set up to remove old SLA data?
  - id: postV2Slapurgeitems
    intent: Create an SLA purge item
    question: How do I schedule SLA data to be purged after a certain time?
  - id: patchV2SlapurgeitemsStatus
    intent: Update SLA purge item statuses
    question: Can I update the status of several SLA purge items at once?
  - id: patchV2SlapurgeitemsBySlaId
    intent: Change one SLA purge item
    question: Can I edit just the value or path of an SLA purge item?
  phrasing_ops: 5
  slug: catchpoint-sla-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The SLO API from Catchpoint — 4 operation(s) for slo.
  name: Catchpoint SLO API
  phrasing_intents:
  - id: getV2SloBySloIds
    intent: Get one or more SLOs by ID
    question: How do I look up several SLOs by their IDs at once?
  - id: patchV2SloBySloIds
    intent: Update properties of existing SLOs
    question: How do I change a single property of an existing SLO without resending the whole object?
  - id: deleteV2SloBySloIds
    intent: Delete one or more SLOs by ID
    question: How do I delete several SLOs in one request?
  - id: getV2Slo
    intent: List SLOs matching filters
    question: Which availability SLOs are active in my account?
  - id: postV2Slo
    intent: Create a new SLO
    question: How do I create a new availability SLO?
  - id: getV2SloEnumeration
    intent: Get SLO property enumerations
    question: What values can the violation threshold operator take?
  - id: getV2SloViolations
    intent: List SLO violations over a time range
    question: Which SLOs violated their goal last week?
  phrasing_ops: 7
  slug: catchpoint-slo-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Test API from Catchpoint — 7 operation(s) for test.
  name: Catchpoint Test API
  phrasing_intents:
  - id: getV2TestsByTestIds
    intent: Get properties of one or more tests
    question: How do I fetch the full properties of several tests at once?
  - id: deleteV2TestsByTestIds
    intent: Delete one or more tests
    question: How do I delete several tests by their IDs?
  - id: postV2Tests
    intent: Create a new test
    question: How do I create a new web test through the API?
  - id: getV2Tests
    intent: List tests matching filters
    question: Which web tests are running at a given URL?
  - id: getV2TestsAlertStateByTestIds
    intent: Check the alert state of tests
    question: Are the alerts on my tests paused or unpaused?
  - id: patchV2TestsAlertState
    intent: Pause or unpause alerts on tests
    question: How do I pause alerts on several tests for a set time?
  - id: patchV2TestsByTestId
    intent: Update one property of a test
    question: Can I change a single setting on an existing test without resending the whole test object?
  - id: getV2TestsEnumeration
    intent: Get test creation enumerations
    question: What test types and frequencies can I create?
  phrasing_ops: 9
  slug: catchpoint-test-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The TestPerformance API from Catchpoint — 11 operation(s) for testperformance.
  name: Catchpoint TestPerformance API
  phrasing_intents:
  - id: getV2TestsRecordsWaterfallByTestId
    intent: Get waterfall tokens for a test
    question: How do I get the waterfall tokens for a test's last three hours?
  - id: getV2TestsRecordsWaterfallDataByWaterfallToken
    intent: Get waterfall step data for a token
    question: How do I pull the data for one step of a multi-step test from its waterfall token?
  - id: getV2TestsRecordsWaterfallScreenshotByWaterfallToken
    intent: Get a waterfall step screenshot
    question: How do I download a screenshot of a step in a multi-step test?
  - id: getV2TestsRecordsWaterfallFilmstripByWaterfallToken
    intent: Get a waterfall step filmstrip
    question: How do I get the filmstrip for a step of a multi-step test?
  - id: getV2TestsExplorerFavoritechart
    intent: List favorite charts
    question: Which charts have I saved as favorites?
  - id: getV2TestsExplorerFavoritechartByFavoriteChartId
    intent: Get a favorite chart
    question: What are the details of one favorite chart?
  - id: getV2TestsExplorerFavoritechartDataByFavoriteChartId
    intent: Get favorite chart data
    question: How do I pull favorite chart data for a time range?
  - id: getV2TestsExplorerRaw
    intent: Get raw performance data for tests
    question: How do I get raw performance data for my tests over a time range?
  phrasing_ops: 11
  slug: catchpoint-testperformance-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The TestTemplates API from Catchpoint — 4 operation(s) for testtemplates.
  name: Catchpoint TestTemplates API
  phrasing_intents:
  - id: getV2TesttemplatesByIds
    intent: Get test templates by ID
    question: How do I fetch the details of several test templates at once?
  - id: getV2Testtemplates
    intent: List test templates
    question: Which test templates are published or deprecated?
  - id: postV2Testtemplates
    intent: Create a test template
    question: How do I create a new test template for a script?
  - id: patchV2TesttemplatesById
    intent: Update a test template
    question: How do I change one setting on a test template without resending the whole object?
  - id: getV2TesttemplatesApplicationgroups
    intent: List application groups for test templates
    question: Which application groups can I assign test templates to?
  phrasing_ops: 5
  slug: catchpoint-testtemplates-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Workflow API from Catchpoint — 1 operation(s) for workflow.
  name: Catchpoint Workflow API
  phrasing_intents:
  - id: postV2WorkflowByWorkflowId
    intent: Build a custom workflow from a template
    question: Can I customize a workflow template with my own settings?
  phrasing_ops: 1
  slug: catchpoint-workflow-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The ASNs API from Catchpoint — 3 operation(s) for asns.
  name: Catchpoint AS Ns API
  phrasing_intents:
  - id: getV2LibraryAsnsByIds
    intent: Look up ASNs by ID
    question: How do I get the details of several ASNs at once by their IDs?
  - id: deleteV2LibraryAsnsByIds
    intent: Delete ASNs by ID
    question: How do I remove ASNs from the library by their IDs?
  - id: getV2LibraryAsns
    intent: Look up an ASN by number
    question: How do I find an ASN by its number?
  - id: postV2LibraryAsns
    intent: Create an ASN
    question: How do I add a new Autonomous System Number to the library?
  - id: patchV2LibraryAsnsByAsnId
    intent: Update an ASN
    question: How do I change the name or description of an existing ASN?
  phrasing_ops: 5
  slug: catchpoint-asns-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Node Group API from Catchpoint, for node group.
  name: Catchpoint Node Group API
  phrasing_intents:
  - id: getV2NodesGroupsByNodeGroupIds
    intent: Get node groups by ID
    question: How do I look up several node groups by their IDs at once?
  - id: getV2NodesGroups
    intent: List node groups
    question: Which node groups exist in my division?
  - id: postV2NodesGroups
    intent: Create a node group
    question: How do I create a new group of nodes?
  - id: patchV2NodesGroups
    intent: Update properties of a node group
    question: How do I change a property of an existing node group without resending the whole object?
  - id: deleteV2NodesGroups
    intent: Delete node groups
    question: How do I delete several node groups at once?
  - id: getV2NodesGroupsNetworktype
    intent: List node group network types
    question: Which network types can I use for a node group?
  - id: getV2NodesGroupsObjecttype
    intent: List node group location object types
    question: What object types can I use for node group locations?
  - id: getV2NodesGroupsNodelocations
    intent: List node locations for a network type
    question: Which continents and countries can I choose for node group locations?
  phrasing_ops: 8
  slug: catchpoint-node-group-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The Usage Report API from Catchpoint, for usage report.
  name: Catchpoint Usage Report API
  phrasing_intents:
  - id: getV2AccountUsagereport
    intent: Get a usage report
    question: How much did I use of a product this month?
  phrasing_ops: 1
  slug: catchpoint-usage-report-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The User Identity API from Catchpoint, for user identity.
  name: Catchpoint User Identity API
  phrasing_intents:
  - id: getV2Useridentity
    intent: Get the user contact details for my API key
    question: Which email and contact details are tied to my Catchpoint REST API key?
  phrasing_ops: 1
  slug: catchpoint-user-identity-api
- baseURL: https://io.catchpoint.com/api
  baseurl_source: declared
  description: The User Role API from Catchpoint, for user role.
  name: Catchpoint User Role API
  phrasing_intents:
  - id: getV2UserrolesByUserRoleIds
    intent: Get user roles by ID
    question: How do I fetch the details of several user roles at once?
  - id: getV2Userroles
    intent: List user roles for divisions
    question: Which user roles exist in a given division?
  - id: postV2Userroles
    intent: Create a user role
    question: How do I create a new user role with its permissions?
  - id: deleteV2Userroles
    intent: Delete user roles
    question: How do I delete user roles by their IDs?
  - id: patchV2UserrolesByUserRoleId
    intent: Update a property of a user role
    question: How do I change a single property of an existing user role without resending the whole object?
  phrasing_ops: 5
  slug: catchpoint-user-role-api
artifact_total: 92
asyncapis:
- description: ''
  name: Catchpoint Webhooks
  slug: catchpoint-webhooks
collections:
- collection_type: open
  name: Catchpoint REST API v2.0 Account API
  slug: open-catchpoint-account-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Alerts API
  slug: open-catchpoint-alerts-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account ASNs API
  slug: open-catchpoint-asns-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Assertions API
  slug: open-catchpoint-assertions-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account CommandControl API
  slug: open-catchpoint-commandcontrol-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Contacts API
  slug: open-catchpoint-contacts-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Credentials API
  slug: open-catchpoint-credentials-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Divisions API
  slug: open-catchpoint-divisions-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account EndpointDevice API
  slug: open-catchpoint-endpointdevice-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account EndpointDevicePerformance API
  slug: open-catchpoint-endpointdeviceperformance-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Folder API
  slug: open-catchpoint-folder-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Insights API
  slug: open-catchpoint-insights-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Instances API
  slug: open-catchpoint-instances-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account InstantTest API
  slug: open-catchpoint-instanttest-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account InternetWeather API
  slug: open-catchpoint-internetweather-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Label API
  slug: open-catchpoint-label-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Node API
  slug: open-catchpoint-node-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account NodeGroup API
  slug: open-catchpoint-nodegroup-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account NodeUtilization API
  slug: open-catchpoint-nodeutilization-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Product API
  slug: open-catchpoint-product-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account RealUser API
  slug: open-catchpoint-realuser-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account RecentErrors API
  slug: open-catchpoint-recenterrors-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account SLA API
  slug: open-catchpoint-sla-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account SLO API
  slug: open-catchpoint-slo-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Test API
  slug: open-catchpoint-test-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account TestPerformance API
  slug: open-catchpoint-testperformance-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account TestTemplates API
  slug: open-catchpoint-testtemplates-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account UsageReport API
  slug: open-catchpoint-usagereport-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account UserIdentity API
  slug: open-catchpoint-useridentity-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account UserRole API
  slug: open-catchpoint-userrole-api
- collection_type: open
  name: Catchpoint REST API v2.0 Account Workflow API
  slug: open-catchpoint-workflow-api
common:
- group: build
  href: https://artifacts.apis.io/catchpoint/cli/catchpoint-cli.yml
  title: ''
  type: CLI
  url: cli/catchpoint-cli.yml
- group: commercial
  href: https://artifacts.apis.io/catchpoint/finops/catchpoint-finops.yml
  title: ''
  type: FinOps
  url: finops/catchpoint-finops.yml
- group: design
  href: https://artifacts.apis.io/catchpoint/rules/catchpoint-rules.yml
  title: ''
  type: Spectral
  url: rules/catchpoint-rules.yml
- group: design
  href: https://artifacts.apis.io/catchpoint/json-ld/catchpoint-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/catchpoint-context.jsonld
- group: design
  href: https://artifacts.apis.io/catchpoint/vocabulary/catchpoint-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/catchpoint-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/catchpoint/lifecycle/catchpoint-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/catchpoint-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/catchpoint/well-known/catchpoint-nodestatus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/catchpoint-nodestatus-security.txt
- group: agent
  href: https://artifacts.apis.io/catchpoint/well-known/catchpoint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/catchpoint-well-known.yml
- group: other
  href: https://artifacts.apis.io/catchpoint/hosts/catchpoint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/catchpoint-hosts.yml
- group: build
  href: https://artifacts.apis.io/catchpoint/integrations/catchpoint-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/catchpoint-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/catchpoint/vendors/catchpoint-vendors.yml
  title: ''
  type: Vendors
  url: vendors/catchpoint-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.catchpoint.com/newsroom
- group: commercial
  href: https://artifacts.apis.io/catchpoint/plans/catchpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/catchpoint-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.catchpoint.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/catchpoint/capabilities/catchpoint-capability-edges.yml
  title: Catchpoint Business Capability Map
  type: CapabilityMap
  url: capabilities/catchpoint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/catchpoint/mcp/catchpoint-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/catchpoint-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.catchpoint.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.catchpoint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.catchpoint.com/
- group: docs
  title: ''
  type: APIReference
  url: https://io.catchpoint.com/api/swagger/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.catchpoint.com/docs/rest-api-v2-guide
- group: company
  title: ''
  type: Blog
  url: https://www.catchpoint.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.catchpoint.com/hc/en-us/requests/new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/catchpoint
- group: start
  title: ''
  type: SignUp
  url: https://portal.catchpoint.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.catchpoint.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.catchpoint.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.catchpoint.com/legal/trust#privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.catchpoint.com
- group: operate
  href: https://artifacts.apis.io/catchpoint/changelog/catchpoint-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/catchpoint-changelog.yml
- group: auth
  href: https://artifacts.apis.io/catchpoint/authentication/catchpoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/catchpoint-authentication.yml
- group: design
  href: https://artifacts.apis.io/catchpoint/conventions/catchpoint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/catchpoint-conventions.yml
- group: design
  href: https://artifacts.apis.io/catchpoint/errors/catchpoint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/catchpoint-problem-types.yml
- group: design
  href: https://artifacts.apis.io/catchpoint/lifecycle/catchpoint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/catchpoint-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/catchpoint/data-model/catchpoint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/catchpoint-data-model.yml
- group: design
  href: https://artifacts.apis.io/catchpoint/conformance/catchpoint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/catchpoint-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.catchpoint.com/legal/trust
- group: auth
  href: https://artifacts.apis.io/catchpoint/security/catchpoint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/catchpoint-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/catchpoint/security/catchpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catchpoint-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/catchpoint/agentic-access/catchpoint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/catchpoint-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/catchpoint/packages/catchpoint-packages.yml
  title: ''
  type: Packages
  url: packages/catchpoint-packages.yml
- group: build
  href: https://artifacts.apis.io/catchpoint/packages/catchpoint-packages.yml
  title: ''
  type: SDKs
  url: packages/catchpoint-packages.yml
- group: agent
  href: https://artifacts.apis.io/catchpoint/llms/catchpoint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catchpoint-llms.txt
- group: design
  href: https://artifacts.apis.io/catchpoint/asyncapi/catchpoint-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/catchpoint-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/catchpoint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/catchpoint/overlays/catchpoint-rest-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/catchpoint-rest-api-v2-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/catchpoint/terms/catchpoint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/catchpoint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/catchpoint/privacy/catchpoint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/catchpoint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/catchpoint/compliance/catchpoint-compliance.yml
  title: ''
  type: Attestations
  url: compliance/catchpoint-compliance.yml
- group: other
  href: https://artifacts.apis.io/catchpoint/eligibility/catchpoint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/catchpoint-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/catchpoint/data-license/catchpoint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/catchpoint-data-license.yml
coverage:
  checked: '2026-12-14'
  detail: API requires bearer token API key for all endpoints, blocking unauthenticated probing.
  evidence:
  - status: 200
    url: https://docs.catchpoint.com/docs/rest-api-v2-guide
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Catchpoint is a leading Internet Performance Monitoring (IPM) company. Its platform combines the largest independent global observability network (thousands of synthetic agents across 100+ countries plus BGP peers) with synthetic monitoring, real user monitoring (RUM), BGP monitoring, endpoint/workforce monitoring, tracing, and Internet Sonar to give teams end-to-end visibility across the entire Internet Stack — networks, DNS, CDN, SASE, and third-party services — from the end-user perspective. Catchpoint exposes a REST API v2 (bearer API key, JSON) for managing synthetic tests, monitoring nodes and node groups, products/folders, alerts, contacts, SLOs, insights, and usage reporting, plus alert/test-data/BGP webhooks and an official Terraform provider. Catchpoint is a portfolio company of Sapphire Ventures.
finops:
- has_sources: true
  method: derived
  name: Catchpoint Finops
  primary_unit: hybrid unit
  service_category: ''
  slug: catchpoint-finops
  template: false
image: https://cdn.prod.website-files.com/61027bb0bc31fc6cafefbc0c/6387709b977c72057fb211e3_CATCHPOINT_OPENGRAPH_1.png
json_schemas:
- name: Catchpoint.Symphony.REST.Common.Requests.v2_0.IdentityProviderAssertionRequest
  property_count: 1
  slug: catchpoint-catchpoint-symphony-rest-common-requests-v2-0-identity-provider-assertion-request
- name: Catchpoint.Symphony.REST.Common.Requests.v2_0.LibraryCredentialsCertificatesPostRequest
  property_count: 2
  slug: catchpoint-catchpoint-symphony-rest-common-requests-v2-0-library-credentials-certificates-post-request
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.AccountActivity.ActivityResponseModel
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-account-activity-activity-response-model
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.Alert.AlertResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.Alert.AlertApiModel
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-alert-alert-response-1-catchpoint-symphony-rest-common-response-v2-0-alert-alert-api-model
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.Alert.AlertResponse_1_System.Collections.Generic.List_1_Catchpoint.Symphony.REST.Common.Response.v2_0.Alert.AlertApiModel
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-alert-alert-response-1-system-collections-generic-list-1-catchpoint-symphony-rest-common-response-v2-0-alert-alert-api-model
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.Alert.AlertResponse_1_System.Collections.Generic.List_1_System.String
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-alert-alert-response-1-system-collections-generic-list-1-system-string
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.Contact.ContactDeleteResponse
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-contact-contact-delete-response
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.Contact.ContactGetResponse
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-contact-contact-get-response
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.Contact.ContactPostResponse
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-contact-contact-post-response
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.CredentialsDeleteResponse
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-credentials-delete-response
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.CredentialsResponseModel
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-credentials-response-model
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.DivisionResponseModel
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-division-response-model
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.IdentityProviderAssertion.IdentityProviderAssertionDeleteResponse
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-identity-provider-assertion-identity-provider-assertion-delete-response
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.IdentityProviderAssertion.IdentityProviderAssertionPostResponse
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-identity-provider-assertion-identity-provider-assertion-post-response
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_Catchpoint.Symphony.REST.Common.Response.v2_0.IdentityProviderAssertion.IdentityProviderAssertionRequestResponseModel
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-catchpoint-symphony-rest-common-response-v2-0-identity-provider-assertion-identity-provider-assertion-request-response-model
- name: Catchpoint.Symphony.REST.Common.Response.APIResponse_1_System.Collections.Generic.List_1_System.String
  property_count: 6
  slug: catchpoint-catchpoint-symphony-rest-common-response-apiresponse-1-system-collections-generic-list-1-system-string
- name: Catchpoint.Symphony.REST.Common.Response.v2_0.Alert.AlertUpdateModel
  property_count: 5
  slug: catchpoint-catchpoint-symphony-rest-common-response-v2-0-alert-alert-update-model
- name: Catchpoint.Symphony.REST.Common.Response.v2_0.Contact.ContactAPIModel
  property_count: 29
  slug: catchpoint-catchpoint-symphony-rest-common-response-v2-0-contact-contact-apimodel
- name: Microsoft.AspNetCore.JsonPatch.Operations.Operation
  property_count: 4
  slug: catchpoint-microsoft-asp-net-core-json-patch-operations-operation
jsonld:
- class_count: 120
  name: Catchpoint Context
  property_count: 224
  slug: catchpoint-context
layout: provider
modified: '2026-10-06'
name: Catchpoint
nav: Providers
network: true
overview: 'Catchpoint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Account API, Alerts API, Assertions API, and 28 more. Tagged areas include Company, DevOps, Monitoring, Observability, and Internet Performance Monitoring.


  The Catchpoint catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Catchpoint''s developer surface includes CLI, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 44 more developer resources.'
plans:
- name: Catchpoint Plans Pricing
  plan_count: 3
  slug: catchpoint-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Catchpoint API Rules
  rule_count: 50
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 6
  slug: catchpoint-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.65
  coverage:
    artifact_dirs: 48
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 92.6
    contract_governance: 22.0
    contract_quality: 60.5
    developer_ergonomics: 69.2
    discoverability: 85.7
    operational_transparency: 57.1
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 31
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/catchpoint/catchpoint-2026-07-25T204806.png
security:
- kind: authentication
  name: Catchpoint Authentication
  slug: catchpoint-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Catchpoint Domain Security
  slug: catchpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Catchpoint Trust Center
  slug: catchpoint-trust-center
  summary_line: SOC 2 Type 2, ISO 27001
skill_count: 2
skills:
- name: provision-a-catchpoint-synthetic-test
  slug: catchpoint-provision-synthetic-test
  url: https://artifacts.apis.io/catchpoint/skills/catchpoint-provision-synthetic-test.md
- name: triage-catchpoint-alerts
  slug: catchpoint-triage-alerts
  url: https://artifacts.apis.io/catchpoint/skills/catchpoint-triage-alerts.md
slug: catchpoint
tags:
- Company
- DevOps
- Monitoring
- Observability
- Internet Performance Monitoring
- Synthetic Monitoring
- Real User Monitoring
- Network Monitoring
- BGP Monitoring
- Digital Experience Monitoring
website: https://www.catchpoint.com/
---
