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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Amazon Data Exchange Agentic Access
  operation_count: 37
  slug: amazon-data-exchange-agentic-access
  summary_line: 37 operations · 22 acting · 1 human-in-the-loop
api_count: 8
apis:
- baseURL: https://dataexchange.amazonaws.com
  baseurl_source: declared
  description: Operations for managing data assets within revisions
  name: Amazon Data Exchange Assets API
  phrasing_intents:
  - id: DeleteAsset
    intent: Delete an asset from a data set revision
    question: How do I remove a file asset from a data set revision?
  - id: GetAsset
    intent: Get an asset in a data set revision
    question: What are the details of a specific file asset in a data set revision?
  - id: UpdateAsset
    intent: Rename an asset in a data set revision
    question: Can I rename a file asset in a data set revision?
  - id: ListRevisionAssets
    intent: List the assets in a data set revision
    question: Which files are in a particular data set revision?
  phrasing_ops: 4
  slug: amazon-data-exchange-assets-api
- baseURL: https://dataexchange.amazonaws.com
  baseurl_source: declared
  description: Operations for managing event-driven actions
  name: Amazon Data Exchange Event Actions API
  phrasing_intents:
  - id: CreateEventAction
    intent: Create an event action
    question: How do I get a notification when a new data set is added to an event source?
  - id: ListEventActions
    intent: List event actions
    question: Which event actions have I set up for my event sources?
  - id: DeleteEventAction
    intent: Delete an event action
    question: How do I stop an event action from firing?
  - id: GetEventAction
    intent: Get an event action
    question: What action is configured for a specific event action?
  - id: UpdateEventAction
    intent: Update an event action
    question: Can I change the action an event action performs?
  phrasing_ops: 5
  slug: amazon-data-exchange-event-actions-api
- baseURL: https://dataexchange.amazonaws.com
  baseurl_source: declared
  description: Operations for import/export jobs
  name: Amazon Data Exchange Jobs API
  phrasing_intents:
  - id: CancelJob
    intent: Cancel a data exchange job
    question: Can I cancel a data exchange job that is still waiting?
  - id: GetJob
    intent: Get a data exchange job
    question: How do I check the status of a data exchange job?
  - id: StartJob
    intent: Start a data exchange job
    question: How do I kick off a data exchange job that is waiting?
  - id: CreateJob
    intent: Create a data exchange job
    question: How do I create a data exchange job to download a dataset?
  - id: ListJobs
    intent: List my data exchange jobs
    question: Which data exchange jobs have I run?
  phrasing_ops: 5
  slug: amazon-data-exchange-jobs-api
- baseURL: https://dataexchange.amazonaws.com
  baseurl_source: declared
  description: Operations for managing data set revisions
  name: Amazon Data Exchange Revisions API
  phrasing_intents:
  - id: CreateRevision
    intent: Create a revision of a data set
    question: How do I add a new revision to a data set?
  - id: ListDataSetRevisions
    intent: List a data set's revisions
    question: What revisions exist for a data set?
  - id: DeleteRevision
    intent: Delete a data set revision
    question: How do I remove a revision from a data set?
  - id: GetRevision
    intent: Get a data set revision
    question: What's in a specific revision of a data set?
  - id: UpdateRevision
    intent: Update a data set revision
    question: Can I finalize a revision so it can be published?
  phrasing_ops: 5
  slug: amazon-data-exchange-revisions-api
- baseURL: https://dataexchange.amazonaws.com
  baseurl_source: declared
  description: Operations for managing resource tags
  name: Amazon Data Exchange Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a resource
    question: Which tags are attached to a Data Exchange product or subscription?
  - id: TagResource
    intent: Tag a resource with metadata
    question: How do I add tags to a Data Exchange product?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove tags from a Data Exchange product?
  phrasing_ops: 3
  slug: amazon-data-exchange-tags-api
