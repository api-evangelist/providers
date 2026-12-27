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
    agent_skills: false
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: Amazon AppFlow Agentic Access
  operation_count: 25
  slug: amazon-appflow-agentic-access
  summary_line: 25 operations · 21 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://appflow.amazonaws.com
  baseurl_source: declared
  description: Operations for managing connector profiles and connector registrations
  name: Amazon AppFlow Connectors API
  phrasing_intents:
  - id: CreateConnectorProfile
    intent: Create a connector profile
    question: How do I store credentials for a Salesforce or ServiceNow connector?
  - id: DeleteConnectorProfile
    intent: Delete a connector profile
    question: How do I delete a connector profile I no longer use?
  - id: DescribeConnector
    intent: Describe a connector
    question: What does a custom connector registered in my account look like?
  - id: DescribeConnectorEntity
    intent: Describe a connector entity
    question: What fields does a Salesforce Account entity have?
  - id: DescribeConnectorProfiles
    intent: Describe connector profiles
    question: Which connector profiles exist in my account?
  - id: DescribeConnectors
    intent: Describe connectors vended by AppFlow
    question: What connectors does Amazon AppFlow vended for my account?
  - id: ListConnectorEntities
    intent: List entities a connector supports
    question: Which entities does a Salesforce connector support?
  - id: ListConnectors
    intent: List custom connectors registered in my account
    question: Which custom connectors have I registered in my account?
  phrasing_ops: 13
  slug: amazon-appflow-connectors-api
- baseURL: https://appflow.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing data flows
  name: Amazon AppFlow Flows API
  phrasing_intents:
  - id: CancelFlowExecutions
    intent: Cancel active runs of a flow
    question: How do I stop the currently running executions of a flow?
  - id: CreateFlow
    intent: Create a data flow
    question: How do I set up a new data flow between a source and destination?
  - id: DeleteFlow
    intent: Delete a flow
    question: How do I delete a flow I no longer need?
  - id: DescribeFlow
    intent: Describe a flow
    question: What are the source, destination and trigger settings of a flow?
  - id: DescribeFlowExecutionRecords
    intent: List a flow's execution history
    question: What runs has a flow completed, and did they succeed?
  - id: ListFlows
    intent: List my flows
    question: Which flows are set up in my account?
  - id: StartFlow
    intent: Run an on-demand flow now
    question: How do I run an on-demand flow immediately?
  - id: StopFlow
    intent: Deactivate a schedule or event-triggered flow
    question: How do I deactivate a scheduled flow so it stops running?
  phrasing_ops: 9
  slug: amazon-appflow-flows-api
- baseURL: https://appflow.amazonaws.com
  baseurl_source: declared
  description: Operations for managing resource tags
  name: Amazon AppFlow Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an AppFlow flow
    question: Which tags are attached to a particular AppFlow flow?
  - id: TagResource
    intent: Tag an AppFlow flow
    question: How do I add a tag to an AppFlow flow?
  - id: UntagResource
    intent: Remove tags from an AppFlow flow
    question: How do I remove a tag from an AppFlow flow?
  phrasing_ops: 3
  slug: amazon-appflow-tags-api
artifact_total: 220
collections:
- collection_type: postman
  name: Amazon AppFlow Connectors API
  slug: postman-amazon-appflow-connectors-api
- collection_type: postman
  name: Amazon AppFlow Connectors Flows API
  slug: postman-amazon-appflow-flows-api
- collection_type: postman
  name: Amazon AppFlow Connectors Tags API
  slug: postman-amazon-appflow-tags-api
- collection_type: open
  name: Amazon AppFlow Connectors API
  slug: open-amazon-appflow-connectors-api
- collection_type: open
  name: Amazon AppFlow Connectors Flows API
  slug: open-amazon-appflow-flows-api
- collection_type: open
  name: Amazon AppFlow Connectors Tags API
  slug: open-amazon-appflow-tags-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-appflow/finops/amazon-appflow-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-appflow-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-appflow/rate-limits/amazon-appflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-appflow-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-appflow/rules/amazon-appflow-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-appflow-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-appflow/rules/amazon-appflow-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-appflow-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-appflow/rules/amazon-appflow-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-appflow-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-appflow/vocabulary/amazon-appflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-appflow-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-appflow/data-model/amazon-appflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-appflow-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-appflow/cli/amazon-appflow-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-appflow-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-appflow/changelog/amazon-appflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-appflow-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/whitepapers/latest/aws-caf-security-perspective/deprecation.html
