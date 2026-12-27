---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 215
  human_in_the_loop: 5
  name: Rapid7 Agentic Access
  operation_count: 459
  slug: rapid7-agentic-access
  summary_line: 459 operations · 215 acting · 5 human-in-the-loop
api_count: 3
apis:
- description: REST API for the InsightVM vulnerability management product, exposing assets, scans, vulnerabilities, remediation projects, and reports. Authentication uses an Insight Platform API key in the `X-Api-K
  name: Rapid7 InsightVM Cloud API
  slug: insightvm-api
- description: Cross-product REST API for the Insight Platform that covers user and key management, organizations, audit logs, and platform-level integrations. Authentication uses `X-Api-Key` against the regional en
  name: Rapid7 Insight Platform API
  slug: insight-platform-api
- description: REST API for the InsightIDR SIEM/XDR product covering investigations, alerts, log search, threats, and SOC workflows. Authentication uses `X-Api-Key` against the regional Insight Platform endpoint.
  name: Rapid7 InsightIDR API
  slug: insightidr-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An API used to find and search InsightIDR accounts. See https://docs.rapid7.com/insightidr/users-and-accounts-on-your-domain for further information on accounts.
  name: Rapid7 Accounts API
  phrasing_intents:
  - id: searchAccounts
    intent: Search accounts
    question: How do I find an InsightIDR user by email or domain?
  - id: findAccountByRrn
    intent: Get an account by RRN
    question: How do I look up a single user account by its RRN?
  phrasing_ops: 2
  slug: rapid7-accounts-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Provides access administrative operations and procedures.
  name: Rapid7 Administration API
  phrasing_intents:
  - id: executeCommand
    intent: Run a console command
    question: How do I run a command on the Security Console from the API?
  - id: getInfo
    intent: Get host and version information
    question: What host and version details does the Security Console report?
  - id: getLicense
    intent: Get the current license
    question: Which features and limits does my current license allow?
  - id: activateLicense
    intent: Activate a license key or file
    question: How do I license the Security Console with an activation key?
  - id: getProperties
    intent: Get system properties
    question: What system properties are configured on the Security Console?
  - id: getSettings
    intent: Get administration settings
    question: What administration settings are currently configured on the console?
  phrasing_ops: 6
  slug: rapid7-administration-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: 'An App <i>owns</i> Scan Configs, Schedules, Scans and Vulnerabilities; you must create an App in order to create any of these other resources. Consequently, if an App is deleted it will delete all of '
  name: Rapid7 Apps API
  phrasing_intents:
  - id: get-apps
    intent: List web apps in InsightAppSec
    question: Which web apps are set up in InsightAppSec?
  - id: create-app
    intent: Create a web app
    question: How do I add a new web app to InsightAppSec?
  - id: get-app
    intent: Get a web app
    question: What details are stored for one web app?
  - id: update-app
    intent: Rename or redescribe a web app
    question: Can I rename an existing web app?
  - id: delete-app
    intent: Delete a web app
    question: How do I remove a web app I no longer test?
  - id: get-app-tags
    intent: List tags on a web app
    question: Which tags are applied to a web app?
  - id: add-app-tag
    intent: Tag a web app
    question: How do I tag a web app?
  - id: remove-app-tag
    intent: Untag a web app
    question: How do I remove a tag from a web app?
  phrasing_ops: 11
  slug: rapid7-apps-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for managing assets. Assets can be created under the <a href="#operation/createAssetUsingPOST">Site Assets</a> resource.
  name: Rapid7 Asset API
  phrasing_intents:
  - id: getAssets
    intent: List all assets
    question: Which assets do I have access to in InsightVM?
  - id: createAsset
    intent: Create or update an asset
    question: How do I add a new asset to a site?
  - id: findAssets
    intent: Search assets with filters
    question: How do I find assets that match certain criteria?
  - id: getAsset
    intent: Get an asset
    question: What are the details of one asset?
  - id: deleteAsset
    intent: Delete an asset
    question: How do I remove an asset from the inventory?
  - id: getAssetDatabases
    intent: List databases on an asset
    question: Which databases were found on an asset?
  - id: getAssetFiles
    intent: List files on an asset
    question: What files were discovered on an asset?
  - id: getAssetServices
    intent: List services on an asset
    question: Which services are running on an asset?
  phrasing_ops: 25
  slug: rapid7-asset-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources for managing and viewing the mechanisms used to automatically discover assets.
  name: Rapid7 Asset Discovery API
  phrasing_intents:
  - id: getDiscoveryConnections
    intent: List discovery connections
    question: Which discovery connections are configured for asset discovery?
  - id: getDiscoveryConnection
    intent: Get a discovery connection
    question: What are the settings of one discovery connection?
  - id: reconnectDiscoveryConnection
    intent: Reconnect a discovery connection
    question: How do I force a discovery connection to reconnect?
  - id: getSonarQueries
    intent: List Sonar queries
    question: What Sonar queries do I have for asset discovery?
  - id: createSonarQuery
    intent: Create a Sonar query
    question: How do I save a new Sonar query to discover assets?
  - id: sonarQuerySearch
    intent: Run a Sonar query against assets
    question: How do I discover assets matching a Sonar query?
  - id: getSonarQuery
    intent: Get a Sonar query
    question: What criteria does one Sonar query use?
  - id: updateSonarQuery
    intent: Update a Sonar query
    question: How do I change the criteria of a Sonar query?
  phrasing_ops: 10
  slug: rapid7-asset-discovery-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for managing asset groups.
  name: Rapid7 Asset Group API
  phrasing_intents:
  - id: getAgents
    intent: List discovery agents
    question: Which discovery agents are reporting in InsightVM?
  - id: getAssetGroups
    intent: List asset groups
    question: What asset groups exist in my environment?
  - id: createAssetGroup
    intent: Create an asset group
    question: How do I create a dynamic asset group that auto-updates its members?
  - id: getAssetGroup
    intent: Get an asset group
    question: What are the details of one asset group?
  - id: updateAssetGroup
    intent: Update an asset group
    question: How do I rename an existing asset group?
  - id: deleteAssetGroup
    intent: Delete an asset group
    question: How do I delete an asset group?
  - id: getAssetGroupAssets
    intent: List an asset group's assets
    question: Which assets belong to a given asset group?
  - id: updateAssetGroupAssets
    intent: Replace all assets in a static asset group
    question: How do I replace every asset in a static asset group?
  phrasing_ops: 22
  slug: rapid7-asset-group-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An API used to find and search InsightIDR assets. See https://docs.rapid7.com/insightidr/assets-on-your-domain for further information on assets.
  name: Rapid7 Assets API
  phrasing_intents:
  - id: searchAssets
    intent: Search assets
    question: How do I find all assets matching a search query?
  - id: findAssetByRrn
    intent: Get an asset by RRN
    question: How do I look up a single asset using its RRN?
  phrasing_ops: 2
  slug: rapid7-assets-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An API used to upload, list, download and delete attachments. For example, the create API can be used to upload an attachment.
  name: Rapid7 Attachments API
  phrasing_intents:
  - id: listAttachments
    intent: List attachments by target
    question: Which attachments are attached to a particular investigation?
  - id: uploadAttachment
    intent: Upload an attachment
    question: How do I upload a file as an attachment?
  - id: downloadAttachment
    intent: Download an attachment
    question: How do I download an attachment by its RRN?
  - id: deleteAttachment
    intent: Delete an attachment
    question: How do I delete an attachment?
  - id: getAttachment
    intent: Get an attachment's metadata
    question: What metadata is stored for an attachment?
  phrasing_ops: 5
  slug: rapid7-attachments-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An Attack Template describes <i>if</i> and <i>how</i> Attacks should be executed during the execution of a Scan. There exist pre-defined, system-provided and immutable templates, as well as custom tem
  name: Rapid7 Attack Templates API
  phrasing_intents:
  - id: get-attack-templates
    intent: List attack templates
    question: Which attack templates are available for my application?
  - id: create-attack-template
    intent: Create an attack template
    question: How do I define a new attack template for my app?
  - id: get-attack-modules-configs
    intent: List attack module default configs
    question: What default configurations exist for attack modules?
  - id: get-attack-template
    intent: Get an attack template
    question: What settings does a specific attack template have?
  - id: update-attack-template
    intent: Update an attack template
    question: Can I change the severity prioritization of an existing attack template?
  - id: delete-attack-template
    intent: Delete an attack template
    question: How do I remove an attack template I no longer use?
  - id: get-attack-modules
    intent: List modules in an attack template
    question: Which attack modules are included in an attack template?
  - id: create-attack-module
    intent: Add an attack module to a template
    question: How do I add a new attack module to an existing template?
  phrasing_ops: 10
  slug: rapid7-attack-templates-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: A blackout is a period of time when all scanning activities for the specified scope are blocked. A blackout can be scoped globally or to a specific App, this is implied by the <code>scope</code> prope
  name: Rapid7 Blackouts API
  phrasing_intents:
  - id: get-blackouts
    intent: List blackout windows
    question: Which blackout windows are scheduled on my app?
  - id: create-blackout
    intent: Create a blackout window
    question: How do I schedule a blackout window for a maintenance window?
  - id: get-blackout
    intent: Get a blackout window
    question: When does a particular blackout start and end?
  - id: update-blackout
    intent: Update a blackout window
    question: Can I change the dates of an existing blackout?
  - id: delete-blackout
    intent: Delete a blackout window
    question: How do I remove a blackout I scheduled by mistake?
  phrasing_ops: 5
  slug: rapid7-blackouts-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An API used to manage collectors for an organization.
  name: Rapid7 Collectors API
  phrasing_intents:
  - id: addCollector
    intent: Add a new collector
    question: How do I register a new collector with a registration key?
  phrasing_ops: 1
  slug: rapid7-collectors-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An API used to find, create, and delete comments. For example, these APIs can be used to create a comment for a particular investigation.
  name: Rapid7 Comments API
  phrasing_intents:
  - id: updateComment
    intent: Change a comment's visibility
    question: How do I make a comment visible to everyone?
  - id: listComments
    intent: List comments on a target
    question: Which comments have been left on an investigation?
  - id: createComment
    intent: Add a comment to a target
    question: How do I leave a comment on an investigation?
  - id: getComment
    intent: Get a comment by RRN
    question: What does a specific comment say?
  - id: deleteComment
    intent: Delete a comment
    question: How do I remove a comment I posted?
  phrasing_ops: 5
  slug: rapid7-comments-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An API used to add and replace indicators for Community Threats. See https://insightidr.help.rapid7.com/docs/threats#section-threat-api for further information on how to generate threat keys.
  name: Rapid7 Community Threats API
  phrasing_intents:
  - id: createCommunityThreat
    intent: Create a community threat
    question: How do I add indicators to a community threat to share with other users?
  - id: replaceIndicators
    intent: Replace a community threat's indicators
    question: How do I overwrite the indicators on a community threat I already submitted?
  - id: addIndicators
    intent: Add indicators to a community threat
    question: How do I append indicators to a threat I already submitted to the community?
  - id: deleteCommunityThreat
    intent: Delete a community threat
    question: How do I remove a community threat I created?
  phrasing_ops: 4
  slug: rapid7-community-threats-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for managing shared credentials.
  name: Rapid7 Credential API
  phrasing_intents:
  - id: getSharedCredentials
    intent: List shared credentials
    question: Which credentials are shared across my sites?
  - id: createSharedCredential
    intent: Create a shared credential
    question: How do I add a new account credential that can be shared across sites?
  - id: deleteAllSharedCredentials
    intent: Delete all shared credentials
    question: Can I wipe every shared credential from all sites at once?
  - id: getSharedCredential
    intent: Get a shared credential
    question: What account and site assignment does one shared credential have?
  - id: updateSharedCredential
    intent: Update a shared credential
    question: How do I change the account or description of an existing shared credential?
  - id: deleteSharedCredential
    intent: Delete a shared credential
    question: How do I remove one shared credential from a site?
  phrasing_ops: 6
  slug: rapid7-credential-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An Engine Group is a resource which defines a container for a logical grouping of Engines and therefore the purpose of assigning Scans to one of those Engines. Any created Engine Group can contain 0 o
  name: Rapid7 Engine Groups API
  phrasing_intents:
  - id: get-engine-groups
    intent: List application security engine groups
    question: Which engine groups exist in my application security account?
  - id: create-engine-group
    intent: Create an application security engine group
    question: How do I group my application security engines together?
  - id: get-engine-group
    intent: Get an application security engine group
    question: What engines are in a particular engine group?
  - id: update-engine-group
    intent: Update an application security engine group
    question: Can I rename an existing engine group?
  - id: delete-engine-group
    intent: Delete an application security engine group
    question: How do I remove an engine group I no longer use?
  - id: get-engine-group-engines
    intent: List engines in an engine group
    question: Which engines belong to a given engine group?
  phrasing_ops: 6
  slug: rapid7-engine-groups-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An Engine encapsulates the state and high-level attributes of the components which may be installed and running on a specific On-Premise host. The status of an Engine is not mutable via the API; it re
  name: Rapid7 Engines API
  phrasing_intents:
  - id: get-engines
    intent: List engines
    question: Which engines are available for my app?
  - id: create-engine
    intent: Create an engine
    question: How do I create a new engine for my app?
  - id: get-engine
    intent: Get an engine
    question: What status is a particular engine in?
  - id: update-engine
    intent: Update an engine
    question: How do I change an engine's auto-upgrade setting?
  - id: delete-engine
    intent: Delete an engine
    question: How do I remove an engine I no longer use?
  - id: get-engine-credential
    intent: Get an engine's credential
    question: Where do I find the credential for an engine?
  - id: regenerate-engine-credential
    intent: Regenerate an engine's credential
    question: How do I rotate an engine's credential?
  - id: delete-engine-credential
    intent: Delete an engine's credential
    question: How do I revoke an engine's credential?
  phrasing_ops: 9
  slug: rapid7-engines-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Files are used primarily to manage content that can be required to successfully scan an App. For example, many supported methods of configuring authentication in a Scan Config require a payload and si
  name: Rapid7 Files API
  phrasing_intents:
  - id: get-files
    intent: List files in an app
    question: What files are stored in an application?
  - id: create-file
    intent: Create a file in an app
    question: How do I add a new file to an application?
  - id: get-file
    intent: Get a file's information or content
    question: Can I download the content of a file?
  - id: update-file
    intent: Update a file's details
    question: How do I rename an existing file?
  - id: upload-file
    intent: Upload a file's content
    question: How do I upload the actual content of a file?
  - id: delete-file
    intent: Delete an uploaded file
    question: How do I remove an uploaded file from an application?
  phrasing_ops: 6
  slug: rapid7-files-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An API used to retrieve health metrics of an organization.
  name: Rapid7 Health Metrics API
  phrasing_intents:
  - id: getMetrics
    intent: Get health metrics for an organization
    question: How healthy is my organization's security data ingestion?
  phrasing_ops: 1
  slug: rapid7-health-metrics-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: The Investigations API from Rapid7 — 4 operation(s) for investigations.
  name: Rapid7 Investigations API
  phrasing_intents:
  - id: setStatus
    intent: Set an investigation's status
    question: How do I mark an investigation as closed or resolved?
  - id: assignUserToInvestigation
    intent: Assign a user to an investigation
    question: How do I assign a colleague to an investigation?
  - id: bulkCloseInvestigations
    intent: Close investigations in bulk
    question: Can I close many investigations created by a detection rule at once?
  - id: listInvestigations
    intent: List investigations
    question: Which investigations were created in a given time window?
  phrasing_ops: 4
  slug: rapid7-investigations-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An API used to find and search InsightIDR local accounts. See https://docs.rapid7.com/insightidr/users-and-accounts-on-your-domain for further information on local accounts.
  name: Rapid7 Local Accounts API
  phrasing_intents:
  - id: searchLocalAccounts
    intent: Search local accounts on assets
    question: Which local accounts exist on a particular asset?
  - id: getLocalAccountByRrn
    intent: Get a local account by RRN
    question: How do I look up a local account when I know its RRN?
  phrasing_ops: 2
  slug: rapid7-local-accounts-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for managing policies.
  name: Rapid7 Policy API
  phrasing_intents:
  - id: getPoliciesForAsset
    intent: List policies and compliance for an asset
    question: Which policies does a particular asset fail?
  - id: getAssetPolicyChildren
    intent: List rules or groups under a policy on an asset
    question: What rules or groups sit directly under a policy for an asset?
  - id: getAssetPolicyGroupChildren
    intent: List rules or groups under a policy group for an asset
    question: What rules and subgroups are directly under a policy group for a specific asset?
  - id: getPolicyGroupRulesWithAssetAssessment
    intent: List rules under a policy group with an asset's results
    question: What does each rule under a policy group report for a specific asset?
  - id: getAssetPolicyRulesSummary
    intent: Summarize an asset's compliance against a policy's rules
    question: How does an asset do against the rules of one policy?
  - id: getPolicies
    intent: List policies
    question: What policies are defined in InsightVM?
  - id: getPolicyChildren
    intent: List rules or groups under a policy
    question: What rules or groups sit directly under a policy?
  - id: getPolicy
    intent: Get a policy
    question: What are the details of a policy?
  phrasing_ops: 26
  slug: rapid7-policy-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Policy Override Resource Controller
  name: Rapid7 Policy Override API
  phrasing_intents:
  - id: getAssetPolicyOverrides
    intent: List policy overrides on an asset
    question: Which policy overrides are defined on a particular asset?
  - id: getPolicyOverrides
    intent: List policy overrides across the system
    question: What policy overrides exist across all assets?
  - id: createPolicyOverride
    intent: Submit a policy override
    question: How do I override a policy rule for a scope?
  - id: getPolicyOverride
    intent: Get a policy override
    question: What scope and state does a given policy override have?
  - id: deletePolicyOverride
    intent: Remove a policy override
    question: How do I remove a policy override I no longer need?
  - id: getPolicyOverrideExpiration
    intent: Get a policy override's expiration date
    question: When does a policy override expire?
  - id: setPolicyOverrideExpiration
    intent: Set a policy override's expiration date
    question: How do I extend the expiry of a policy override?
  - id: setPolicyOverrideStatus
    intent: Approve, reject or recall a policy override
    question: How do I approve a pending policy override?
  phrasing_ops: 8
  slug: rapid7-policy-override-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources for determining the details required to remediate vulnerabilities.
  name: Rapid7 Remediation API
  phrasing_intents:
  - id: getAssetVulnerabilitySolutions
    intent: Get the best fix for a vulnerability on an asset
    question: What is the most recent and cost-effective way to fix a vulnerability on a specific asset?
  phrasing_ops: 1
  slug: rapid7-remediation-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for managing and generating reports. Reports are broadly categorized into `document`, `export`, and `file` types. `document` reports use section-based report templates to cont
  name: Rapid7 Report API
  phrasing_intents:
  - id: getReportFormats
    intent: List report output formats
    question: Which file formats can a report be generated in, like PDF or XML?
  - id: getReportTemplates
    intent: List report templates
    question: What report templates are available for customizing report content?
  - id: getReportTemplate
    intent: Get a report template
    question: What content does a specific report template include?
  - id: getReports
    intent: List report configurations
    question: Which report configurations are defined in InsightVM?
  - id: createReport
    intent: Create a report configuration
    question: How do I create a new report that runs on a schedule?
  - id: getReport
    intent: Get a report configuration
    question: What are the settings of a specific report?
  - id: updateReport
    intent: Update a report configuration
    question: How do I change the schedule or recipients of an existing report?
  - id: deleteReport
    intent: Delete a report configuration
    question: How do I delete a report configuration?
  phrasing_ops: 13
  slug: rapid7-report-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: 'Reports provide the ability to share information with stakeholders at both scan and app levels. The following table lists the report templates and the various formats that are available: <table> <thea'
  name: Rapid7 Reports API
  phrasing_intents:
  - id: get-reports
    intent: List generated reports
    question: Which reports have been generated in my account?
  - id: generate-report
    intent: Generate a compliance or vulnerability report
    question: How do I generate a PCI or OWASP compliance report?
  - id: get-report
    intent: Get a report's information or download its contents
    question: Can I download a generated report as a PDF?
  - id: delete-report
    intent: Delete a generated report
    question: How do I delete a report I no longer need?
  phrasing_ops: 4
  slug: rapid7-reports-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Provides access to primary entry point for discovering the available resources in this API.
  name: Rapid7 Root API
  phrasing_intents:
  - id: resources
    intent: List the API's available endpoints
    question: Which endpoints does the InsightVM API support?
  phrasing_ops: 1
  slug: rapid7-root-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for managing scans.
  name: Rapid7 Scan API
  phrasing_intents:
  - id: getScans
    intent: List all scans
    question: Which vulnerability scans have been run across my network?
  - id: getScan
    intent: Get a scan
    question: What are the details of one specific scan?
  - id: setScanStatus
    intent: Pause, resume or stop a scan
    question: How do I pause a scan that is still running?
  - id: getSiteScans
    intent: List scans for a site
    question: What scans have been run against a particular site?
  - id: startScan
    intent: Start a scan on a site
    question: How do I kick off a new vulnerability scan for a site?
  phrasing_ops: 5
  slug: rapid7-scan-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: A Scan Config defines all the necessary information required to perform a Scan of an App. An App <i>must</i> be created prior to creating a Scan Config. It is the main document that describes <i>what<
  name: Rapid7 Scan Configs API
  phrasing_intents:
  - id: get-scan-configs
    intent: List scan configurations
    question: Which scan configurations are set up for my web apps?
  - id: create-scan-config
    intent: Create a scan configuration
    question: How do I create a new scan config for an app?
  - id: get-scan-configs-options-default
    intent: Get the default scan config options
    question: What are the default options for a new scan config?
  - id: get-scan-config
    intent: Get a scan configuration
    question: How do I view one scan config's settings?
  - id: update-scan-config
    intent: Update a scan configuration
    question: How do I change the app or attack template on an existing scan config?
  - id: delete-scan-config
    intent: Delete a scan configuration
    question: How do I remove a scan config I no longer need?
  - id: get-scan-config-options
    intent: Get a scan config's options
    question: How do I see the crawl, auth and proxy settings of a scan config?
  - id: update-scan-config-options
    intent: Replace a scan config's options
    question: How do I overwrite all of a scan config's options at once?
  phrasing_ops: 9
  slug: rapid7-scan-configs-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for managing scan engines.
  name: Rapid7 Scan Engine API
  phrasing_intents:
  - id: getScanEnginePools
    intent: List scan engine pools
    question: Which scan engine pools can I assign engines to?
  - id: createScanEnginePool
    intent: Create a scan engine pool
    question: How do I group scan engines into a pool?
  - id: getEnginePool
    intent: Get a scan engine pool
    question: Which engines are in a particular engine pool?
  - id: updateScanEnginePool
    intent: Update a scan engine pool
    question: Can I rename an existing scan engine pool?
  - id: removeScanEnginePool
    intent: Delete a scan engine pool
    question: How do I remove an engine pool I no longer use?
  - id: getScanEnginePoolScanEngines
    intent: List engines in an engine pool
    question: Which scan engines are in a given engine pool?
  - id: setScanEnginePoolScanEngines
    intent: Replace engines in an engine pool
    question: How do I replace every engine in a pool at once?
  - id: addScanEnginePoolScanEngine
    intent: Add an engine to an engine pool
    question: Can I add one scan engine to an existing engine pool?
  phrasing_ops: 22
  slug: rapid7-scan-engine-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Scan Template Resource Controller
  name: Rapid7 Scan Template API
  phrasing_intents:
  - id: getScanTemplates
    intent: List scan templates
    question: What scan templates are available for scheduling scans?
  - id: createScanTemplate
    intent: Create a scan template
    question: How do I create a new scan template with discovery and policy checks?
  - id: getScanTemplate
    intent: Get a scan template
    question: What discovery and vulnerability settings does a specific scan template use?
  - id: updateScanTemplate
    intent: Update a scan template
    question: How do I change the maximum parallel assets in an existing scan template?
  - id: deleteScanTemplate
    intent: Delete a scan template
    question: How do I delete a scan template I no longer use?
  phrasing_ops: 5
  slug: rapid7-scan-template-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: A Scan encapsulates all the information for a single execution of the criteria defined in the provided Scan Config. An App and a Scan Config <i>must</i> be created prior to submitting a Scan. All Scan
  name: Rapid7 Scans API
  phrasing_intents:
  - id: get-scans
    intent: List application security scans
    question: Which web application security scans have been run?
  - id: submit-scan
    intent: Submit a new web app security scan
    question: How do I start a new application security scan?
  - id: get-scan
    intent: Get a web app security scan
    question: What is the status of a particular application security scan?
  - id: delete-scan
    intent: Delete a web app security scan
    question: Can I delete an application security scan?
  - id: get-scan-action
    intent: Check the current action on a scan
    question: Is there a current action on a web app security scan?
  - id: submit-scan-action
    intent: Submit an action on a scan
    question: How do I approve or reject a finding on a scan?
  - id: get-scan-engine-events
    intent: Get engine events from a scan
    question: What did the scanner engine events report for a scan?
  - id: get-scan-execution-details
    intent: Get real-time execution details of a scan
    question: How far along is a web app security scan right now?
  phrasing_ops: 9
  slug: rapid7-scans-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: A Schedule defines the automated execution of a Scan, using a specified Scan Config. Both the App and Scan Config must be created prior to creating a Schedule. There are two options available to speci
  name: Rapid7 Schedules API
  phrasing_intents:
  - id: get-schedules
    intent: List scan schedules
    question: Which recurring scan schedules are set up in InsightAppSec?
  - id: create-schedule
    intent: Create a recurring scan schedule
    question: How do I set up a recurring scan that runs on a schedule?
  - id: get-schedule
    intent: Get a scan schedule
    question: When does a particular recurring scan run?
  - id: update-schedule
    intent: Update a scan schedule
    question: How do I change the scan config or first run time of an existing schedule?
  - id: delete-schedule
    intent: Delete a scan schedule
    question: How do I stop a recurring scan by deleting its schedule?
  phrasing_ops: 5
  slug: rapid7-schedules-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: A global Search API is exposed to facilitate the execution of user-defined queries that can perform a Search across the supported resource types exposed via the API. Each Search Request must specify b
  name: Rapid7 Search API
  phrasing_intents:
  - id: perform-search
    intent: Search InsightAppSec resources
    question: How do I find all vulnerabilities matching a query?
  phrasing_ops: 1
  slug: rapid7-search-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for managing sites.
  name: Rapid7 Site API
  phrasing_intents:
  - id: getSiteAssets
    intent: List assets linked to a site
    question: Which assets are linked to a particular site?
  - id: removeSiteAssets
    intent: Remove all assets from a site
    question: How do I unlink every asset from a site?
  - id: getSites
    intent: List accessible sites
    question: What sites can I access?
  - id: createSite
    intent: Create a new site
    question: How do I create a new site with a scan template?
  - id: getSite
    intent: Get a site
    question: What are the details of one site?
  - id: updateSite
    intent: Update a site's configuration
    question: How do I change a site's name, importance and scan template?
  - id: deleteSite
    intent: Delete a site
    question: How do I delete a site?
  - id: getSiteAlerts
    intent: List all alerts defined in a site
    question: What alerts are defined in a site?
  phrasing_ops: 84
  slug: rapid7-site-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for managing tags.
  name: Rapid7 Tag API
  phrasing_intents:
  - id: getTags
    intent: List tags
    question: What tags exist in InsightVM?
  - id: createTag
    intent: Create a tag
    question: How do I create a tag to group assets by risk level?
  - id: getTag
    intent: Get a tag
    question: What search criteria does a specific tag use?
  - id: updateTag
    intent: Update a tag's name and type
    question: How do I rename an existing tag?
  - id: deleteTag
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  - id: getTagAssetGroups
    intent: List asset groups tagged with a tag
    question: Which asset groups carry a given tag?
  - id: setTaggedAssetGroups
    intent: Set the asset groups a tag applies to
    question: How do I make a tag apply to certain asset groups?
  - id: untagAllAssetGroups
    intent: Remove all asset group associations from a tag
    question: How do I detach a tag from every asset group?
  phrasing_ops: 21
  slug: rapid7-tag-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Tags are customer-defined labels that can be used for a variety of purposes. The management of Tags is performed by this API, and other APIs facilitate applying these Tags to other resources. These ap
  name: Rapid7 Tags API
  phrasing_intents:
  - id: get-tags
    intent: List tags
    question: What tags are defined in InsightAppSec?
  - id: create-tag
    intent: Create a tag
    question: How do I create a new tag for my web apps?
  - id: get-tag
    intent: Get a tag
    question: What name and creator does a specific tag have?
  - id: update-tag
    intent: Update a tag
    question: How do I rename an existing tag?
  - id: delete-tag
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  phrasing_ops: 5
  slug: rapid7-tags-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: A Target essentially specifies an allowlisted Fully Qualified Domain Name (FQDN) which can be Scanned by InsightAppSec. A Target can be created, edited and deleted by an API consumer provided the perm
  name: Rapid7 Targets API
  phrasing_intents:
  - id: get-targets
    intent: List targets
    question: Which domains are in my targets list?
  - id: create-target
    intent: Add a target domain
    question: How do I add a new domain to my targets?
  - id: get-target
    intent: Get a target
    question: What are the details of one target?
  - id: update-target
    intent: Update a target
    question: How do I change the domain of an existing target?
  - id: delete-target
    intent: Delete an application target
    question: How do I remove an app target I no longer need to test?
  phrasing_ops: 5
  slug: rapid7-targets-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for managing users, permissions, and privileges.
  name: Rapid7 User API
  phrasing_intents:
  - id: getAuthenticationSources
    intent: List authentication sources
    question: Which authentication sources are available for users?
  - id: getAuthenticationSource
    intent: Get an authentication source
    question: What details are stored for one authentication source?
  - id: getAuthenticationSourceUsers
    intent: List users of an authentication source
    question: Which user accounts use a particular authentication source?
  - id: getPrivileges
    intent: List user privileges
    question: What privileges can be granted to roles?
  - id: getPrivilege
    intent: Get a privilege
    question: What does a specific privilege allow?
  - id: getUsersWithPrivilege
    intent: List users granted a privilege
    question: Which users have a particular privilege?
  - id: getRoles
    intent: List user roles
    question: What roles can users be assigned?
  - id: getRole
    intent: Get a role
    question: What privileges does a specific role grant?
  phrasing_ops: 32
  slug: rapid7-user-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: An API used to find and search InsightIDR users. See https://docs.rapid7.com/insightidr/users-and-accounts-on-your-domain for further information on users.
  name: Rapid7 Users API
  phrasing_intents:
  - id: searchUsers
    intent: Search users by name or domain
    question: How do I find users by first or last name?
  - id: getUserByRrn
    intent: Get a user by RRN
    question: How do I look up a user when I only have their RRN?
  phrasing_ops: 2
  slug: rapid7-users-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: The Variances Documentation API from Rapid7 — 2 operation(s) for variances documentation.
  name: Rapid7 Variances Documentation API
  phrasing_intents:
  - id: get-documentation-by-variances
    intent: Get CWE/CVE fix documentation for variances
    question: What CWE and CVE details come with a vulnerability variance?
  - id: get-documentation-by-variance
    intent: Get CWE/CVE documentation for one variance
    question: What CWE and CVE details exist for a single vulnerability variance?
  phrasing_ops: 2
  slug: rapid7-variances-documentation-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: A Vulnerability is a resource that encapsulates any information found by any Scan over the lifetime of an App, that <i>may</i> identify where and how an App could be exploited. Each Vulnerability cont
  name: Rapid7 Vulnerabilities API
  phrasing_intents:
  - id: get-modules
    intent: List all attack modules
    question: Which attack modules does InsightAppSec support?
  - id: get-module
    intent: Get one attack module
    question: How do I see the metadata of a single module?
  - id: get-attack
    intent: Get metadata about an application attack
    question: What payloads and details does a particular application attack contain?
  - id: get-attack-documentation
    intent: Get an attack's documentation
    question: Where can I read the documentation for a specific attack?
  - id: get-vulnerabilities
    intent: List vulnerabilities
    question: Which vulnerabilities have been found in my application?
  - id: get-vulnerability
    intent: Get one vulnerability
    question: How do I see the details of a single vulnerability?
  - id: update-vulnerability
    intent: Update a vulnerability's status or severity
    question: How do I mark a vulnerability as resolved?
  - id: get-vulnerability-discoveries
    intent: List a vulnerability's discoveries
    question: When and where was a vulnerability discovered?
  phrasing_ops: 9
  slug: rapid7-vulnerabilities-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for viewing vulnerability content and managing exceptions.
  name: Rapid7 Vulnerability API
  phrasing_intents:
  - id: getExploits
    intent: List known exploits
    question: What exploits are known to exist in InsightVM?
  - id: getExploit
    intent: Get an exploit
    question: What details are stored for a specific exploit?
  - id: getExploitVulnerabilities
    intent: List exploits' vulnerable targets
    question: Which vulnerabilities can a specific exploit reach?
  - id: getMalwareKits
    intent: List known malware kits
    question: What malware kits are known to exist?
  - id: getMalwareKit
    intent: Get a malware kit
    question: What details are stored for a specific malware kit?
  - id: getMalwareKitVulnerabilities
    intent: List vulnerabilities a malware kit targets
    question: Which vulnerabilities can a given malware kit attack?
  - id: getSolutions
    intent: List all remediation solutions
    question: What solutions exist to remediate vulnerabilities?
  - id: getSolution
    intent: Get a remediation solution
    question: What does a specific solution cover and how do I use it?
  phrasing_ops: 24
  slug: rapid7-vulnerability-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for view vulnerability checks that can be run as a part of vulnerability content.
  name: Rapid7 Vulnerability Check API
  phrasing_intents:
  - id: getVulnerabilityChecksForVulnerability
    intent: List checks that assess a vulnerability
    question: Which checks assess a particular vulnerability during a scan?
  - id: getVulnerabilityChecks
    intent: Search vulnerability checks
    question: How do I find checks that test for a specific vulnerability?
  - id: vulnerabilityCheck
    intent: Get one vulnerability check
    question: What does a single vulnerability check test for?
  - id: getVulnerabilityCheckTypes
    intent: List vulnerability check types
    question: What types group related vulnerability checks?
  phrasing_ops: 4
  slug: rapid7-vulnerability-check-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: A Vulnerability Comment is a resource that allows users to add context to the Vulnerability.
  name: Rapid7 Vulnerability Comments API
  phrasing_intents:
  - id: get-vulnerability-comments
    intent: List comments on a vulnerability
    question: What comments have been left on a particular vulnerability?
  - id: create-vulnerability-comment
    intent: Comment on a vulnerability
    question: How do I add a comment to a vulnerability?
  - id: get-vulnerability-comment
    intent: Get one vulnerability comment
    question: Who wrote a specific comment on a vulnerability?
  - id: update-vulnerability-comment
    intent: Edit a vulnerability comment
    question: How do I correct a typo in a comment on a vulnerability?
  - id: delete-vulnerability-comment
    intent: Delete a vulnerability comment
    question: How do I remove a comment from a vulnerability?
  phrasing_ops: 5
  slug: rapid7-vulnerability-comments-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Vulnerability Exception Resource Controller
  name: Rapid7 Vulnerability Exception API
  phrasing_intents:
  - id: getVulnerabilityExceptions
    intent: List vulnerability exceptions
    question: Which vulnerabilities have exceptions set on them?
  - id: createVulnerabilityException
    intent: Create a vulnerability exception
    question: How do I exempt a vulnerability from being reported?
  - id: getVulnerabilityException
    intent: Get a vulnerability exception
    question: What are the details of one vulnerability exception?
  - id: removeVulnerabilityException
    intent: Delete a vulnerability exception
    question: How do I remove a vulnerability exception?
  - id: getVulnerabilityExceptionExpiration
    intent: Get a vulnerability exception's expiry
    question: When does a vulnerability exception expire?
  - id: updateVulnerabilityExceptionExpiration
    intent: Set a vulnerability exception's expiration
    question: Can I make a vulnerability exception stop applying on a date in the future?
  - id: updateVulnerabilityExceptionStatus
    intent: Approve, reject or recall a vulnerability exception
    question: How do I approve a vulnerability exception?
  phrasing_ops: 7
  slug: rapid7-vulnerability-exception-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: A Vulnerability History resource represents the change applied to a specific Vulnerability at a point of time in its existence.
  name: Rapid7 Vulnerability History API
  phrasing_intents:
  - id: get-vulnerability-history
    intent: Get the change history of a vulnerability
    question: How has a vulnerability changed over time?
  phrasing_ops: 1
  slug: rapid7-vulnerability-history-api
- baseURL: https://us.api.insight.rapid7.com/vm/v4
  baseurl_source: declared
  description: Resources and operations for retrieving vulnerability results on assessed assets.
  name: Rapid7 Vulnerability Result API
  phrasing_intents:
  - id: getAssetServiceVulnerabilities
    intent: List vulnerabilities on a service
    question: Which vulnerabilities are open on a specific port of a service?
  - id: getAssetVulnerabilities
    intent: List all vulnerabilities on an asset
    question: What vulnerabilities does an asset have overall?
  - id: getAssetVulnerability
    intent: Get one vulnerability on an asset
    question: What are the details of a specific vulnerability on an asset?
  - id: getVulnerabilityValidations
    intent: List validations for a vulnerability
    question: Has a vulnerability on an asset been validated?
  - id: createVulnerabilityValidation
    intent: Validate a vulnerability on an asset
    question: How do I confirm a vulnerability is exploitable?
  - id: getVulnerabilityValidation
    intent: Get a vulnerability validation
    question: What does a specific validation on a vulnerability say?
  - id: deleteVulnerabilityValidation
    intent: Remove a vulnerability validation
    question: How do I remove a validation from a vulnerability?
  phrasing_ops: 7
  slug: rapid7-vulnerability-result-api
artifact_total: 319
collections:
- collection_type: open
  name: InsightAppSec API
  slug: open-insightappsec
- collection_type: open
  name: InsightIDR API
  slug: open-insightidr
- collection_type: open
  name: InsightVM API
  slug: open-insightvm-console-swagger
- collection_type: open
  name: InsightAppSec Accounts API
  slug: open-rapid7-accounts-api
- collection_type: open
  name: InsightAppSec Accounts Administration API
  slug: open-rapid7-administration-api
- collection_type: open
  name: InsightAppSec Accounts Apps API
  slug: open-rapid7-apps-api
- collection_type: open
  name: InsightAppSec Accounts Asset API
  slug: open-rapid7-asset-api
- collection_type: open
  name: InsightAppSec Accounts Asset Discovery API
  slug: open-rapid7-asset-discovery-api
- collection_type: open
  name: InsightAppSec Accounts Asset Group API
  slug: open-rapid7-asset-group-api
- collection_type: open
  name: InsightAppSec Accounts Assets API
  slug: open-rapid7-assets-api
- collection_type: open
  name: InsightAppSec Accounts Attachments API
  slug: open-rapid7-attachments-api
- collection_type: open
  name: InsightAppSec Accounts Attack Templates API
  slug: open-rapid7-attack-templates-api
- collection_type: open
  name: InsightAppSec Accounts Blackouts API
  slug: open-rapid7-blackouts-api
- collection_type: open
  name: InsightAppSec Accounts Collectors API
  slug: open-rapid7-collectors-api
- collection_type: open
  name: InsightAppSec Accounts Comments API
  slug: open-rapid7-comments-api
- collection_type: open
  name: InsightAppSec Accounts Community Threats API
  slug: open-rapid7-community-threats-api
- collection_type: open
  name: InsightAppSec Accounts Credential API
  slug: open-rapid7-credential-api
- collection_type: open
  name: InsightAppSec Accounts Engine Groups API
  slug: open-rapid7-engine-groups-api
- collection_type: open
  name: InsightAppSec Accounts Engines API
  slug: open-rapid7-engines-api
- collection_type: open
  name: InsightAppSec Accounts Files API
  slug: open-rapid7-files-api
- collection_type: open
  name: InsightAppSec Accounts Health Metrics API
  slug: open-rapid7-health-metrics-api
- collection_type: open
  name: InsightAppSec Accounts Investigations API
  slug: open-rapid7-investigations-api
- collection_type: open
  name: InsightAppSec Accounts Local Accounts API
  slug: open-rapid7-local-accounts-api
- collection_type: open
  name: InsightAppSec Accounts Policy API
  slug: open-rapid7-policy-api
- collection_type: open
  name: InsightAppSec Accounts Policy Override API
  slug: open-rapid7-policy-override-api
- collection_type: open
  name: InsightAppSec Accounts Remediation API
  slug: open-rapid7-remediation-api
- collection_type: open
  name: InsightAppSec Accounts Report API
  slug: open-rapid7-report-api
- collection_type: open
  name: InsightAppSec Accounts Reports API
  slug: open-rapid7-reports-api
- collection_type: open
  name: InsightAppSec Accounts Root API
  slug: open-rapid7-root-api
- collection_type: open
  name: InsightAppSec Accounts Scan API
  slug: open-rapid7-scan-api
- collection_type: open
  name: InsightAppSec Accounts Scan Configs API
  slug: open-rapid7-scan-configs-api
- collection_type: open
  name: InsightAppSec Accounts Scan Engine API
  slug: open-rapid7-scan-engine-api
- collection_type: open
  name: InsightAppSec Accounts Scan Template API
  slug: open-rapid7-scan-template-api
- collection_type: open
  name: InsightAppSec Accounts Scans API
  slug: open-rapid7-scans-api
- collection_type: open
  name: InsightAppSec Accounts Schedules API
  slug: open-rapid7-schedules-api
- collection_type: open
  name: InsightAppSec Accounts Search API
  slug: open-rapid7-search-api
- collection_type: open
  name: InsightAppSec Accounts Site API
  slug: open-rapid7-site-api
- collection_type: open
  name: InsightAppSec Accounts Tag API
  slug: open-rapid7-tag-api
- collection_type: open
  name: InsightAppSec Accounts Tags API
  slug: open-rapid7-tags-api
- collection_type: open
  name: InsightAppSec Accounts Targets API
  slug: open-rapid7-targets-api
- collection_type: open
  name: InsightAppSec Accounts User API
  slug: open-rapid7-user-api
- collection_type: open
  name: InsightAppSec Accounts Users API
  slug: open-rapid7-users-api
- collection_type: open
  name: InsightAppSec Accounts Variances Documentation API
  slug: open-rapid7-variances-documentation-api
- collection_type: open
  name: InsightAppSec Accounts Vulnerabilities API
  slug: open-rapid7-vulnerabilities-api
- collection_type: open
  name: InsightAppSec Accounts Vulnerability API
  slug: open-rapid7-vulnerability-api
- collection_type: open
  name: InsightAppSec Accounts Vulnerability Check API
  slug: open-rapid7-vulnerability-check-api
- collection_type: open
  name: InsightAppSec Accounts Vulnerability Comments API
  slug: open-rapid7-vulnerability-comments-api
- collection_type: open
  name: InsightAppSec Accounts Vulnerability Exception API
  slug: open-rapid7-vulnerability-exception-api
- collection_type: open
  name: InsightAppSec Accounts Vulnerability History API
  slug: open-rapid7-vulnerability-history-api
- collection_type: open
  name: InsightAppSec Accounts Vulnerability Result API
  slug: open-rapid7-vulnerability-result-api
common:
- group: commercial
  href: https://artifacts.apis.io/rapid7/plans/rapid7-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rapid7-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rapid7/rate-limits/rapid7-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rapid7-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rapid7/finops/rapid7-finops.yml
  title: ''
  type: FinOps
  url: finops/rapid7-finops.yml
- group: other
  href: https://artifacts.apis.io/rapid7/capabilities/rapid7-capability-edges.yml
  title: Rapid7 Business Capability Map
  type: CapabilityMap
  url: capabilities/rapid7-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rapid7/agentic-access/rapid7-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rapid7-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rapid7/security/rapid7-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rapid7-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rapid7/security/rapid7-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapid7-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rapid7/authentication/rapid7-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rapid7-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rapid7
- group: company
  title: ''
  type: Website
  url: https://www.rapid7.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rapid7.com
- group: other
  title: ''
  type: API Overview
  url: https://docs.rapid7.com/insight/api-overview/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rapid7.com/contact/
- group: start
  title: ''
  type: Signup
  url: https://insight.rapid7.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rapid7
- group: operate
  title: ''
  type: Community
  url: https://discuss.rapid7.com
- group: operate
  title: ''
  type: Support
  url: https://www.rapid7.com/services/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rapid7.com
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/rapid7/rapid7-bulk-export-mcp
- group: company
  title: ''
  type: Blog
  url: https://www.rapid7.com/rss.xml
created: '2026-05-11'
description: Rapid7 is a cybersecurity company providing the Insight Platform with products for vulnerability management (InsightVM), SIEM/XDR (InsightIDR), application security (InsightAppSec), cloud security (InsightCloudSec), and SOAR (InsightConnect). The Rapid7 Command/Insight Platform API exposes REST endpoints across regional hosts such as us.api.insight.rapid7.com for managing assets, vulnerabilities, investigations, and integrations. Authentication is performed with an organization or user API key passed in the `X-Api-Key` header.
examples:
- key_count: 6
  name: Rapid7 Addindicators Example
  slug: rapid7-addindicators-example
- key_count: 6
  name: Rapid7 Createcommunitythreat Example
  slug: rapid7-createcommunitythreat-example
- key_count: 6
  name: Rapid7 Getmetrics Example
  slug: rapid7-getmetrics-example
- key_count: 6
  name: Rapid7 Replaceindicators Example
  slug: rapid7-replaceindicators-example
finops:
- has_sources: false
  method: generated
  name: Rapid7 Finops
  primary_unit: ''
  service_category: API
  slug: rapid7-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rapid7.png
json_schemas:
- name: AccountV2
  property_count: 6
  slug: rapid7-accountv2
- name: AddCollectorRequest
  property_count: 3
  slug: rapid7-addcollectorrequest
- name: AddCollectorResponse
  property_count: 3
  slug: rapid7-addcollectorresponse
- name: AlertInfo
  property_count: 3
  slug: rapid7-alertinfo
- name: AlfDataFile
  property_count: 4
  slug: rapid7-alfdatafile
- name: app
  property_count: 1
  slug: rapid7-app
- name: AssetV2
  property_count: 2
  slug: rapid7-assetv2
- name: Assignee
  property_count: 2
  slug: rapid7-assignee
- name: AssignUserToInvestigationRequest
  property_count: 1
  slug: rapid7-assignusertoinvestigationrequest
- name: Attachment
  property_count: 7
  slug: rapid7-attachment
- name: attack_template
  property_count: 1
  slug: rapid7-attack-template
- name: AttackDocumentation
  property_count: 3
  slug: rapid7-attackdocumentation
- name: AttackerConfig
  property_count: 18
  slug: rapid7-attackerconfig
- name: AttackMetadata
  property_count: 4
  slug: rapid7-attackmetadata
- name: AttackModule
  property_count: 6
  slug: rapid7-attackmodule
- name: AttackTemplate
  property_count: 8
  slug: rapid7-attacktemplate
- name: AuthConfig
  property_count: 68
  slug: rapid7-authconfig
- name: AutoSequenceConfig
  property_count: 2
  slug: rapid7-autosequenceconfig
- name: BinaryContentType
  property_count: 1
  slug: rapid7-binarycontenttype
- name: BinaryExtension
  property_count: 1
  slug: rapid7-binaryextension
- name: Blackout
  property_count: 11
  slug: rapid7-blackout
- name: BrowserDoNotDownloadContentType
  property_count: 1
  slug: rapid7-browserdonotdownloadcontenttype
- name: BrowserDoNotDownloadExtension
  property_count: 1
  slug: rapid7-browserdonotdownloadextension
- name: BrowserDownloadAllowlist
  property_count: 1
  slug: rapid7-browserdownloadallowlist
- name: BrowserFormLoginConfig
  property_count: 8
  slug: rapid7-browserformloginconfig
- name: BulkCloseInvestigationsRequest
  property_count: 6
  slug: rapid7-bulkcloseinvestigationsrequest
- name: ChatbotConfig
  property_count: 17
  slug: rapid7-chatbotconfig
- name: ChromeHostConfig
  property_count: 1
  slug: rapid7-chromehostconfig
- name: ClosedInvestigations
  property_count: 2
  slug: rapid7-closedinvestigations
- name: Comment
  property_count: 7
  slug: rapid7-comment
- name: CommentCreateRequest
  property_count: 3
  slug: rapid7-commentcreaterequest
- name: CrawlConfig
  property_count: 103
  slug: rapid7-crawlconfig
- name: CrawlerInitializationConfig
  property_count: 12
  slug: rapid7-crawlerinitializationconfig
- name: CrawlerMonitoringConfig
  property_count: 7
  slug: rapid7-crawlermonitoringconfig
- name: Creator
  property_count: 2
  slug: rapid7-creator
- name: CredentialResource
  property_count: 1
  slug: rapid7-credentialresource
- name: CustomHeaders
  property_count: 1
  slug: rapid7-customheaders
- name: CustomParameterFile
  property_count: 2
  slug: rapid7-customparameterfile
- name: DefaultDoNotAttackParam
  property_count: 2
  slug: rapid7-defaultdonotattackparam
- name: DeleteThreatEvent
  property_count: 1
  slug: rapid7-deletethreatevent
- name: DenyListExtension
  property_count: 1
  slug: rapid7-denylistextension
- name: DomElementRestriction
  property_count: 8
  slug: rapid7-domelementrestriction
- name: DomRestrictions
  property_count: 5
  slug: rapid7-domrestrictions
- name: Engine
  property_count: 7
  slug: rapid7-engine-group
- name: Engine
  property_count: 8
  slug: rapid7-engine
- name: EngineAssignment
  property_count: 3
  slug: rapid7-engineassignment
- name: EngineGroup
  property_count: 3
  slug: rapid7-enginegroup
- name: EntityModelApp
  property_count: 4
  slug: rapid7-entitymodelapp
- name: EntityModelAttackTemplate
  property_count: 9
  slug: rapid7-entitymodelattacktemplate
- name: EntityModelBlackout
  property_count: 12
  slug: rapid7-entitymodelblackout
- name: EntityModelEngine
  property_count: 9
  slug: rapid7-entitymodelengine
- name: EntityModelEngineGroup
  property_count: 4
  slug: rapid7-entitymodelenginegroup
- name: EntityModelFile
  property_count: 10
  slug: rapid7-entitymodelfile
- name: EntityModelReport
  property_count: 9
  slug: rapid7-entitymodelreport
- name: EntityModelScan
  property_count: 12
  slug: rapid7-entitymodelscan
- name: EntityModelScanConfig
  property_count: 9
  slug: rapid7-entitymodelscanconfig
- name: EntityModelSchedule
  property_count: 9
  slug: rapid7-entitymodelschedule
- name: EntityModelTag
  property_count: 5
  slug: rapid7-entitymodeltag
- name: EntityModelTarget
  property_count: 5
  slug: rapid7-entitymodeltarget
- name: EntityModelVulnerability
  property_count: 14
  slug: rapid7-entitymodelvulnerability
- name: EntityModelVulnerabilityComment
  property_count: 8
  slug: rapid7-entitymodelvulnerabilitycomment
- name: EntityModelVulnerabilityDiscovery
  property_count: 5
  slug: rapid7-entitymodelvulnerabilitydiscovery
- name: Error
  property_count: 3
  slug: rapid7-error
- name: ErrorResponse
  property_count: 2
  slug: rapid7-errorresponse
- name: ErrorResponse1
  property_count: 2
  slug: rapid7-errorresponse1
- name: ErrorResponse2
  property_count: 2
  slug: rapid7-errorresponse2
- name: ErrorResponse3
  property_count: 2
  slug: rapid7-errorresponse3
- name: Exchange
  property_count: 3
  slug: rapid7-exchange
- name: File
  property_count: 9
  slug: rapid7-file
- name: FrameworkConfig
  property_count: 10
  slug: rapid7-frameworkconfig
- name: FrameworksCrawlConfig
  property_count: 3
  slug: rapid7-frameworkscrawlconfig
- name: Schedule
  property_count: 7
  slug: rapid7-frequency
- name: GlobalTokenReplacement
  property_count: 6
  slug: rapid7-globaltokenreplacement
- name: GraphQlConfigObject
  property_count: 8
  slug: rapid7-graphqlconfigobject
- name: GrayListExtension
  property_count: 1
  slug: rapid7-graylistextension
- name: HmacConfig
  property_count: 4
  slug: rapid7-hmacconfig
- name: HtmlContentType
  property_count: 1
  slug: rapid7-htmlcontenttype
- name: HttpAuthExt
  property_count: 3
  slug: rapid7-httpauthext
- name: HttpHeadersConfig
  property_count: 11
  slug: rapid7-httpheadersconfig
- name: HttpParameter
  property_count: 3
  slug: rapid7-httpparameter
- name: IdResource
  property_count: 1
  slug: rapid7-idresource
- name: Investigation
  property_count: 9
  slug: rapid7-investigation
- name: Link
  property_count: 4
  slug: rapid7-link
- name: LocalAccountV2
  property_count: 4
  slug: rapid7-localaccountv2
- name: LockedCookie
  property_count: 1
  slug: rapid7-lockedcookie
- name: LogEvent
  property_count: 2
  slug: rapid7-logevent
- name: LuxorPageable
  property_count: 7
  slug: rapid7-luxorpageable
- name: MacroConfig
  property_count: 2
  slug: rapid7-macroconfig
- name: MacroFile__1
  property_count: 10
  slug: rapid7-macrofile-1
- name: MacroFile
  property_count: 6
  slug: rapid7-macrofile
- name: ManualCrawlingConfig
  property_count: 1
  slug: rapid7-manualcrawlingconfig
- name: ManualSequenceConfig
  property_count: 1
  slug: rapid7-manualsequenceconfig
- name: ModuleConfig
  property_count: 7
  slug: rapid7-moduleconfig
- name: ModuleMetadata
  property_count: 3
  slug: rapid7-modulemetadata
- name: MsalConfig
  property_count: 9
  slug: rapid7-msalconfig
- name: MultiRegexUrlParserConfig
  property_count: 6
  slug: rapid7-multiregexurlparserconfig
- name: NetworkSettingsConfig
  property_count: 20
  slug: rapid7-networksettingsconfig
- name: OauthConfig
  property_count: 18
  slug: rapid7-oauthconfig
- name: OAuthCustomField
  property_count: 2
  slug: rapid7-oauthcustomfield
- name: OneTimePasswordConfig
  property_count: 5
  slug: rapid7-onetimepasswordconfig
- name: OneTimeTokenConfig
  property_count: 5
  slug: rapid7-onetimetokenconfig
- name: Page
  property_count: 2
  slug: rapid7-page
- name: PageAccountV2
  property_count: 2
  slug: rapid7-pageaccountv2
- name: PageApp
  property_count: 3
  slug: rapid7-pageapp
- name: PageAssetV2
  property_count: 2
  slug: rapid7-pageassetv2
- name: PageAttachment
  property_count: 2
  slug: rapid7-pageattachment
- name: PageAttackTemplate
  property_count: 3
  slug: rapid7-pageattacktemplate
- name: PageBlackout
  property_count: 3
  slug: rapid7-pageblackout
- name: PageComment
  property_count: 2
  slug: rapid7-pagecomment
- name: PageEngine
  property_count: 3
  slug: rapid7-pageengine
- name: PageEngineGroup
  property_count: 3
  slug: rapid7-pageenginegroup
- name: PageFile
  property_count: 3
  slug: rapid7-pagefile
- name: PageInvestigation
  property_count: 2
  slug: rapid7-pageinvestigation
- name: PageLocalAccountV2
  property_count: 2
  slug: rapid7-pagelocalaccountv2
- name: PageMetadata
  property_count: 6
  slug: rapid7-pagemetadata
- name: PageMetadata1
  property_count: 4
  slug: rapid7-pagemetadata1
- name: PageMetadata2
  property_count: 4
  slug: rapid7-pagemetadata2
- name: PageMetadata3
  property_count: 4
  slug: rapid7-pagemetadata3
- name: PageObject
  property_count: 3
  slug: rapid7-pageobject
- name: PageReport
  property_count: 3
  slug: rapid7-pagereport
- name: PageScan
  property_count: 3
  slug: rapid7-pagescan
- name: PageScanConfig
  property_count: 3
  slug: rapid7-pagescanconfig
- name: PageSchedule
  property_count: 3
  slug: rapid7-pageschedule
- name: PageTag
  property_count: 3
  slug: rapid7-pagetag
- name: PageTarget
  property_count: 3
  slug: rapid7-pagetarget
- name: PageUserV2
  property_count: 2
  slug: rapid7-pageuserv2
- name: PageVulnerability
  property_count: 3
  slug: rapid7-pagevulnerability
- name: PageVulnerabilityComment
  property_count: 3
  slug: rapid7-pagevulnerabilitycomment
- name: PageVulnerabilityDiscovery
  property_count: 3
  slug: rapid7-pagevulnerabilitydiscovery
- name: ParameterParserConfig
  property_count: 3
  slug: rapid7-parameterparserconfig
- name: ParameterTrainingConfig
  property_count: 2
  slug: rapid7-parametertrainingconfig
- name: ParameterValue
  property_count: 3
  slug: rapid7-parametervalue
- name: ParameterValueConfig
  property_count: 1
  slug: rapid7-parametervalueconfig
- name: PerformanceConfig
  property_count: 7
  slug: rapid7-performanceconfig
- name: ProxyConfig
  property_count: 9
  slug: rapid7-proxyconfig
- name: ProxyExclusions
  property_count: 1
  slug: rapid7-proxyexclusions
- name: ReadOnlyIdResource
  property_count: 1
  slug: rapid7-readonlyidresource
- name: ReferenceResource
  property_count: 1
  slug: rapid7-referenceresource
- name: Report
  property_count: 8
  slug: rapid7-report
- name: Report Generation
  property_count: 9
  slug: rapid7-reportgeneration
- name: RequiredIdResource
  property_count: 1
  slug: rapid7-requiredidresource
- name: RootCause
  property_count: 3
  slug: rapid7-rootcause
- name: RRN
  property_count: 6
  slug: rapid7-rrn
- name: RRN1
  property_count: 6
  slug: rapid7-rrn1
- name: scan_config
  property_count: 1
  slug: rapid7-scan-config
- name: Scan
  property_count: 11
  slug: rapid7-scan
- name: ScanConfig
  property_count: 8
  slug: rapid7-scanconfig
- name: ScanConfigOptions
  property_count: 24
  slug: rapid7-scanconfigoptions
- name: ScanExecutionDetails
  property_count: 10
  slug: rapid7-scanexecutiondetails
- name: ScanModuleParameterFiles
  property_count: 2
  slug: rapid7-scanmoduleparameterfiles
- name: ScanStateActionResource
  property_count: 1
  slug: rapid7-scanstateactionresource
- name: ScanSubmitter
  property_count: 2
  slug: rapid7-scansubmitter
- name: ScanVerificationResource
  property_count: 1
  slug: rapid7-scanverificationresource
- name: Schedule
  property_count: 8
  slug: rapid7-schedule
- name: ScopeConstraint
  property_count: 5
  slug: rapid7-scopeconstraint
- name: SearchRequest
  property_count: 2
  slug: rapid7-searchrequest
- name: SearchRequestCriteria
  property_count: 3
  slug: rapid7-searchrequestcriteria
- name: SearchRequestSort
  property_count: 2
  slug: rapid7-searchrequestsort
- name: SeedUrl
  property_count: 1
  slug: rapid7-seedurl
- name: SeleniumConfig
  property_count: 6
  slug: rapid7-seleniumconfig
- name: SeleniumFile
  property_count: 1
  slug: rapid7-seleniumfile
- name: SequenceConfig
  property_count: 3
  slug: rapid7-sequenceconfig
- name: SequenceIgnoreContentType
  property_count: 1
  slug: rapid7-sequenceignorecontenttype
- name: SequenceIgnoreExtension
  property_count: 1
  slug: rapid7-sequenceignoreextension
- name: SequenceRequest
  property_count: 2
  slug: rapid7-sequencerequest
- name: Sort
  property_count: 3
  slug: rapid7-sort
- name: SpecializedScanParamsResource
  property_count: 4
  slug: rapid7-specializedscanparamsresource
- name: SslCertConfig
  property_count: 5
  slug: rapid7-sslcertconfig
- name: StandardUrlParserConfig
  property_count: 6
  slug: rapid7-standardurlparserconfig
- name: StringReferenceResource
  property_count: 1
  slug: rapid7-stringreferenceresource
- name: SwaggerFile
  property_count: 4
  slug: rapid7-swaggerfile
- name: Tag
  property_count: 4
  slug: rapid7-tag
- name: Target
  property_count: 4
  slug: rapid7-target
- name: TextContentType
  property_count: 1
  slug: rapid7-textcontenttype
- name: TextExtension
  property_count: 1
  slug: rapid7-textextension
- name: Threat
  property_count: 4
  slug: rapid7-threat
- name: ThreatUpdateResult
  property_count: 2
  slug: rapid7-threatupdateresult
- name: TokenReplacement
  property_count: 4
  slug: rapid7-tokenreplacement
- name: TokenReplacementConfig
  property_count: 1
  slug: rapid7-tokenreplacementconfig
- name: TrafficFile
  property_count: 5
  slug: rapid7-trafficfile
- name: TrafficHeader
  property_count: 1
  slug: rapid7-trafficheader
- name: TrainingParameter
  property_count: 7
  slug: rapid7-trainingparameter
- name: UploadAttachmentRequest
  property_count: 1
  slug: rapid7-uploadattachmentrequest
- name: UserDoNotAttackParam
  property_count: 2
  slug: rapid7-userdonotattackparam
- name: UserSummaryV2
  property_count: 2
  slug: rapid7-usersummaryv2
- name: UserSummaryV21
  property_count: 2
  slug: rapid7-usersummaryv21
- name: UserV2
  property_count: 5
  slug: rapid7-userv2
- name: ValidationError
  property_count: 3
  slug: rapid7-validationerror
- name: ValidationErrors
  property_count: 4
  slug: rapid7-validationerrors
- name: Variance
  property_count: 11
  slug: rapid7-variance
- name: VarianceDocumentation
  property_count: 4
  slug: rapid7-variancedocumentation
- name: VarianceFilterRequest
  property_count: 4
  slug: rapid7-variancefilterrequest
- name: Vulnerability
  property_count: 13
  slug: rapid7-vulnerability
- name: VulnerabilityChange
  property_count: 3
  slug: rapid7-vulnerabilitychange
- name: VulnerabilityComment
  property_count: 7
  slug: rapid7-vulnerabilitycomment
- name: VulnerabilityDiscovery
  property_count: 4
  slug: rapid7-vulnerabilitydiscovery
- name: VulnerabilityHistory
  property_count: 3
  slug: rapid7-vulnerabilityhistory
- name: VulnerabilityHistory
  property_count: 4
  slug: rapid7-vulnerabilityupdate
- name: VulnerabilityUpdateSource
  property_count: 2
  slug: rapid7-vulnerabilityupdatesource
- name: WebDriverConfig
  property_count: 2
  slug: rapid7-webdriverconfig
- name: WebServiceAuthConfig
  property_count: 7
  slug: rapid7-webserviceauthconfig
- name: WebServiceConfig
  property_count: 15
  slug: rapid7-webserviceconfig
- name: WebServiceParameter
  property_count: 2
  slug: rapid7-webserviceparameter
- name: Wsdl
  property_count: 1
  slug: rapid7-wsdl
- name: XmlContentType
  property_count: 1
  slug: rapid7-xmlcontenttype
json_structures:
- name: Rapid7 Structure
  property_count: 0
  slug: rapid7-structure
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Rapid7
nav: Providers
network: true
overview: 'Rapid7 publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Accounts API, Administration API, Apps API, and 47 more. Tagged areas include Security, Vulnerability Management, SIEM, XDR, and Cloud Security.


  The Rapid7 catalog on APIs.io includes 1 Spectral governance ruleset.


  Rapid7''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 14 more developer resources.'
plans:
- name: Rapid7 Plans Pricing
  plan_count: 1
  slug: rapid7-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Rapid7 Rate Limits
  slug: rapid7-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rapid7 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: rapid7-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.94
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 60.4
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 33.3
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 37.0
      derived: 0
      marker_coverage: 0.0
      total: 47
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rapid7/rapid7-2026-06-20T192558.png
security:
- kind: authentication
  name: Rapid7 Authentication
  slug: rapid7-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rapid7 Domain Security
  slug: rapid7-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rapid7 Vulnerability Disclosure
  slug: rapid7-vulnerability-disclosure
  summary_line: no policy recorded
slug: rapid7
tags:
- Security
- Vulnerability Management
- SIEM
- XDR
- Cloud Security
- SOAR
- Application Security
website: https://www.rapid7.com
---
