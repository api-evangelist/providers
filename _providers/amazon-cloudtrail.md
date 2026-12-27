---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 4
  name: Amazon CloudTrail Agentic Access
  operation_count: 61
  slug: amazon-cloudtrail-agentic-access
  summary_line: 61 operations · 38 acting · 4 human-in-the-loop
api_count: 10
apis:
- baseURL: https://cloudtrail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing CloudTrail Lake event data stores
  name: Amazon CloudTrail Event Data Stores API
  phrasing_intents:
  - id: CreateEventDataStore
    intent: Create an event data store
    question: How do I create a CloudTrail Lake event data store to keep events for querying?
  - id: DeleteEventDataStore
    intent: Delete an event data store
    question: What happens to my data when I delete a CloudTrail Lake event data store?
  - id: GetEventDataStore
    intent: Get an event data store's settings
    question: What retention period and selectors does one specific event data store use?
  - id: ListEventDataStores
    intent: List event data stores
    question: Which CloudTrail Lake event data stores do I have in this account?
  - id: RestoreEventDataStore
    intent: Restore an event data store pending deletion
    question: Can I undo the deletion of an event data store during its waiting period?
  - id: UpdateEventDataStore
    intent: Update an event data store's settings
    question: How do I change the retention period of an existing event data store?
  phrasing_ops: 6
  slug: amazon-cloudtrail-event-data-stores-api
- baseURL: https://cloudtrail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for looking up and querying events
  name: Amazon CloudTrail Events API
  phrasing_intents:
  - id: LookupEvents
    intent: Look up recent account activity events
    question: Who deleted that EC2 instance in my account last week?
  phrasing_ops: 1
  slug: amazon-cloudtrail-events-api
- baseURL: https://cloudtrail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing CloudTrail trails
  name: Amazon CloudTrail Trails API
  phrasing_intents:
  - id: CreateTrail
    intent: Create a trail that logs to S3
    question: How do I start recording AWS API activity to an S3 bucket?
  - id: DeleteTrail
    intent: Delete a trail
    question: Can I delete a trail from a different Region than where it was created?
  - id: DescribeTrails
    intent: Describe trails in the current Region
    question: What settings do all the trails in this Region have?
  - id: GetTrail
    intent: Get settings for one trail
    question: Which S3 bucket and KMS key does a specific trail use?
  - id: ListTrails
    intent: List trails in my account
    question: What trails exist in my AWS account?
  - id: UpdateTrail
    intent: Update a trail's settings
    question: How do I change the S3 bucket an existing trail delivers to?
  phrasing_ops: 6
  slug: amazon-cloudtrail-trails-api
- baseURL: https://cloudtrail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudtrail Channel API from Amazon CloudTrail — 5 operation(s) for cloudtrail channel.
  name: Amazon CloudTrail Cloudtrail Channel API
  phrasing_intents:
  - id: CreateChannel
    intent: Create a channel for external event ingestion
    question: How do I bring events from a partner or my own app into CloudTrail Lake?
  - id: DeleteChannel
    intent: Delete an ingestion channel
    question: Can I remove a CloudTrail Lake channel I no longer ingest from?
  - id: GetChannel
    intent: Get details of an ingestion channel
    question: Which source and destinations is a given CloudTrail Lake channel configured with?
  - id: ListChannels
    intent: List ingestion channels
    question: What channels are set up in my account for CloudTrail Lake?
  - id: UpdateChannel
    intent: Update an ingestion channel
    question: Can I rename an existing channel or change where it delivers events?
  phrasing_ops: 5
  slug: amazon-cloudtrail-channel-api
- baseURL: https://cloudtrail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudtrail Dashboard API from Amazon CloudTrail — 5 operation(s) for cloudtrail dashboard.
  name: Amazon CloudTrail Cloudtrail Dashboard API
  phrasing_intents:
  - id: CreateDashboard
    intent: Create a CloudTrail Lake dashboard
    question: How do I build a custom dashboard of CloudTrail Lake query widgets?
  - id: DeleteDashboard
    intent: Delete a dashboard
    question: Can I delete a custom CloudTrail Lake dashboard I no longer use?
  - id: GetDashboard
    intent: Get a dashboard's details
    question: What widgets and refresh schedule does one specific dashboard have?
  - id: ListDashboards
    intent: List dashboards
    question: Which CloudTrail Lake dashboards exist in my account?
  - id: UpdateDashboard
    intent: Update a dashboard's widgets or schedule
    question: How do I change the widgets on a dashboard I already created?
  phrasing_ops: 5
  slug: amazon-cloudtrail-dashboard-api