- group: other
  href: https://artifacts.apis.io/amazon-appflow/hosts/amazon-appflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-appflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-appflow/vendors/amazon-appflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-appflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-appflow/packages/amazon-appflow-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-appflow-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: auth
  href: https://artifacts.apis.io/amazon-appflow/security/amazon-appflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-appflow-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-appflow/plans/amazon-appflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-appflow-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/appflow/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-appflow/overview
- group: agent
  href: https://artifacts.apis.io/amazon-appflow/agentic-access/amazon-appflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-appflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-appflow/security/amazon-appflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-appflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-appflow/security/amazon-appflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-appflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-appflow/authentication/amazon-appflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-appflow-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://console.aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/appflow/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/appflow/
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
  url: https://aws.amazon.com/blogs/aws/category/application-integration/amazon-appflow/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/appflow
- group: start
  title: ''
  type: SignUp
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: operate
  title: ''
  type: FAQ
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-appflow
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-appflow/rules/amazon-appflow-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-appflow-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-appflow/vocabulary/amazon-appflow-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-appflow-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/amazon-appflow/packages/amazon-appflow-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-appflow-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-appflow/well-known/amazon-appflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-appflow-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-appflow/well-known/amazon-appflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-appflow-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-appflow/mcp/amazon-appflow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-appflow-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-appflow/llms/amazon-appflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-appflow-llms.txt
- group: other
  href: https://artifacts.apis.io/amazon-appflow/overlays/amazon-appflow-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-appflow-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/amazon-appflow/conformance/amazon-appflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-appflow-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-appflow/errors/amazon-appflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-appflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-appflow/lifecycle/amazon-appflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-appflow-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-appflow/terms/amazon-appflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-appflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-appflow/privacy/amazon-appflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-appflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-appflow/compliance/amazon-appflow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-appflow-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-appflow/ai-preferences/amazon-appflow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-appflow-ai-preferences.yml
created: '2024-01-15'
description: Amazon AppFlow is a fully managed integration service that enables you to securely transfer data between SaaS applications like Salesforce, SAP, Zendesk, Slack, and ServiceNow, and AWS services like Amazon S3 and Amazon Redshift, in just a few clicks.
examples:
- key_count: 10
  name: Amazon AppFlow Example
  slug: amazon-appflow-example
- key_count: 2
  name: Appflow Cancel Flow Executions Request Example
  slug: appflow-cancel-flow-executions-request-example
- key_count: 1
  name: Appflow Cancel Flow Executions Response Example
  slug: appflow-cancel-flow-executions-response-example
- key_count: 10
  name: Appflow Connector Detail Example
  slug: appflow-connector-detail-example
- key_count: 3
  name: Appflow Connector Entity Example
  slug: appflow-connector-entity-example
- key_count: 10
  name: Appflow Connector Entity Field Example
  slug: appflow-connector-entity-field-example
- key_count: 10
  name: Appflow Connector Profile Example
  slug: appflow-connector-profile-example
- key_count: 7
  name: Appflow Create Connector Profile Request Example
  slug: appflow-create-connector-profile-request-example
- key_count: 1
  name: Appflow Create Connector Profile Response Example
  slug: appflow-create-connector-profile-response-example
- key_count: 10
  name: Appflow Create Flow Request Example
  slug: appflow-create-flow-request-example
- key_count: 2
  name: Appflow Create Flow Response Example
  slug: appflow-create-flow-response-example
- key_count: 2
  name: Appflow Delete Connector Profile Request Example
  slug: appflow-delete-connector-profile-request-example
- key_count: 2
  name: Appflow Delete Flow Request Example
  slug: appflow-delete-flow-request-example
- key_count: 4
  name: Appflow Describe Connector Entity Request Example
  slug: appflow-describe-connector-entity-request-example
- key_count: 1
  name: Appflow Describe Connector Entity Response Example
  slug: appflow-describe-connector-entity-response-example
- key_count: 5
  name: Appflow Describe Connector Profiles Request Example
  slug: appflow-describe-connector-profiles-request-example
- key_count: 2
  name: Appflow Describe Connector Profiles Response Example
  slug: appflow-describe-connector-profiles-response-example
- key_count: 2
  name: Appflow Describe Connector Request Example
  slug: appflow-describe-connector-request-example
