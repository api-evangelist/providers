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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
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
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 0
  name: Panther Agentic Access
  operation_count: 96
  slug: panther-agentic-access
  summary_line: 96 operations · 61 acting
api_count: 1
apis:
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The alert api handles all operations for alerts
  name: Panther Alert API
  phrasing_intents:
  - id: alert#list
    intent: List security alerts
    question: Which security alerts are open or in progress?
  - id: alert#bulkPatch
    intent: Update many alerts at once
    question: How do I close a batch of alerts in one call?
  - id: alert#get
    intent: Get one alert
    question: What is the status and assignee of a specific alert?
  - id: alert#patch
    intent: Update one alert
    question: How do I close a single alert?
  - id: alert#events
    intent: List events in an alert
    question: What events triggered a particular alert?
  phrasing_ops: 5
  slug: panther-alert-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The api token api handles all operations for api tokens
  name: Panther api token API
  phrasing_intents:
  - id: apiToken#list
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: apiToken#create
    intent: Create an API token
    question: How do I generate a new API key?
  - id: apiToken#delete
    intent: Delete an API token
    question: How do I revoke an API token?
  - id: apiToken#get
    intent: Get an API token
    question: What are the permissions of a specific API token?
  - id: apiToken#update
    intent: Update an API token
    question: Can I change the permissions on an existing API token?
  - id: apiToken#rotate
    intent: Rotate an API token
    question: Can I rotate an API token's secret without deleting it?
  phrasing_ops: 6
  slug: panther-api-token-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The AWS Cloud Account API handles all operations for AWS Cloud Account scanner integrations
  name: Panther aws cloud account API
  phrasing_intents:
  - id: awsCloudAccount#create
    intent: Add an AWS cloud account for scanning
    question: How do I connect an AWS account so Panther scans it?
  - id: awsCloudAccount#delete
    intent: Remove an AWS cloud account
    question: How do I stop scanning an AWS account?
  - id: awsCloudAccount#get
    intent: Get an AWS cloud account
    question: What scan config is set on an AWS cloud account?
  - id: awsCloudAccount#put
    intent: Update an AWS cloud account
    question: How do I change the scan config on an AWS account?
  phrasing_ops: 4
  slug: panther-aws-cloud-account-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The comment api handles all operations for alerts comments
  name: Panther Comment API
  phrasing_intents:
  - id: comment#list
    intent: List comments on an alert
    question: What comments have been left on a particular alert?
  - id: comment#create
    intent: Comment on an alert
    question: How do I leave a comment on an alert?
  - id: comment#get
    intent: Get an alert comment
    question: What does a specific alert comment say?
  - id: comment#update
    intent: Edit an alert comment
    question: How do I edit a comment I already posted on an alert?
  phrasing_ops: 4
  slug: panther-comment-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The context tag API handles all operations for alert context tags
  name: Panther Contexttag API
  phrasing_intents:
  - id: contexttag#list
    intent: List alert context tags
    question: What alert context tags are defined in Panther?
  - id: contexttag#create
    intent: Create a custom context tag
    question: How do I add a custom tag to alert context?
  - id: contexttag#delete
    intent: Delete a custom context tag
    question: Can I delete a custom context tag I no longer use?
  - id: contexttag#update
    intent: Rename a custom context tag
    question: How do I rename a custom context tag?
  phrasing_ops: 4
  slug: panther-contexttag-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The correlation rule api handles all operations for correlation rules
  name: Panther correlation rule API
  phrasing_intents:
  - id: correlationRule#list
    intent: List correlation rules
    question: Which correlation rules are enabled in my Panther environment?
  - id: correlationRule#create
    intent: Create a correlation rule
    question: How do I create a brand new correlation rule that alerts after a set number of matching events?
  - id: correlationRule#delete
    intent: Delete a correlation rule
    question: How do I delete a correlation rule I no longer use?
  - id: correlationRule#get
    intent: Get a correlation rule
    question: What detection and severity does a specific correlation rule have?
  - id: correlationRule#put
    intent: Update a correlation rule
    question: How do I change the detection of an existing correlation rule?
  phrasing_ops: 5
  slug: panther-correlation-rule-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The data model api handles all operations for data models
  name: Panther data model API
  phrasing_intents:
  - id: dataModel#list
    intent: List data models
    question: Which data models are defined in Panther?
  - id: dataModel#create
    intent: Create a data model
    question: How do I define a new data model for a log type?
  - id: dataModel#delete
    intent: Delete a data model
    question: How do I remove a data model?
  - id: dataModel#get
    intent: Get a data model
    question: What mappings and body does a data model have?
  - id: dataModel#put
    intent: Create or update a data model
    question: Can I update an existing data model's mappings?
  phrasing_ops: 5
  slug: panther-data-model-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The GCS source API handles all operations for Google Cloud Storage log sources
  name: Panther gcs source API
  phrasing_intents:
  - id: gcsSource#create
    intent: Create a Google Cloud Storage log source
    question: How do I ingest logs from a Google Cloud Storage bucket into Panther?
  - id: gcsSource#delete
    intent: Delete a Google Cloud Storage log source
    question: How do I stop log ingestion from a Google Cloud Storage bucket?
  - id: gcsSource#get
    intent: Get a Google Cloud Storage log source
    question: What bucket and subscription does a given GCS log source use?
  - id: gcsSource#put
    intent: Update a Google Cloud Storage log source
    question: How do I change the bucket or subscription of an existing GCS log source?
  phrasing_ops: 4
  slug: panther-gcs-source-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The global api handles all operations for globals
  name: Panther Global API
  phrasing_intents:
  - id: global#list
    intent: List global variables
    question: Which global variables are defined in Panther?
  - id: global#create
    intent: Create a global variable
    question: How do I define a new global variable?
  - id: global#delete
    intent: Delete a global variable
    question: How do I delete a global variable?
  - id: global#get
    intent: Get a global variable
    question: What body and tags does a global variable have?
  - id: global#put
    intent: Create or update a global variable
    question: Can I create a global variable that already exists?
  phrasing_ops: 5
  slug: panther-global-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The http source api handles all operations for http sources
  name: Panther http source API
  phrasing_intents:
  - id: httpSource#create
    intent: Create an HTTP log source
    question: How do I send logs to Panther from a web server over HTTP?
  - id: httpSource#delete
    intent: Delete an HTTP log source
    question: How do I stop sending logs from a web server by removing its HTTP source?
  - id: httpSource#get
    intent: Get an HTTP log source
    question: What authentication method and log types does an HTTP source use?
  - id: httpSource#put
    intent: Update an HTTP log source
    question: Can I change the log types on an existing HTTP source?
  phrasing_ops: 4
  slug: panther-http-source-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The log forwarder source api handles all operations for log forwarder sources
  name: Panther log forwarder source API
  phrasing_intents:
  - id: logForwarderSource#create
    intent: Create a log forwarder source
    question: How do I forward logs from a new integration into Panther?
  - id: logForwarderSource#delete
    intent: Delete a log forwarder source
    question: How do I stop forwarding logs by removing a log forwarder source?
  - id: logForwarderSource#get
    intent: Get a log forwarder source
    question: What log types and stream type does a log forwarder source use?
  - id: logForwarderSource#put
    intent: Update a log forwarder source
    question: Can I change the log types on an existing log forwarder source?
  phrasing_ops: 4
  slug: panther-log-forwarder-source-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: 'Manage the drop-off alarm (SOURCE_NO_DATA) for log source integrations. Other alarm types shown in the Panther UI (permissions checks, classification failures, log-processing errors, scanning errors) '
  name: Panther log source alarm API
  phrasing_intents:
  - id: logSourceAlarm#delete
    intent: Remove a log source's drop-off alarm
    question: Can I turn off the drop-off alarm for a log source?
  - id: logSourceAlarm#get
    intent: Get a log source's drop-off alarm
    question: Has my log source started dropping data, and what is its no-data threshold?
  - id: logSourceAlarm#put
    intent: Set a log source's drop-off alarm
    question: How do I get an alert when a log source stops sending data?
  phrasing_ops: 3
  slug: panther-log-source-alarm-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The policy api handles all operations for policies
  name: Panther Policy API
  phrasing_intents:
  - id: policy#list
    intent: List detection policies
    question: Which detection policies are enabled and what are their severities?
  - id: policy#create
    intent: Create a detection policy
    question: How do I write a new detection policy that runs on every resource type?
  - id: policy#delete
    intent: Delete a detection policy
    question: How do I delete a detection policy?
  - id: policy#get
    intent: Get a detection policy
    question: What body and severity does a specific policy have?
  - id: policy#put
    intent: Create or update a detection policy
    question: How do I update an existing policy's body?
  phrasing_ops: 5
  slug: panther-policy-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The Pub/Sub source API handles all operations for GCP Pub/Sub log sources
  name: Panther pub/sub source API
  phrasing_intents:
  - id: pub/subSource#create
    intent: Create a Pub/Sub log source
    question: How do I stream Google Cloud Pub/Sub logs into Panther?
  - id: pub/subSource#delete
    intent: Delete a Pub/Sub log source
    question: How do I stop streaming logs from a Pub/Sub subscription?
  - id: pub/subSource#get
    intent: Get a Pub/Sub log source
    question: What subscription and log types does a Pub/Sub source use?
  - id: pub/subSource#put
    intent: Update a Pub/Sub log source
    question: Can I change the subscription a Pub/Sub log source reads from?
  phrasing_ops: 4
  slug: panther-pub-sub-source-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The query api handles operations for queries
  name: Panther Query API
  phrasing_intents:
  - id: query#list
    intent: List saved queries
    question: What saved queries do I have?
  - id: query#create
    intent: Save a new query
    question: How do I save a SQL query to run later?
  - id: query#delete
    intent: Delete a saved query
    question: How do I delete a saved query?
  - id: query#get
    intent: Get a saved query
    question: What SQL does a particular saved query contain?
  - id: query#update
    intent: Update a saved query
    question: Can I change the SQL of an existing query?
  phrasing_ops: 5
  slug: panther-query-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The role api handles all operations for roles
  name: Panther Role API
  phrasing_intents:
  - id: role#list
    intent: List roles
    question: Which roles are defined in Panther?
  - id: role#create
    intent: Create a role
    question: How do I create a role with certain permissions?
  - id: role#delete
    intent: Delete a role
    question: How do I delete a role?
  - id: role#get
    intent: Get a role
    question: What permissions does a given role have?
  - id: role#update
    intent: Update a role
    question: Can I change the permissions of an existing role?
  phrasing_ops: 5
  slug: panther-role-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The rule api handles all operations for rules
  name: Panther Rule API
  phrasing_intents:
  - id: rule#list
    intent: List detection rules
    question: Which detection rules are configured in Panther?
  - id: rule#create
    intent: Create a detection rule
    question: How do I write a new detection rule for logs?
  - id: rule#delete
    intent: Delete a detection rule
    question: How do I remove a detection rule?
  - id: rule#get
    intent: Get a detection rule
    question: What does a specific detection rule look like?
  - id: rule#put
    intent: Update a detection rule
    question: How do I change the body of an existing detection rule?
  phrasing_ops: 5
  slug: panther-rule-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The S3 source API handles all operations for AWS S3 log sources
  name: Panther s3 source API
  phrasing_intents:
  - id: s3Source#create
    intent: Create an S3 log source
    question: How do I ingest logs from an S3 bucket into Panther?
  - id: s3Source#delete
    intent: Delete an S3 log source
    question: How do I stop ingesting logs from an S3 bucket?
  - id: s3Source#get
    intent: Get an S3 log source
    question: Which log type and prefix mappings does a given S3 source use?
  - id: s3Source#put
    intent: Update an S3 log source
    question: How do I change the log type of an existing S3 source?
  phrasing_ops: 4
  slug: panther-s3-source-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The scheduled rule api handles all operations for scheduled rules
  name: Panther scheduled rule API
  phrasing_intents:
  - id: scheduledRule#list
    intent: List scheduled detection rules
    question: Which scheduled rules are enabled and alerting?
  - id: scheduledRule#create
    intent: Create a scheduled rule
    question: How do I write a scheduled rule that runs a set of queries on a schedule?
  - id: scheduledRule#delete
    intent: Delete a scheduled rule
    question: How do I delete a scheduled rule?
  - id: scheduledRule#get
    intent: Get a scheduled rule
    question: What queries and severity does a scheduled rule use?
  - id: scheduledRule#put
    intent: Update a scheduled detection rule
    question: How do I change the body of an existing scheduled rule?
  phrasing_ops: 5
  slug: panther-scheduled-rule-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The simple rule api handles all operations for simple rules
  name: Panther simple rule API
  phrasing_intents:
  - id: simpleRule#list
    intent: List simple detection rules
    question: Which simple rules are enabled in my Panther environment?
  - id: simpleRule#create
    intent: Create a simple detection rule
    question: How do I create a simple rule that alerts when a threshold is hit?
  - id: simpleRule#delete
    intent: Delete a simple rule
    question: How do I delete a simple rule I no longer need?
  - id: simpleRule#get
    intent: Get a simple rule
    question: What detection and severity does a specific simple rule have?
  - id: simpleRule#put
    intent: Create or update a simple rule
    question: How do I update an existing simple rule?
  phrasing_ops: 5
  slug: panther-simple-rule-api