- baseURL: https://cloudtrail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudtrail Import API from Amazon CloudTrail — 4 operation(s) for cloudtrail import.
  name: Amazon CloudTrail Cloudtrail Import API
  phrasing_intents:
  - id: GetImport
    intent: Get the status of a trail-event import
    question: What is the progress of my CloudTrail Lake import job?
  - id: ListImports
    intent: List trail-event imports
    question: Which imports have I run into CloudTrail Lake?
  - id: StartImport
    intent: Import trail events from S3 into CloudTrail Lake
    question: How do I copy existing trail logs from an S3 bucket into an event data store?
  - id: StopImport
    intent: Stop a running import
    question: Can I halt a CloudTrail Lake import that is in progress?
  phrasing_ops: 4
  slug: amazon-cloudtrail-import-api
- baseURL: https://cloudtrail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudtrail Operations API from Amazon CloudTrail — 22 operation(s) for cloudtrail operations.
  name: Amazon CloudTrail Cloudtrail Operations API
  phrasing_intents:
  - id: LookupEvents
    intent: Look up recent account activity events
    question: Who deleted that EC2 instance in my account last week?
  - id: DeregisterOrganizationDelegatedAdmin
    intent: Remove a CloudTrail delegated administrator
    question: Can I revoke CloudTrail delegated admin rights from a member account?
  - id: RegisterOrganizationDelegatedAdmin
    intent: Make a member account the CloudTrail delegated admin
    question: How do I let a member account manage CloudTrail for my organization?
  - id: DisableFederation
    intent: Disable Lake query federation for a store
    question: Can I stop querying an event data store through Athena federation?
  - id: EnableFederation
    intent: Enable Lake query federation for a store
    question: How do I query my CloudTrail Lake events from Athena?
  - id: GetEventConfiguration
    intent: Get the event size and context configuration
    question: What maximum event size is configured for my trail?
  - id: PutEventConfiguration
    intent: Set event size and context key configuration
    question: Can I raise the maximum event size my trail records?
  - id: GetEventSelectors
    intent: Get a trail's event selectors
    question: Which management and data events is my trail set to log?
  phrasing_ops: 24
  slug: amazon-cloudtrail-operations-api
- baseURL: https://cloudtrail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudtrail Query API from Amazon CloudTrail — 5 operation(s) for cloudtrail query.
  name: Amazon CloudTrail Cloudtrail Query API
  phrasing_intents:
  - id: CancelQuery
    intent: Cancel a running Lake query
    question: Can I stop a CloudTrail Lake query that is taking too long?
  - id: DescribeQuery
    intent: Get a query's status and statistics
    question: How long did my CloudTrail Lake query run and how many bytes did it scan?
  - id: GenerateQuery
    intent: Generate a SQL query from a natural-language prompt
    question: Can CloudTrail Lake write the SQL for me from a plain-English question?
  - id: ListQueries
    intent: List queries run on an event data store
    question: What queries were run against an event data store in the last week?
  - id: StartQuery
    intent: Run a SQL query on CloudTrail Lake
    question: How do I run a SQL query against my CloudTrail Lake events?
  phrasing_ops: 5
  slug: amazon-cloudtrail-query-api
- baseURL: https://cloudtrail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudtrail Resource Policy API from Amazon CloudTrail — 3 operation(s) for cloudtrail resource policy.
  name: Amazon CloudTrail Cloudtrail Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a resource-based policy
    question: Can I remove the resource-based policy from an event data store or channel?
  - id: GetResourcePolicy
    intent: Get a resource-based policy
    question: Which accounts are allowed to access my CloudTrail Lake dashboard or channel?
  - id: PutResourcePolicy
    intent: Attach a resource-based policy
    question: How do I let another account ingest into my CloudTrail Lake channel?
  phrasing_ops: 3
  slug: amazon-cloudtrail-resource-policy-api