- baseURL: https://dataexchange.amazonaws.com
  baseurl_source: declared
  description: The Data Exchange Data Grants API from Amazon Data Exchange — 2 operation(s) for data exchange data grants.
  name: Amazon Data Exchange Data Exchange Data Grants API
  phrasing_intents:
  - id: CreateDataGrant
    intent: Grant access to a data set
    question: How do I share a data set with another AWS account?
  - id: ListDataGrants
    intent: List data grants
    question: Which data sets have I granted access to?
  - id: DeleteDataGrant
    intent: Revoke a data grant
    question: How do I stop sharing a data set with another account?
  - id: GetDataGrant
    intent: Get a data grant
    question: What does one of my data grants contain?
  phrasing_ops: 4
  slug: amazon-data-exchange-data-grants-api
- baseURL: https://dataexchange.amazonaws.com
  baseurl_source: declared
  description: The Data Exchange Operations API from Amazon Data Exchange — 6 operation(s) for data exchange operations.
  name: Amazon Data Exchange Data Exchange Operations API
  phrasing_intents:
  - id: SendApiAsset
    intent: Invoke an API Gateway API asset
    question: How do I call an API asset published through Data Exchange?
  - id: AcceptDataGrant
    intent: Accept a received data grant
    question: How do I accept a data grant I received from a provider?
  - id: GetReceivedDataGrant
    intent: Get a received data grant
    question: What are the details of a data grant I received?
  - id: ListReceivedDataGrants
    intent: List received data grants
    question: Which data grants have I received from providers?
  - id: RevokeRevision
    intent: Revoke subscribers' access to a data set revision
    question: How do I stop subscribers from accessing a revision?
  - id: SendDataSetNotification
    intent: Send a notification about a data set
    question: How do I alert subscribers about a change to a data set?
  phrasing_ops: 6
  slug: amazon-data-exchange-operations-api
- baseURL: https://dataexchange.amazonaws.com
  baseurl_source: declared
  description: Operations for managing data sets
  name: Amazon Data Exchange Datasets API
  phrasing_intents:
  - id: CreateDataSet
    intent: Create a data set
    question: How do I create a data set to share my data?
  - id: ListDataSets
    intent: List my data sets
    question: Which data sets have I created?
  - id: DeleteDataSet
    intent: Delete a data set
    question: How do I delete a data set I no longer need?
  - id: GetDataSet
    intent: Get a data set
    question: What is the description of a data set?
  - id: UpdateDataSet
    intent: Update a data set
    question: Can I rename a data set I already created?
  phrasing_ops: 5
  slug: amazon-data-exchange-datasets-api
arazzos:
- description: Register a RevisionPublished event action, then create and finalize a revision to trigger it.
  name: Amazon Data Exchange Auto Export On Publish
  slug: amazon-data-exchange-auto-export-on-publish-workflow
- description: List owned data sets, inspect the first one, and list its revisions.
  name: Amazon Data Exchange Browse Data Set Revisions
  slug: amazon-data-exchange-browse-data-set-revisions-workflow
- description: Find an in-flight job for a data set and cancel it if it is still running.
  name: Amazon Data Exchange Cancel Running Job
  slug: amazon-data-exchange-cancel-running-job-workflow
- description: Find a revision, confirm it is not finalized, and delete it as a draft.
  name: Amazon Data Exchange Delete Draft Revision
  slug: amazon-data-exchange-delete-draft-revision-workflow
- description: Discover an entitled data set, pick its latest revision, and export it to S3.
  name: Amazon Data Exchange Export Entitled Data
  slug: amazon-data-exchange-export-entitled-data-workflow
- description: Export all assets of a revision to an S3 bucket by creating, starting, and polling a job.
  name: Amazon Data Exchange Export Revision To S3
  slug: amazon-data-exchange-export-revision-to-s3-workflow
- description: Open a revision, import a single asset from a signed URL, wait, and list the result.
  name: Amazon Data Exchange Import Asset From Signed URL
  slug: amazon-data-exchange-import-asset-from-signed-url-workflow
- description: List the assets in a revision and fetch the details of the first asset.
  name: Amazon Data Exchange Inspect Revision Assets
  slug: amazon-data-exchange-inspect-revision-assets-workflow