- baseURL: https://api.your-panther-host
  baseurl_source: declared
  description: The user api handles all operations for users
  name: Panther User API
  phrasing_intents:
  - id: user#list
    intent: List users
    question: How do I find a user by email?
  - id: user#create
    intent: Create a user
    question: How do I add a new user to the system?
  - id: user#delete
    intent: Delete a user
    question: How do I remove a user from the system?
  - id: user#get
    intent: Get a user
    question: How do I look up one user by ID?
  - id: user#update
    intent: Update a user
    question: How do I change a user's email or role?
  phrasing_ops: 5
  slug: panther-user-api
artifact_total: 51
asyncapis:
- description: ''
  name: Panther Webhooks
  slug: panther-webhooks
collections:
- collection_type: open
  name: Panther REST alert API
  slug: open-panther-alert-api
- collection_type: open
  name: Panther REST alert api token API
  slug: open-panther-api-token-api
- collection_type: open
  name: Panther REST alert aws cloud account API
  slug: open-panther-aws-cloud-account-api
- collection_type: open
  name: Panther REST alert comment API
  slug: open-panther-comment-api
- collection_type: open
  name: Panther REST alert contexttag API
  slug: open-panther-contexttag-api
- collection_type: open
  name: Panther REST alert correlation rule API
  slug: open-panther-correlation-rule-api