- baseURL: https://cloudtrail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudtrail Tag API from Amazon CloudTrail — 3 operation(s) for cloudtrail tag.
  name: Amazon CloudTrail Cloudtrail Tag API
  phrasing_intents:
  - id: AddTags
    intent: Add tags to a trail or Lake resource
    question: How do I tag a trail or event data store for cost tracking?
  - id: ListTags
    intent: List tags on trails or Lake resources
    question: What tags are on my trails and event data stores?
  - id: RemoveTags
    intent: Remove tags from a trail or Lake resource
    question: Can I strip specific tags off a trail or channel?
  phrasing_ops: 3
  slug: amazon-cloudtrail-tag-api
artifact_total: 117
collections:
- collection_type: open
  name: Amazon CloudTrail Event Data Stores API
  slug: open-amazon-cloudtrail-event-data-stores-api
- collection_type: open
  name: Amazon CloudTrail Event Data Stores Events API
  slug: open-amazon-cloudtrail-events-api
- collection_type: open
  name: Amazon CloudTrail Event Data Stores Trails API
  slug: open-amazon-cloudtrail-trails-api
common:
- group: other
  href: https://artifacts.apis.io/amazon-cloudtrail/capabilities/amazon-cloudtrail-capability-edges.yml
  title: Amazon CloudTrail Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-cloudtrail-capability-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: other
  title: ''
  type: Leadership
  url: https://aws.amazon.com/products/management/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: operate
  href: https://artifacts.apis.io/amazon-cloudtrail/lifecycle/amazon-cloudtrail-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-cloudtrail-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudtrail/finops/amazon-cloudtrail-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-cloudtrail-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-cloudtrail/rate-limits/amazon-cloudtrail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-cloudtrail-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/rules/amazon-cloudtrail-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudtrail-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/rules/amazon-cloudtrail-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudtrail-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/rules/amazon-cloudtrail-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudtrail-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/vocabulary/amazon-cloudtrail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudtrail-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudtrail/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/data-model/amazon-cloudtrail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-cloudtrail-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloudtrail/cli/amazon-cloudtrail-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-cloudtrail-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-cloudtrail/changelog/amazon-cloudtrail-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-cloudtrail-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/conventions/amazon-cloudtrail-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-cloudtrail-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/conventions/amazon-cloudtrail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-cloudtrail-conventions.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudtrail/hosts/amazon-cloudtrail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-cloudtrail-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudtrail/vendors/amazon-cloudtrail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-cloudtrail-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloudtrail/packages/amazon-cloudtrail-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-cloudtrail-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: auth
  href: https://artifacts.apis.io/amazon-cloudtrail/authentication/amazon-cloudtrail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-cloudtrail-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudtrail/plans/amazon-cloudtrail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-cloudtrail-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-cloudtrail/overview
- group: other
  href: https://artifacts.apis.io/amazon-cloudtrail/overlays/amazon-cloudtrail-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-cloudtrail-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudtrail/agentic-access/amazon-cloudtrail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-cloudtrail-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudtrail/security/amazon-cloudtrail-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-cloudtrail-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudtrail/security/amazon-cloudtrail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-cloudtrail-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudtrail/security/amazon-cloudtrail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-cloudtrail-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/cloudtrail/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/cloudtrail/
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-cloudtrail
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/rules/amazon-cloudtrail-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-cloudtrail-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/vocabulary/amazon-cloudtrail-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudtrail-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/amazon-cloudtrail/packages/amazon-cloudtrail-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-cloudtrail-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudtrail/well-known/amazon-cloudtrail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-cloudtrail-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudtrail/well-known/amazon-cloudtrail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-cloudtrail-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-cloudtrail/mcp/amazon-cloudtrail-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-cloudtrail-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudtrail/llms/amazon-cloudtrail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-cloudtrail-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/conformance/amazon-cloudtrail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-cloudtrail-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/errors/amazon-cloudtrail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-cloudtrail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudtrail/lifecycle/amazon-cloudtrail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-cloudtrail-lifecycle.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/mt/tag/aws-cloudtrail/feed/
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudtrail/terms/amazon-cloudtrail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-cloudtrail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudtrail/privacy/amazon-cloudtrail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-cloudtrail-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudtrail/compliance/amazon-cloudtrail-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-cloudtrail-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudtrail/eligibility/amazon-cloudtrail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-cloudtrail-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-cloudtrail/ai-preferences/amazon-cloudtrail-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-cloudtrail-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudtrail/data-license/amazon-cloudtrail-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-cloudtrail-data-license.yml
created: '2024-01-15'
description: AWS CloudTrail enables governance, compliance, operational auditing, and risk auditing of your AWS account by tracking user activity and API usage across AWS environments, hybrid setups, and multicloud deployments with immutable audit trails.
examples:
- key_count: 3
  name: Cloudtrail Create Event Data Store Request Example
  slug: cloudtrail-create-event-data-store-request-example