- description: Create a data set, add a revision, import assets from S3, and finalize it for publishing.
  name: Amazon Data Exchange Publish Data Set
  slug: amazon-data-exchange-publish-data-set-workflow
- description: Locate an asset in a revision and rename it to a new asset name.
  name: Amazon Data Exchange Rename Revision Asset
  slug: amazon-data-exchange-rename-revision-asset-workflow
- description: Create a data set, apply governance tags to it, and read the tags back.
  name: Amazon Data Exchange Tag New Data Set
  slug: amazon-data-exchange-tag-new-data-set-workflow
- description: Read a resource's tags and remove a chosen set of tag keys from it.
  name: Amazon Data Exchange Untag Resource
  slug: amazon-data-exchange-untag-resource-workflow
- description: Read a data set, update its name and description, and verify the change.
  name: Amazon Data Exchange Update Data Set Metadata
  slug: amazon-data-exchange-update-data-set-metadata-workflow
- description: Find an existing event action, repoint its export destination, and verify the change.
  name: Amazon Data Exchange Update Event Action Destination
  slug: amazon-data-exchange-update-event-action-destination-workflow
artifact_total: 145
collections:
- collection_type: postman
  name: AWS Data Exchange API
  slug: postman-amazon-data-exchange
- collection_type: open
  name: AWS Data Exchange Assets API
  slug: open-amazon-data-exchange-assets-api
- collection_type: open
  name: AWS Data Exchange Assets Data Sets API
  slug: open-amazon-data-exchange-data-sets-api
- collection_type: open
  name: AWS Data Exchange Assets Event Actions API
  slug: open-amazon-data-exchange-event-actions-api
- collection_type: open
  name: AWS Data Exchange Assets Jobs API
  slug: open-amazon-data-exchange-jobs-api
- collection_type: open
  name: AWS Data Exchange Assets Revisions API
  slug: open-amazon-data-exchange-revisions-api
- collection_type: open
  name: AWS Data Exchange Assets Tags API
  slug: open-amazon-data-exchange-tags-api
- collection_type: open
  name: AWS Data Exchange API
  slug: open-amazon-data-exchange