- collection_type: open
  name: Panther REST alert data model API
  slug: open-panther-data-model-api
- collection_type: open
  name: Panther REST alert gcs source API
  slug: open-panther-gcs-source-api
- collection_type: open
  name: Panther REST alert global API
  slug: open-panther-global-api
- collection_type: open
  name: Panther REST alert http source API
  slug: open-panther-http-source-api
- collection_type: open
  name: Panther REST alert log forwarder source API
  slug: open-panther-log-forwarder-source-api
- collection_type: open
  name: Panther REST alert log source alarm API
  slug: open-panther-log-source-alarm-api
- collection_type: open
  name: Panther REST alert policy API
  slug: open-panther-policy-api
- collection_type: open
  name: Panther REST alert pub/sub source API
  slug: open-panther-pub-sub-source-api
- collection_type: open
  name: Panther REST alert query API
  slug: open-panther-query-api
- collection_type: open
  name: Panther REST alert role API
  slug: open-panther-role-api
- collection_type: open
  name: Panther REST alert rule API
  slug: open-panther-rule-api
- collection_type: open
  name: Panther REST alert s3 source API
  slug: open-panther-s3-source-api
- collection_type: open
  name: Panther REST alert scheduled rule API
  slug: open-panther-scheduled-rule-api
- collection_type: open
  name: Panther REST alert simple rule API
  slug: open-panther-simple-rule-api