- key_count: 5
  name: Cloudtrail Create Event Data Store Response Example
  slug: cloudtrail-create-event-data-store-response-example
- key_count: 7
  name: Cloudtrail Create Trail Request Example
  slug: cloudtrail-create-trail-request-example
- key_count: 5
  name: Cloudtrail Create Trail Response Example
  slug: cloudtrail-create-trail-response-example
- key_count: 1
  name: Cloudtrail Describe Trails Response Example
  slug: cloudtrail-describe-trails-response-example
- key_count: 2
  name: Cloudtrail List Event Data Stores Response Example
  slug: cloudtrail-list-event-data-stores-response-example
- key_count: 5
  name: Cloudtrail Lookup Events Request Example
  slug: cloudtrail-lookup-events-request-example
- key_count: 2
  name: Cloudtrail Lookup Events Response Example
  slug: cloudtrail-lookup-events-response-example
features:
- description: Consolidate activity events from AWS, external providers, on-premises, and SaaS into a unified audit trail.
  name: Event Aggregation
- description: Store audit-worthy events immutably to ensure tamper-proof compliance records.
  name: Immutable Audit Logs
- description: Detect unusual API activity patterns with anomaly detection on management and data events.
  name: CloudTrail Insights
- description: Investigate issues using SQL queries or natural language with Amazon Athena integration.
  name: SQL Query Support
- description: Create trails that capture events from all AWS regions in a single S3 bucket.
  name: Multi-Region Trails
finops:
- has_sources: true
  method: derived
  name: Amazon CloudTrail Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-cloudtrail-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-cloudtrail.png
integrations:
- description: Store CloudTrail logs in S3 buckets with lifecycle management.
  name: Amazon S3
- description: Query CloudTrail logs using SQL via Athena integration.
  name: Amazon Athena
- description: Stream CloudTrail events to CloudWatch Logs for real-time monitoring.
  name: Amazon CloudWatch
- description: Trigger Lambda functions based on CloudTrail events for automated response.
  name: AWS Lambda
- description: Send CloudTrail findings to Security Hub for centralized security management.
  name: AWS Security Hub
json_schemas:
- name: AddTagsRequest
  property_count: 2
  slug: amazon-cloudtrail-add-tags-request
- name: AddTagsResponse
  property_count: 0
  slug: amazon-cloudtrail-add-tags-response
- name: CancelQueryResponse
  property_count: 3
  slug: amazon-cloudtrail-cancel-query-response
- name: CreateChannelRequest
  property_count: 4
  slug: amazon-cloudtrail-create-channel-request
- name: CreateChannelResponse
  property_count: 5
  slug: amazon-cloudtrail-create-channel-response
- name: CreateDashboardRequest
  property_count: 5
  slug: amazon-cloudtrail-create-dashboard-request
- name: CreateDashboardResponse
  property_count: 7
  slug: amazon-cloudtrail-create-dashboard-response
- name: CreateEventDataStoreRequest
  property_count: 10
  slug: amazon-cloudtrail-create-event-data-store-request
- name: CreateEventDataStoreResponse
  property_count: 13
  slug: amazon-cloudtrail-create-event-data-store-response
- name: DeleteResourcePolicyRequest
  property_count: 1
  slug: amazon-cloudtrail-delete-resource-policy-request
- name: DeleteResourcePolicyResponse
  property_count: 0
  slug: amazon-cloudtrail-delete-resource-policy-response
- name: DescribeQueryRequest
  property_count: 5
  slug: amazon-cloudtrail-describe-query-request
- name: DescribeQueryResponse
  property_count: 9
  slug: amazon-cloudtrail-describe-query-response
- name: Amazon CloudTrail Event
  property_count: 16
  slug: amazon-cloudtrail-event
- name: GenerateQueryRequest
  property_count: 2
  slug: amazon-cloudtrail-generate-query-request
- name: GetChannelResponse
  property_count: 6
  slug: amazon-cloudtrail-get-channel-response
- name: GetDashboardResponse
  property_count: 10
  slug: amazon-cloudtrail-get-dashboard-response