- key_count: 1
  name: Appflow Describe Connector Response Example
  slug: appflow-describe-connector-response-example
- key_count: 3
  name: Appflow Describe Connectors Request Example
  slug: appflow-describe-connectors-request-example
- key_count: 3
  name: Appflow Describe Connectors Response Example
  slug: appflow-describe-connectors-response-example
- key_count: 3
  name: Appflow Describe Flow Execution Records Request Example
  slug: appflow-describe-flow-execution-records-request-example
- key_count: 2
  name: Appflow Describe Flow Execution Records Response Example
  slug: appflow-describe-flow-execution-records-response-example
- key_count: 1
  name: Appflow Describe Flow Request Example
  slug: appflow-describe-flow-request-example
- key_count: 10
  name: Appflow Describe Flow Response Example
  slug: appflow-describe-flow-response-example
- key_count: 4
  name: Appflow Destination Flow Config Example
  slug: appflow-destination-flow-config-example
- key_count: 3
  name: Appflow Execution Details Example
  slug: appflow-execution-details-example
- key_count: 5
  name: Appflow Execution Result Example
  slug: appflow-execution-result-example
- key_count: 10
  name: Appflow Flow Definition Example
  slug: appflow-flow-definition-example
- key_count: 7
  name: Appflow Flow Execution Example
  slug: appflow-flow-execution-example
- key_count: 6
  name: Appflow List Connector Entities Request Example
  slug: appflow-list-connector-entities-request-example
- key_count: 2
  name: Appflow List Connector Entities Response Example
  slug: appflow-list-connector-entities-response-example
- key_count: 2
  name: Appflow List Connectors Request Example
  slug: appflow-list-connectors-request-example
- key_count: 2
  name: Appflow List Connectors Response Example
  slug: appflow-list-connectors-response-example
- key_count: 2
  name: Appflow List Flows Request Example
  slug: appflow-list-flows-request-example
- key_count: 2
  name: Appflow List Flows Response Example
  slug: appflow-list-flows-response-example
- key_count: 1
  name: Appflow List Tags For Resource Response Example
  slug: appflow-list-tags-for-resource-response-example
- key_count: 1
  name: Appflow Metadata Catalog Config Example
  slug: appflow-metadata-catalog-config-example
- key_count: 5
  name: Appflow Register Connector Request Example
  slug: appflow-register-connector-request-example
- key_count: 1
  name: Appflow Register Connector Response Example
  slug: appflow-register-connector-response-example
- key_count: 5
  name: Appflow Reset Connector Metadata Cache Request Example
  slug: appflow-reset-connector-metadata-cache-request-example
- key_count: 8
  name: Appflow Scheduled Trigger Properties Example
  slug: appflow-scheduled-trigger-properties-example
- key_count: 5
  name: Appflow Source Flow Config Example
  slug: appflow-source-flow-config-example
- key_count: 2
  name: Appflow Start Flow Request Example
  slug: appflow-start-flow-request-example
- key_count: 3
  name: Appflow Start Flow Response Example
  slug: appflow-start-flow-response-example
- key_count: 1
  name: Appflow Stop Flow Request Example
  slug: appflow-stop-flow-request-example
- key_count: 2
  name: Appflow Stop Flow Response Example
  slug: appflow-stop-flow-response-example
- key_count: 1
  name: Appflow Tag Resource Request Example
  slug: appflow-tag-resource-request-example
- key_count: 5
  name: Appflow Task Example
  slug: appflow-task-example
- key_count: 2
  name: Appflow Trigger Config Example
  slug: appflow-trigger-config-example
- key_count: 2
  name: Appflow Unregister Connector Request Example
  slug: appflow-unregister-connector-request-example
- key_count: 4
  name: Appflow Update Connector Profile Request Example
  slug: appflow-update-connector-profile-request-example
- key_count: 1
  name: Appflow Update Connector Profile Response Example
  slug: appflow-update-connector-profile-response-example
- key_count: 4
  name: Appflow Update Connector Registration Request Example
  slug: appflow-update-connector-registration-request-example
- key_count: 1
  name: Appflow Update Connector Registration Response Example
  slug: appflow-update-connector-registration-response-example
- key_count: 8
  name: Appflow Update Flow Request Example
  slug: appflow-update-flow-request-example
- key_count: 1
  name: Appflow Update Flow Response Example
  slug: appflow-update-flow-response-example