- collection_type: open
  name: Panther REST alert user API
  slug: open-panther-user-api
common:
- group: other
  href: https://artifacts.apis.io/panther/capabilities/panther-capability-edges.yml
  title: Panther Business Capability Map
  type: CapabilityMap
  url: capabilities/panther-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/panther/overlays/panther-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/panther-rest-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/panther/agentic-access/panther-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/panther-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/panther/security/panther-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panther-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/panther/authentication/panther-authentication.yml
  title: ''
  type: Authentication
  url: authentication/panther-authentication.yml
- group: agent
  href: https://artifacts.apis.io/panther/mcp/panther-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/panther-mcp.yml
- group: agent
  href: https://artifacts.apis.io/panther/llms/panther-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/panther-llms.txt
- group: build
  href: https://artifacts.apis.io/panther/packages/panther-packages.yml
  title: ''
  type: Packages
  url: packages/panther-packages.yml
- group: build
  href: https://artifacts.apis.io/panther/cli/panther-cli.yml
  title: ''
  type: CLI
  url: cli/panther-cli.yml
- group: design
  href: https://artifacts.apis.io/panther/conventions/panther-conventions.yml
  title: ''
  type: Conventions
  url: conventions/panther-conventions.yml
- group: design
  href: https://artifacts.apis.io/panther/lifecycle/panther-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/panther-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.panther.com/