common:
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/rules/amazon-data-exchange-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-data-exchange-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/rules/amazon-data-exchange-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-data-exchange-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/rules/amazon-data-exchange-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-data-exchange-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/vocabulary/amazon-data-exchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-data-exchange-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/data-model/amazon-data-exchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-data-exchange-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-data-exchange/cli/amazon-data-exchange-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-data-exchange-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-data-exchange/changelog/amazon-data-exchange-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-data-exchange-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/lifecycle/amazon-data-exchange-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-data-exchange-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/errors/amazon-data-exchange-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-data-exchange-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/conformance/amazon-data-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-data-exchange-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-data-exchange/llms/amazon-data-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-data-exchange-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-data-exchange/well-known/amazon-data-exchange-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-data-exchange-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-data-exchange/well-known/amazon-data-exchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-data-exchange-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-exchange/hosts/amazon-data-exchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-data-exchange-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-data-exchange/integrations/amazon-data-exchange-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-data-exchange-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-exchange/vendors/amazon-data-exchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-data-exchange-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-data-exchange/packages/amazon-data-exchange-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-data-exchange-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-data-exchange/packages/amazon-data-exchange-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-data-exchange-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-data-exchange/plans/amazon-data-exchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-data-exchange-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-data-exchange/rate-limits/amazon-data-exchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-data-exchange-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-data-exchange/finops/amazon-data-exchange-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-data-exchange-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/data-exchange/
- group: agent
  href: https://artifacts.apis.io/amazon-data-exchange/agentic-access/amazon-data-exchange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-data-exchange-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-exchange/security/amazon-data-exchange-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-data-exchange-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-exchange/security/amazon-data-exchange-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-data-exchange-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-exchange/security/amazon-data-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-data-exchange-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-exchange/authentication/amazon-data-exchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-data-exchange-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-data-exchange/overview
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-auto-export-on-publish-workflow.yml
  title: Amazon Data Exchange Auto Export On Publish
  type: Arazzo
  url: arazzo/amazon-data-exchange-auto-export-on-publish-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-browse-data-set-revisions-workflow.yml
  title: Amazon Data Exchange Browse Data Set Revisions
  type: Arazzo
  url: arazzo/amazon-data-exchange-browse-data-set-revisions-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-cancel-running-job-workflow.yml
  title: Amazon Data Exchange Cancel Running Job
  type: Arazzo
  url: arazzo/amazon-data-exchange-cancel-running-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-delete-draft-revision-workflow.yml
  title: Amazon Data Exchange Delete Draft Revision
  type: Arazzo
  url: arazzo/amazon-data-exchange-delete-draft-revision-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-export-entitled-data-workflow.yml
  title: Amazon Data Exchange Export Entitled Data
  type: Arazzo
  url: arazzo/amazon-data-exchange-export-entitled-data-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-export-revision-to-s3-workflow.yml
  title: Amazon Data Exchange Export Revision To S3
  type: Arazzo
  url: arazzo/amazon-data-exchange-export-revision-to-s3-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-import-asset-from-signed-url-workflow.yml
  title: Amazon Data Exchange Import Asset From Signed URL
  type: Arazzo
  url: arazzo/amazon-data-exchange-import-asset-from-signed-url-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-inspect-revision-assets-workflow.yml
  title: Amazon Data Exchange Inspect Revision Assets
  type: Arazzo
  url: arazzo/amazon-data-exchange-inspect-revision-assets-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-publish-data-set-workflow.yml
  title: Amazon Data Exchange Publish Data Set
  type: Arazzo
  url: arazzo/amazon-data-exchange-publish-data-set-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-rename-revision-asset-workflow.yml
  title: Amazon Data Exchange Rename Revision Asset
  type: Arazzo
  url: arazzo/amazon-data-exchange-rename-revision-asset-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-tag-new-data-set-workflow.yml
  title: Amazon Data Exchange Tag New Data Set
  type: Arazzo
  url: arazzo/amazon-data-exchange-tag-new-data-set-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-untag-resource-workflow.yml
  title: Amazon Data Exchange Untag Resource
  type: Arazzo
  url: arazzo/amazon-data-exchange-untag-resource-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-update-data-set-metadata-workflow.yml
  title: Amazon Data Exchange Update Data Set Metadata
  type: Arazzo
  url: arazzo/amazon-data-exchange-update-data-set-metadata-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/arazzo/amazon-data-exchange-update-event-action-destination-workflow.yml
  title: Amazon Data Exchange Update Event Action Destination
  type: Arazzo
  url: arazzo/amazon-data-exchange-update-event-action-destination-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/data-exchange/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/data-exchange/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/data-exchange/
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
  url: https://aws.amazon.com/blogs/big-data/category/analytics/aws-data-exchange/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/dataexchange/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/rules/amazon-data-exchange-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-data-exchange-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-exchange/vocabulary/amazon-data-exchange-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-data-exchange-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-data-exchange/terms/amazon-data-exchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-data-exchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-exchange/privacy/amazon-data-exchange-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-data-exchange-privacy-policy.yml
created: '2026-03-16'
description: AWS Data Exchange makes it easy to find, subscribe to, and use third-party data in the cloud. Qualified data providers can publish data products consisting of data sets with versioned revisions and assets including S3 snapshots, Redshift data shares, API Gateway APIs, and Lake Formation permissions. Subscribers can find and subscribe to data products directly in the AWS Management Console and use the Data Exchange API to load data into Amazon S3 for analysis with AWS analytics and machine learning services.
examples:
- key_count: 6
  name: Asset Example
  slug: asset-example
- key_count: 4
  name: Create Data Set Request Example
  slug: create-data-set-request-example
- key_count: 2
  name: Create Event Action Request Example
  slug: create-event-action-request-example
- key_count: 2
  name: Create Job Request Example
  slug: create-job-request-example