- name: GetEventDataStoreResponse
  property_count: 15
  slug: amazon-cloudtrail-get-event-data-store-response
- name: GetImportResponse
  property_count: 9
  slug: amazon-cloudtrail-get-import-response
- name: GetResourcePolicyRequest
  property_count: 1
  slug: amazon-cloudtrail-get-resource-policy-request
- name: GetResourcePolicyResponse
  property_count: 3
  slug: amazon-cloudtrail-get-resource-policy-response
- name: GetTrailStatusResponse
  property_count: 17
  slug: amazon-cloudtrail-get-trail-status-response
- name: ListChannelsRequest
  property_count: 2
  slug: amazon-cloudtrail-list-channels-request
- name: ListDashboardsRequest
  property_count: 4
  slug: amazon-cloudtrail-list-dashboards-request
- name: ListImportsRequest
  property_count: 4
  slug: amazon-cloudtrail-list-imports-request
- name: ListImportsResponse
  property_count: 2
  slug: amazon-cloudtrail-list-imports-response
- name: ListInsightsDataRequest
  property_count: 7
  slug: amazon-cloudtrail-list-insights-data-request
- name: ListInsightsMetricDataRequest
  property_count: 11
  slug: amazon-cloudtrail-list-insights-metric-data-request
- name: ListInsightsMetricDataResponse
  property_count: 8
  slug: amazon-cloudtrail-list-insights-metric-data-response
- name: ListQueriesRequest
  property_count: 6
  slug: amazon-cloudtrail-list-queries-request
- name: ListTagsRequest
  property_count: 2
  slug: amazon-cloudtrail-list-tags-request
- name: ListTagsResponse
  property_count: 2
  slug: amazon-cloudtrail-list-tags-response
- name: PutEventSelectorsRequest
  property_count: 3
  slug: amazon-cloudtrail-put-event-selectors-request
- name: PutInsightSelectorsRequest
  property_count: 4
  slug: amazon-cloudtrail-put-insight-selectors-request
- name: PutResourcePolicyRequest
  property_count: 2
  slug: amazon-cloudtrail-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 3
  slug: amazon-cloudtrail-put-resource-policy-response
- name: RemoveTagsRequest
  property_count: 2
  slug: amazon-cloudtrail-remove-tags-request
- name: RemoveTagsResponse
  property_count: 0
  slug: amazon-cloudtrail-remove-tags-response
- name: RestoreEventDataStoreResponse
  property_count: 12
  slug: amazon-cloudtrail-restore-event-data-store-response
- name: StartImportRequest
  property_count: 5
  slug: amazon-cloudtrail-start-import-request
- name: StartImportResponse
  property_count: 8
  slug: amazon-cloudtrail-start-import-response
- name: StartQueryRequest
  property_count: 5
  slug: amazon-cloudtrail-start-query-request
- name: StopImportResponse
  property_count: 9
  slug: amazon-cloudtrail-stop-import-response
- name: UpdateChannelRequest
  property_count: 3
  slug: amazon-cloudtrail-update-channel-request
- name: UpdateChannelResponse
  property_count: 4
  slug: amazon-cloudtrail-update-channel-response
- name: UpdateDashboardRequest
  property_count: 4
  slug: amazon-cloudtrail-update-dashboard-request
- name: UpdateDashboardResponse
  property_count: 8
  slug: amazon-cloudtrail-update-dashboard-response
- name: UpdateEventDataStoreRequest
  property_count: 9
  slug: amazon-cloudtrail-update-event-data-store-request
- name: UpdateEventDataStoreResponse
  property_count: 14
  slug: amazon-cloudtrail-update-event-data-store-response
- name: CreateEventDataStoreRequest
  property_count: 3
  slug: cloudtrail-create-event-data-store-request
- name: CreateEventDataStoreResponse
  property_count: 5
  slug: cloudtrail-create-event-data-store-response
- name: CreateTrailRequest
  property_count: 7
  slug: cloudtrail-create-trail-request
- name: CreateTrailResponse
  property_count: 5
  slug: cloudtrail-create-trail-response
- name: DescribeTrailsResponse
  property_count: 1
  slug: cloudtrail-describe-trails-response
- name: ListEventDataStoresResponse
  property_count: 2
  slug: cloudtrail-list-event-data-stores-response
- name: LookupEventsRequest
  property_count: 5
  slug: cloudtrail-lookup-events-request