features:
- description: Create data flows between SaaS applications and AWS services without writing code.
  name: No-Code Data Flows
- description: Schedule data flows to run at configurable intervals using cron or rate expressions.
  name: Scheduled Transfers
- description: Trigger data flows in response to business events from connected SaaS applications.
  name: Event-Triggered Flows
- description: Manually trigger data flows for ad-hoc data transfers.
  name: On-Demand Execution
- description: Apply field mapping, filtering, masking, merging, and arithmetic transformations during transfer.
  name: Data Transformations
- description: Transfer only new or changed records since the last flow run using datetime-based incremental pulls.
  name: Incremental Data Pull
- description: Register custom Lambda-backed connectors for proprietary or unsupported data sources.
  name: Custom Connectors
- description: Automatically catalog transferred data in AWS Glue Data Catalog for discoverability.
  name: Data Catalog Integration
- description: Encrypt data in transit and at rest using AWS KMS customer-managed keys.
  name: KMS Encryption
- description: Transfer data privately over AWS PrivateLink without traversing the public internet.
  name: Private Link Support
finops:
- has_sources: true
  method: derived
  name: Amazon AppFlow Finops
  primary_unit: flow run
  service_category: ''
  slug: amazon-appflow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-appflow.png
integrations:
- description: Bidirectional data transfer between Salesforce CRM and AWS services.
  name: Salesforce
- description: Transfer data from SAP ERP systems via SAPOData connector.
  name: SAP
- description: Sync ServiceNow ITSM data to AWS for analytics and reporting.
  name: ServiceNow
- description: Export Slack workspace data to Amazon S3.
  name: Slack
- description: Transfer Zendesk customer support tickets and data to AWS.
  name: Zendesk
- description: Import Marketo marketing automation data into Amazon Redshift or S3.
  name: Marketo
- description: Export Google Analytics data to Amazon S3 for custom analytics pipelines.
  name: Google Analytics
- description: Use Amazon S3 as both source and destination for AppFlow data flows.
  name: Amazon S3
- description: Load SaaS data directly into Amazon Redshift for SQL analytics.
  name: Amazon Redshift
- description: Send AppFlow data to Amazon EventBridge for event-driven architectures.
  name: Amazon EventBridge
- description: Catalog AppFlow output data automatically in AWS Glue Data Catalog.
  name: AWS Glue
- description: Feed SaaS data into SageMaker Data Wrangler for ML preparation.
  name: Amazon SageMaker
json_schemas:
- name: Amazon AppFlow Flow Definition
  property_count: 11
  slug: amazon-appflow
- name: CancelFlowExecutionsRequest
  property_count: 2
  slug: appflow-cancel-flow-executions-request
- name: CancelFlowExecutionsResponse
  property_count: 1
  slug: appflow-cancel-flow-executions-response
- name: ConnectorDetail
  property_count: 12
  slug: appflow-connector-detail
- name: ConnectorEntityField
  property_count: 10
  slug: appflow-connector-entity-field
- name: ConnectorEntity
  property_count: 3
  slug: appflow-connector-entity
- name: ConnectorProfile
  property_count: 10
  slug: appflow-connector-profile
- name: CreateConnectorProfileRequest
  property_count: 7
  slug: appflow-create-connector-profile-request
- name: CreateConnectorProfileResponse
  property_count: 1
  slug: appflow-create-connector-profile-response
- name: CreateFlowRequest
  property_count: 10
  slug: appflow-create-flow-request
- name: CreateFlowResponse
  property_count: 2
  slug: appflow-create-flow-response
- name: DeleteConnectorProfileRequest
  property_count: 2
  slug: appflow-delete-connector-profile-request
- name: DeleteFlowRequest
  property_count: 2
  slug: appflow-delete-flow-request
- name: DescribeConnectorEntityRequest
  property_count: 4
  slug: appflow-describe-connector-entity-request
- name: DescribeConnectorEntityResponse
  property_count: 1
  slug: appflow-describe-connector-entity-response
- name: DescribeConnectorProfilesRequest
  property_count: 5
  slug: appflow-describe-connector-profiles-request
- name: DescribeConnectorProfilesResponse
  property_count: 2
  slug: appflow-describe-connector-profiles-response
- name: DescribeConnectorRequest
  property_count: 2
  slug: appflow-describe-connector-request
- name: DescribeConnectorResponse
  property_count: 1
  slug: appflow-describe-connector-response