- key_count: 2
  name: Create Revision Request Example
  slug: create-revision-request-example
- key_count: 8
  name: Data Set Example
  slug: data-set-example
- key_count: 3
  name: Error Example
  slug: error-example
- key_count: 4
  name: Event Action Example
  slug: event-action-example
- key_count: 6
  name: Job Example
  slug: job-example
- key_count: 1
  name: List Data Set Revisions Response Example
  slug: list-data-set-revisions-response-example
- key_count: 1
  name: List Data Sets Response Example
  slug: list-data-sets-response-example
- key_count: 1
  name: List Event Actions Response Example
  slug: list-event-actions-response-example
- key_count: 1
  name: List Jobs Response Example
  slug: list-jobs-response-example
- key_count: 1
  name: List Revision Assets Response Example
  slug: list-revision-assets-response-example
- key_count: 1
  name: List Tags Response Example
  slug: list-tags-response-example
- key_count: 7
  name: Revision Example
  slug: revision-example
- key_count: 2
  name: Start Job Response Example
  slug: start-job-response-example
- key_count: 1
  name: Tag Resource Request Example
  slug: tag-resource-request-example
- key_count: 1
  name: Update Asset Request Example
  slug: update-asset-request-example
- key_count: 2
  name: Update Data Set Request Example
  slug: update-data-set-request-example
- key_count: 1
  name: Update Event Action Request Example
  slug: update-event-action-request-example
- key_count: 2
  name: Update Revision Request Example
  slug: update-revision-request-example
features:
- description: Create, update, and manage data sets containing versioned collections of data available for subscription and distribution in the marketplace.
  name: Data Set Management
- description: Organize data into versioned revisions with comments, then finalize and publish them to make data available to subscribers automatically.
  name: Revision Publishing
- description: Support for S3 snapshots, Redshift data shares, API Gateway APIs, Lake Formation permissions, and S3 data access as asset types.
  name: Multi-Format Asset Support
- description: Asynchronous import/export jobs for transferring data between external sources (S3, Redshift) and Data Exchange revisions at scale.
  name: Import and Export Jobs
- description: Configurable event actions that automatically export revision data to S3 when a new revision is published, eliminating manual downloads.
  name: Event-Driven Delivery
- description: Seamlessly list and sell data products in AWS Marketplace with built-in billing, subscription management, and entitlement enforcement.
  name: AWS Marketplace Integration
- description: Control access to data products using AWS IAM policies and resource- level permissions with ARN-based resource identification.
  name: Fine-Grained Access Control
finops:
- has_sources: true
  method: derived
  name: Amazon Data Exchange Finops
  primary_unit: active data grant hour
  service_category: ''
  slug: amazon-data-exchange-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-data-exchange.png
integrations:
- description: Primary storage integration for Data Exchange assets — used as both source for imports and destination for exports via job operations.
  name: Amazon S3
- description: Share Redshift tables and views directly through Data Exchange without copying data, enabling live query access for subscribers.
  name: Amazon Redshift
- description: Distribute Lake Formation data permissions through Data Exchange, giving subscribers governed access to data lake resources.
  name: AWS Lake Formation
- description: Expose API-based data products through Data Exchange, allowing subscribers to call APIs for real-time data access.
  name: Amazon API Gateway
- description: Catalog and transform Data Exchange S3 datasets using AWS Glue for ETL and data lake integration workflows.
  name: AWS Glue
- description: Query Data Exchange S3 snapshot data directly with SQL using Athena for serverless analytics on subscribed datasets.
  name: Amazon Athena
- description: Use third-party datasets from Data Exchange as training data for machine learning models in Amazon SageMaker.
  name: Amazon SageMaker
json_schemas:
- name: AcceptDataGrantResponse
  property_count: 13
  slug: amazon-data-exchange-accept-data-grant-response
- name: CreateDataGrantRequest
  property_count: 7
  slug: amazon-data-exchange-create-data-grant-request
- name: CreateDataGrantResponse
  property_count: 15
  slug: amazon-data-exchange-create-data-grant-response