- group: design
  href: https://artifacts.apis.io/panther/conformance/panther-conformance.yml
  title: ''
  type: Conformance
  url: conformance/panther-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.panther.com/security
- group: auth
  href: https://artifacts.apis.io/panther/security/panther-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/panther-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/panther/well-known/panther-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/panther-well-known.yml
- group: design
  href: https://artifacts.apis.io/panther/asyncapi/panther-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/panther-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/panther/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.panther.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.panther.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.panther.com/quick-start
- group: operate
  title: ''
  type: Support
  url: https://help.panther.com/
- group: company
  title: ''
  type: Blog
  url: https://www.panther.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/panther-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.panther.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.panther.com/request-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.panther.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.panther.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.panther.com/
- group: company
  title: ''
  type: Website
  url: https://panther.com/
- group: company
  title: ''
  type: Blog
  url: https://panther.com/blog
- group: commercial
  href: https://artifacts.apis.io/panther/terms/panther-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/panther-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/panther/privacy/panther-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/panther-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/panther/compliance/panther-compliance.yml
  title: ''
  type: Attestations
  url: compliance/panther-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/panther/data-license/panther-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/panther-data-license.yml
created: '2026-07-17'
description: Panther is a cloud-native, code-driven detection and response platform and AI-powered SOC that ingests and normalizes security logs at petabyte scale into a security data lake (customer-connected AWS/Snowflake/Databricks or Panther-hosted). It offers Python detection-as-code, AI-generated detections, correlation and scheduled rules, cloud-security policies, and an AI SOC agent that auto-triages and investigates alerts. Developers automate it through a REST API (X-API-Key), a GraphQL API, Terraform, the panther_analysis_tool CLI, and official local and remote MCP servers. Backed by ICONIQ Capital and Lightspeed Venture Partners.
image: https://framerusercontent.com/images/bECYyaf1j2jroija0ScFzkorrSo.jpg
layout: provider
mcp_servers:
- description: Panther publishes official MCP servers. A hosted Remote MCP server exposes a customer's Panther instance to any MCP-compatible AI client over OAuth 2.1 + PKCE, and a local open-source server (mcp-pant
  name: Panther MCP Server
  slug: panther-mcp-yml
modified: '2026-07-20'
name: Panther
nav: Providers
network: true
overview: 'Panther publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Alert API, api token API, aws cloud account API, and 18 more. Tagged areas include Company, Security, SIEM, Detection and Response, and Security Operations.


  The Panther catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Panther''s developer surface includes authentication, CLI, documentation, getting-started guide, support, engineering blog, pricing, and 28 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Panther API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 9
  slug: panther-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.41
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 59.0
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/panther/panther-2026-08-07T191340.png
security:
- kind: authentication
  name: Panther Authentication
  slug: panther-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Panther Domain Security
  slug: panther-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Panther Trust Center
  slug: panther-trust-center
  summary_line: SOC 2 Type II, ISO 27001, PCI DSS
skill_count: 2
skills:
- name: Manage Panther detection rules
  slug: panther-manage-detections
  url: https://artifacts.apis.io/panther/skills/panther-manage-detections.md
- name: Triage a Panther alert
  slug: panther-triage-alert
  url: https://artifacts.apis.io/panther/skills/panther-triage-alert.md
slug: panther
tags:
- Company
- Security
- SIEM
- Detection and Response
- Security Operations
- Threat Detection
- Log Management
- Data Lake
- Cloud Security
- Developer Tools
- Artificial Intelligence
- SOC
- Cloud
- Automation
website: https://www.panther.com/
---