- name: DescribeConnectorsRequest
  property_count: 3
  slug: appflow-describe-connectors-request
- name: DescribeConnectorsResponse
  property_count: 3
  slug: appflow-describe-connectors-response
- name: DescribeFlowExecutionRecordsRequest
  property_count: 3
  slug: appflow-describe-flow-execution-records-request
- name: DescribeFlowExecutionRecordsResponse
  property_count: 2
  slug: appflow-describe-flow-execution-records-response
- name: DescribeFlowRequest
  property_count: 1
  slug: appflow-describe-flow-request
- name: DescribeFlowResponse
  property_count: 18
  slug: appflow-describe-flow-response
- name: DestinationFlowConfig
  property_count: 4
  slug: appflow-destination-flow-config
- name: ExecutionDetails
  property_count: 3
  slug: appflow-execution-details
- name: ExecutionResult
  property_count: 5
  slug: appflow-execution-result
- name: FlowDefinition
  property_count: 15
  slug: appflow-flow-definition
- name: FlowExecution
  property_count: 7
  slug: appflow-flow-execution
- name: ListConnectorEntitiesRequest
  property_count: 6
  slug: appflow-list-connector-entities-request
- name: ListConnectorEntitiesResponse
  property_count: 2
  slug: appflow-list-connector-entities-response
- name: ListConnectorsRequest
  property_count: 2
  slug: appflow-list-connectors-request
- name: ListConnectorsResponse
  property_count: 2
  slug: appflow-list-connectors-response
- name: ListFlowsRequest
  property_count: 2
  slug: appflow-list-flows-request
- name: ListFlowsResponse
  property_count: 2
  slug: appflow-list-flows-response
- name: ListTagsForResourceResponse
  property_count: 1
  slug: appflow-list-tags-for-resource-response
- name: MetadataCatalogConfig
  property_count: 1
  slug: appflow-metadata-catalog-config
- name: RegisterConnectorRequest
  property_count: 5
  slug: appflow-register-connector-request
- name: RegisterConnectorResponse
  property_count: 1
  slug: appflow-register-connector-response
- name: ResetConnectorMetadataCacheRequest
  property_count: 5
  slug: appflow-reset-connector-metadata-cache-request
- name: ScheduledTriggerProperties
  property_count: 8
  slug: appflow-scheduled-trigger-properties
- name: SourceFlowConfig
  property_count: 5
  slug: appflow-source-flow-config
- name: StartFlowRequest
  property_count: 2
  slug: appflow-start-flow-request
- name: StartFlowResponse
  property_count: 3
  slug: appflow-start-flow-response
- name: StopFlowRequest
  property_count: 1
  slug: appflow-stop-flow-request
- name: StopFlowResponse
  property_count: 2
  slug: appflow-stop-flow-response
- name: TagResourceRequest
  property_count: 1
  slug: appflow-tag-resource-request
- name: Task
  property_count: 5
  slug: appflow-task
- name: TriggerConfig
  property_count: 2
  slug: appflow-trigger-config
- name: UnregisterConnectorRequest
  property_count: 2
  slug: appflow-unregister-connector-request
- name: UpdateConnectorProfileRequest
  property_count: 4
  slug: appflow-update-connector-profile-request
- name: UpdateConnectorProfileResponse
  property_count: 1
  slug: appflow-update-connector-profile-response
- name: UpdateConnectorRegistrationRequest
  property_count: 4
  slug: appflow-update-connector-registration-request
- name: UpdateConnectorRegistrationResponse
  property_count: 1
  slug: appflow-update-connector-registration-response
- name: UpdateFlowRequest
  property_count: 8
  slug: appflow-update-flow-request
- name: UpdateFlowResponse
  property_count: 1
  slug: appflow-update-flow-response
json_structures:
- name: Amazon AppFlow Structure
  property_count: 11
  slug: amazon-appflow-structure
- name: Appflow Cancel Flow Executions Request Structure
  property_count: 2
  slug: appflow-cancel-flow-executions-request-structure
- name: Appflow Cancel Flow Executions Response Structure
  property_count: 1
  slug: appflow-cancel-flow-executions-response-structure
- name: Appflow Connector Detail Structure
  property_count: 12
  slug: appflow-connector-detail-structure
- name: Appflow Connector Entity Field Structure
  property_count: 10
  slug: appflow-connector-entity-field-structure
- name: Appflow Connector Entity Structure
  property_count: 3
  slug: appflow-connector-entity-structure