- name: CreateDataSetRequest
  property_count: 4
  slug: amazon-data-exchange-create-data-set-request
- name: CreateDataSetResponse
  property_count: 11
  slug: amazon-data-exchange-create-data-set-response
- name: DeleteDataGrantRequest
  property_count: 1
  slug: amazon-data-exchange-delete-data-grant-request
- name: GetDataGrantResponse
  property_count: 15
  slug: amazon-data-exchange-get-data-grant-response
- name: GetDataSetResponse
  property_count: 11
  slug: amazon-data-exchange-get-data-set-response
- name: GetReceivedDataGrantResponse
  property_count: 13
  slug: amazon-data-exchange-get-received-data-grant-response
- name: ListDataGrantsRequest
  property_count: 2
  slug: amazon-data-exchange-list-data-grants-request
- name: ListDataGrantsResponse
  property_count: 2
  slug: amazon-data-exchange-list-data-grants-response
- name: ListDataSetsRequest
  property_count: 3
  slug: amazon-data-exchange-list-data-sets-request
- name: ListDataSetsResponse
  property_count: 2
  slug: amazon-data-exchange-list-data-sets-response
- name: RevokeRevisionRequest
  property_count: 3
  slug: amazon-data-exchange-revoke-revision-request
- name: RevokeRevisionResponse
  property_count: 11
  slug: amazon-data-exchange-revoke-revision-response
- name: SendApiAssetRequest
  property_count: 8
  slug: amazon-data-exchange-send-api-asset-request
- name: SendDataSetNotificationRequest
  property_count: 6
  slug: amazon-data-exchange-send-data-set-notification-request
- name: UpdateDataSetResponse
  property_count: 10
  slug: amazon-data-exchange-update-data-set-response
- name: Asset
  property_count: 9
  slug: asset
- name: Create Data Set Request
  property_count: 4
  slug: create-data-set-request
- name: Create Event Action Request
  property_count: 2
  slug: create-event-action-request
- name: Create Job Request
  property_count: 2
  slug: create-job-request
- name: Create Revision Request
  property_count: 2
  slug: create-revision-request
- name: Data Set
  property_count: 9
  slug: data-set
- name: Error
  property_count: 3
  slug: error
- name: Event Action
  property_count: 6
  slug: event-action
- name: Job
  property_count: 8
  slug: job
- name: List Data Set Revisions Response
  property_count: 2
  slug: list-data-set-revisions-response
- name: List Data Sets Response
  property_count: 2
  slug: list-data-sets-response
- name: List Event Actions Response
  property_count: 2
  slug: list-event-actions-response
- name: List Jobs Response
  property_count: 2
  slug: list-jobs-response
- name: List Revision Assets Response
  property_count: 2
  slug: list-revision-assets-response
- name: List Tags Response
  property_count: 1
  slug: list-tags-response
- name: Revision
  property_count: 8
  slug: revision
- name: Start Job Response
  property_count: 2
  slug: start-job-response
- name: Tag Resource Request
  property_count: 1
  slug: tag-resource-request
- name: Update Asset Request
  property_count: 1
  slug: update-asset-request
- name: Update Data Set Request
  property_count: 2
  slug: update-data-set-request
- name: Update Event Action Request
  property_count: 1
  slug: update-event-action-request
- name: Update Revision Request
  property_count: 2
  slug: update-revision-request
json_structures:
- name: Asset Structure
  property_count: 0
  slug: asset-structure
- name: Create Data Set Request Structure
  property_count: 0
  slug: create-data-set-request-structure
- name: Create Event Action Request Structure
  property_count: 0
  slug: create-event-action-request-structure
- name: Create Job Request Structure
  property_count: 0
  slug: create-job-request-structure
- name: Create Revision Request Structure
  property_count: 0
  slug: create-revision-request-structure
- name: Data Set Structure
  property_count: 0
  slug: data-set-structure
- name: Error Structure
  property_count: 0
  slug: error-structure