- name: LookupEventsResponse
  property_count: 2
  slug: cloudtrail-lookup-events-response
json_structures:
- name: Cloudtrail Create Event Data Store Request Structure
  property_count: 3
  slug: cloudtrail-create-event-data-store-request-structure
- name: Cloudtrail Create Event Data Store Response Structure
  property_count: 5
  slug: cloudtrail-create-event-data-store-response-structure
- name: Cloudtrail Create Trail Request Structure
  property_count: 7
  slug: cloudtrail-create-trail-request-structure
- name: Cloudtrail Create Trail Response Structure
  property_count: 5
  slug: cloudtrail-create-trail-response-structure
- name: Cloudtrail Describe Trails Response Structure
  property_count: 1
  slug: cloudtrail-describe-trails-response-structure
- name: Cloudtrail List Event Data Stores Response Structure
  property_count: 2
  slug: cloudtrail-list-event-data-stores-response-structure
- name: Cloudtrail Lookup Events Request Structure
  property_count: 5
  slug: cloudtrail-lookup-events-request-structure
- name: Cloudtrail Lookup Events Response Structure
  property_count: 2
  slug: cloudtrail-lookup-events-response-structure
jsonld:
- class_count: 9
  name: Amazon Cloudtrail Context
  property_count: 21
  slug: amazon-cloudtrail-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 5 tools listed.
  name: Amazon CloudTrail MCP Server
  slug: awslabs-cloudtrail-mcp-server
modified: '2026-06-20'
name: Amazon CloudTrail
nav: Providers
network: true
overview: 'Amazon CloudTrail is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Event Data Stores API, Events API, Trails API, and 7 more. Tagged areas include Amazon Web Services, Cloud Trail, Audit, Compliance, and Governance.


  The Amazon CloudTrail catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon CloudTrail''s developer surface includes getting-started guide, CLI, changelog, authentication, developer portal, documentation, support, and 54 more developer resources.'
plans:
- name: Amazon CloudTrail Plans Pricing
  plan_count: 12
  slug: amazon-cloudtrail-plans-pricing
- name: Amazon CloudTrail Price Estimates
  plan_count: 0
  slug: amazon-cloudtrail-price-estimates
random_paper: 6
rate_limits:
- limit_count: 7
  name: Amazon CloudTrail Rate Limits
  slug: amazon-cloudtrail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon CloudTrail — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-cloudtrail-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon CloudTrail API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: amazon-cloudtrail-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon CloudTrail API Rules
  rule_count: 24
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 10
  slug: amazon-cloudtrail-spectral-rules
score:
  band: exemplar
  composite: 85.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 78.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 85.07
  coverage:
    artifact_dirs: 48
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 82.0
    discoverability: 80.0
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 85.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/amazon-cloudtrail/amazon-cloudtrail-2026-07-25T195952.png
security:
- kind: authentication
  name: Amazon CloudTrail Authentication
  slug: amazon-cloudtrail-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CloudTrail Domain Security
  slug: amazon-cloudtrail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CloudTrail Vulnerability Disclosure
  slug: amazon-cloudtrail-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CloudTrail Trust Center
  slug: amazon-cloudtrail-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: create-and-start-trail
  slug: amazon-cloudtrail-create-and-start-trail
  url: https://artifacts.apis.io/amazon-cloudtrail/skills/amazon-cloudtrail-create-and-start-trail.md
- name: lookup-recent-activity
  slug: amazon-cloudtrail-lookup-recent-activity
  url: https://artifacts.apis.io/amazon-cloudtrail/skills/amazon-cloudtrail-lookup-recent-activity.md
- name: run-lake-query
  slug: amazon-cloudtrail-run-lake-query
  url: https://artifacts.apis.io/amazon-cloudtrail/skills/amazon-cloudtrail-run-lake-query.md
slug: amazon-cloudtrail
tags:
- Amazon Web Services
- Cloud Trail
- Audit
- Compliance
- Governance
- Security
use_cases:
- description: Demonstrate adherence to SOC, PCI DSS, and HIPAA regulations with audit logs.
  name: Compliance Auditing
- description: Record and monitor user and API activity for security incident detection.
  name: Security Monitoring
- description: Investigate operational issues by querying historical API activity.
  name: Operational Debugging
- description: Track who made changes to AWS resources and when for governance accountability.
  name: Governance
website: https://aws.amazon.com/cloudtrail/
---