- name: Appflow Connector Profile Structure
  property_count: 10
  slug: appflow-connector-profile-structure
- name: Appflow Create Connector Profile Request Structure
  property_count: 7
  slug: appflow-create-connector-profile-request-structure
- name: Appflow Create Connector Profile Response Structure
  property_count: 1
  slug: appflow-create-connector-profile-response-structure
- name: Appflow Create Flow Request Structure
  property_count: 10
  slug: appflow-create-flow-request-structure
- name: Appflow Create Flow Response Structure
  property_count: 2
  slug: appflow-create-flow-response-structure
- name: Appflow Delete Connector Profile Request Structure
  property_count: 2
  slug: appflow-delete-connector-profile-request-structure
- name: Appflow Delete Flow Request Structure
  property_count: 2
  slug: appflow-delete-flow-request-structure
- name: Appflow Describe Connector Entity Request Structure
  property_count: 4
  slug: appflow-describe-connector-entity-request-structure
- name: Appflow Describe Connector Entity Response Structure
  property_count: 1
  slug: appflow-describe-connector-entity-response-structure
- name: Appflow Describe Connector Profiles Request Structure
  property_count: 5
  slug: appflow-describe-connector-profiles-request-structure
- name: Appflow Describe Connector Profiles Response Structure
  property_count: 2
  slug: appflow-describe-connector-profiles-response-structure
- name: Appflow Describe Connector Request Structure
  property_count: 2
  slug: appflow-describe-connector-request-structure
- name: Appflow Describe Connector Response Structure
  property_count: 1
  slug: appflow-describe-connector-response-structure
- name: Appflow Describe Connectors Request Structure
  property_count: 3
  slug: appflow-describe-connectors-request-structure
- name: Appflow Describe Connectors Response Structure
  property_count: 3
  slug: appflow-describe-connectors-response-structure
- name: Appflow Describe Flow Execution Records Request Structure
  property_count: 3
  slug: appflow-describe-flow-execution-records-request-structure
- name: Appflow Describe Flow Execution Records Response Structure
  property_count: 2
  slug: appflow-describe-flow-execution-records-response-structure
- name: Appflow Describe Flow Request Structure
  property_count: 1
  slug: appflow-describe-flow-request-structure
- name: Appflow Describe Flow Response Structure
  property_count: 18
  slug: appflow-describe-flow-response-structure
- name: Appflow Destination Flow Config Structure
  property_count: 4
  slug: appflow-destination-flow-config-structure
- name: Appflow Execution Details Structure
  property_count: 3
  slug: appflow-execution-details-structure
- name: Appflow Execution Result Structure
  property_count: 5
  slug: appflow-execution-result-structure
- name: Appflow Flow Definition Structure
  property_count: 15
  slug: appflow-flow-definition-structure
- name: Appflow Flow Execution Structure
  property_count: 7
  slug: appflow-flow-execution-structure
- name: Appflow List Connector Entities Request Structure
  property_count: 6
  slug: appflow-list-connector-entities-request-structure
- name: Appflow List Connector Entities Response Structure
  property_count: 2
  slug: appflow-list-connector-entities-response-structure
- name: Appflow List Connectors Request Structure
  property_count: 2
  slug: appflow-list-connectors-request-structure
- name: Appflow List Connectors Response Structure
  property_count: 2
  slug: appflow-list-connectors-response-structure
- name: Appflow List Flows Request Structure
  property_count: 2
  slug: appflow-list-flows-request-structure
- name: Appflow List Flows Response Structure
  property_count: 2
  slug: appflow-list-flows-response-structure
- name: Appflow List Tags For Resource Response Structure
  property_count: 1
  slug: appflow-list-tags-for-resource-response-structure
- name: Appflow Metadata Catalog Config Structure
  property_count: 1
  slug: appflow-metadata-catalog-config-structure
- name: Appflow Register Connector Request Structure
  property_count: 5
  slug: appflow-register-connector-request-structure
- name: Appflow Register Connector Response Structure
  property_count: 1
  slug: appflow-register-connector-response-structure
- name: Appflow Reset Connector Metadata Cache Request Structure
  property_count: 5
  slug: appflow-reset-connector-metadata-cache-request-structure
- name: Appflow Scheduled Trigger Properties Structure
  property_count: 8
  slug: appflow-scheduled-trigger-properties-structure