- name: Event Action Structure
  property_count: 0
  slug: event-action-structure
- name: Job Structure
  property_count: 0
  slug: job-structure
- name: List Data Set Revisions Response Structure
  property_count: 0
  slug: list-data-set-revisions-response-structure
- name: List Data Sets Response Structure
  property_count: 0
  slug: list-data-sets-response-structure
- name: List Event Actions Response Structure
  property_count: 0
  slug: list-event-actions-response-structure
- name: List Jobs Response Structure
  property_count: 0
  slug: list-jobs-response-structure
- name: List Revision Assets Response Structure
  property_count: 0
  slug: list-revision-assets-response-structure
- name: List Tags Response Structure
  property_count: 0
  slug: list-tags-response-structure
- name: Revision Structure
  property_count: 0
  slug: revision-structure
- name: Start Job Response Structure
  property_count: 0
  slug: start-job-response-structure
- name: Tag Resource Request Structure
  property_count: 0
  slug: tag-resource-request-structure
- name: Update Asset Request Structure
  property_count: 0
  slug: update-asset-request-structure
- name: Update Data Set Request Structure
  property_count: 0
  slug: update-data-set-request-structure
- name: Update Event Action Request Structure
  property_count: 0
  slug: update-event-action-request-structure
- name: Update Revision Request Structure
  property_count: 0
  slug: update-revision-request-structure
jsonld:
- class_count: 0
  name: Amazon Data Exchange Context
  property_count: 49
  slug: amazon-data-exchange-context
layout: provider
modified: '2026-11-11'
name: Amazon Data Exchange
nav: Providers
network: true
overview: 'Amazon Data Exchange is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Assets API, Event Actions API, Jobs API, and 5 more. Tagged areas include Amazon Web Services, Data Exchange, Data Marketplace, Third-Party Data, and Analytics.


  The Amazon Data Exchange catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Data Exchange''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 57 more developer resources.'
plans:
- name: Amazon Data Exchange Plans Pricing
  plan_count: 2
  slug: amazon-data-exchange-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Amazon Data Exchange Rate Limits
  slug: amazon-data-exchange-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Data Exchange — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-data-exchange-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon Data Exchange API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: amazon-data-exchange-rules
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Amazon Data Exchange API Rules
  rule_count: 36
  severity_counts:
    error: 13
    hint: 0
    info: 7
    warn: 16
  slug: amazon-data-exchange-spectral-rules
score:
  band: exemplar
  composite: 77.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.54
  coverage:
    artifact_dirs: 43
    catalog_earned: 89.0
    catalog_earned_first_party: 20.0
    catalog_gap: 26.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 82.3
    developer_ergonomics: 80.2
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 77.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-data-exchange/amazon-data-exchange-2026-06-20T171621.png
security:
- kind: authentication
  name: Amazon Data Exchange Authentication
  slug: amazon-data-exchange-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Data Exchange Domain Security
  slug: amazon-data-exchange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Data Exchange Vulnerability Disclosure
  slug: amazon-data-exchange-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Data Exchange Trust Center
  slug: amazon-data-exchange-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-data-exchange
tags:
- Amazon Web Services
- Data Exchange
- Data Marketplace
- Third-Party Data
- Analytics
- Subscription
use_cases:
- description: Subscribe to curated third-party datasets from financial data providers, healthcare data aggregators, weather services, and market research firms.
  name: Third-Party Data Acquisition
- description: Publish and sell proprietary datasets to other AWS customers via the marketplace with automated billing and subscription management.
  name: Data Product Monetization
- description: Configure event actions to automatically deliver new data revisions to S3, enabling downstream analytics pipelines to process fresh data.
  name: Automated Data Pipelines
- description: Access high-quality labeled datasets and specialized data products from Data Exchange to train and improve machine learning models.
  name: ML Training Data
- description: Subscribe to compliance reference data including sanctions lists, legal entity identifiers, and regulatory taxonomies via Data Exchange.
  name: Regulatory Compliance Data
website: https://aws.amazon.com/data-exchange/
---