- name: Appflow Source Flow Config Structure
  property_count: 5
  slug: appflow-source-flow-config-structure
- name: Appflow Start Flow Request Structure
  property_count: 2
  slug: appflow-start-flow-request-structure
- name: Appflow Start Flow Response Structure
  property_count: 3
  slug: appflow-start-flow-response-structure
- name: Appflow Stop Flow Request Structure
  property_count: 1
  slug: appflow-stop-flow-request-structure
- name: Appflow Stop Flow Response Structure
  property_count: 2
  slug: appflow-stop-flow-response-structure
- name: Appflow Tag Resource Request Structure
  property_count: 1
  slug: appflow-tag-resource-request-structure
- name: Appflow Task Structure
  property_count: 5
  slug: appflow-task-structure
- name: Appflow Trigger Config Structure
  property_count: 2
  slug: appflow-trigger-config-structure
- name: Appflow Unregister Connector Request Structure
  property_count: 2
  slug: appflow-unregister-connector-request-structure
- name: Appflow Update Connector Profile Request Structure
  property_count: 4
  slug: appflow-update-connector-profile-request-structure
- name: Appflow Update Connector Profile Response Structure
  property_count: 1
  slug: appflow-update-connector-profile-response-structure
- name: Appflow Update Connector Registration Request Structure
  property_count: 4
  slug: appflow-update-connector-registration-request-structure
- name: Appflow Update Connector Registration Response Structure
  property_count: 1
  slug: appflow-update-connector-registration-response-structure
- name: Appflow Update Flow Request Structure
  property_count: 8
  slug: appflow-update-flow-request-structure
- name: Appflow Update Flow Response Structure
  property_count: 1
  slug: appflow-update-flow-response-structure
jsonld:
- class_count: 61
  name: Amazon Appflow Context
  property_count: 120
  slug: amazon-appflow-context
layout: provider
modified: '2026-09-16'
name: Amazon AppFlow
nav: Providers
network: true
overview: 'Amazon AppFlow is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Connectors API, Flows API, and Tags API. Tagged areas include Amazon Web Services, Connectors, Dataflows, Data Integration, and ETL.


  The Amazon AppFlow catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon AppFlow''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 49 more developer resources.'
plans:
- name: Amazon AppFlow Plans Pricing
  plan_count: 2
  slug: amazon-appflow-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 6
  name: Amazon AppFlow Rate Limits
  slug: amazon-appflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon AppFlow — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: amazon-appflow-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Amazon AppFlow API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: amazon-appflow-rules
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Amazon AppFlow API Rules
  rule_count: 41
  severity_counts:
    error: 17
    hint: 0
    info: 3
    warn: 21
  slug: amazon-appflow-spectral-rules
score:
  band: exemplar
  composite: 79.2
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
    base: 76.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.22
  coverage:
    artifact_dirs: 44
    catalog_earned: 92.0
    catalog_earned_first_party: 20.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 80.2
    discoverability: 80.4
    operational_transparency: 78.6
  previous_composite: 79.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-appflow/amazon-appflow-2026-07-25T195916.png
security:
- kind: authentication
  name: Amazon AppFlow Authentication
  slug: amazon-appflow-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon AppFlow Domain Security
  slug: amazon-appflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon AppFlow Vulnerability Disclosure
  slug: amazon-appflow-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon AppFlow Trust Center
  slug: amazon-appflow-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-appflow
tags:
- Amazon Web Services
- Connectors
- Dataflows
- Data Integration
- ETL
- Integration
- Software-as-a-Service
- Data Transfer
use_cases:
- description: Consolidate marketing, sales, and support data from Salesforce, Marketo, and ServiceNow into Amazon Redshift or S3 for unified customer analytics.
  name: Customer 360
- description: Ingest SaaS data into Amazon SageMaker Data Wrangler for machine learning feature engineering and model training.
  name: ML Data Preparation
- description: Load SaaS application data into Amazon S3 data lakes for centralized analytics and reporting.
  name: Data Lake Ingestion
- description: Transfer Salesforce data in near real-time to Amazon Redshift for operational dashboards and BI reporting.
  name: Real-Time Analytics
- description: Automate workflows by triggering data flows when records are created or updated in SaaS applications.
  name: Cross-Application Automation
- description: Securely extract and archive regulated data from SaaS applications into encrypted AWS storage for compliance auditing.
  name: Data Compliance
website: https://aws.amazon.com/appflow/
---
