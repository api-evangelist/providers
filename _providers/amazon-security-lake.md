---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Amazon Security Lake Agentic Access
  operation_count: 35
  slug: amazon-security-lake-agentic-access
  summary_line: 35 operations · 24 acting
api_count: 5
apis:
- baseURL: https://securitylake.{region}.amazonaws.com
  baseurl_source: declared
  description: Data lake creation and management
  name: Amazon Security Lake Data Lakes API
  phrasing_intents:
  - id: CreateDataLakeExceptionSubscription
    intent: Subscribe to data lake exception notifications
    question: How do I get notified when Security Lake can't resolve an exception?
  - id: DeleteDataLakeExceptionSubscription
    intent: Unsubscribe from data lake exception notifications
    question: How do I stop receiving Security Lake exception notifications?
  - id: GetDataLakeExceptionSubscription
    intent: Get the exception notification subscription
    question: Where are exception notifications from Security Lake being sent?
  - id: UpdateDataLakeExceptionSubscription
    intent: Change the exception notification subscription
    question: Can I change where Security Lake sends exception notifications?
  - id: DeregisterDataLakeDelegatedAdministrator
    intent: Remove the delegated administrator
    question: How do I take an account off delegated administrator status?
  - id: RegisterDataLakeDelegatedAdministrator
    intent: Designate a delegated administrator
    question: How do I make another account the delegated administrator for Security Lake?
  - id: ListDataLakeExceptions
    intent: List Security Lake exceptions
    question: What exceptions has Security Lake found that I need to fix?
  - id: CreateAwsLogSource
    intent: Add a native AWS service as a log source
    question: How do I start collecting logs from a natively supported AWS service?
  phrasing_ops: 20
  slug: amazon-security-lake-data-lakes-api
- baseURL: https://securitylake.{region}.amazonaws.com
  baseurl_source: declared
  description: AWS and custom log source management
  name: Amazon Security Lake Log Sources API
  phrasing_intents:
  - id: CreateAwsLogSource
    intent: Add a native AWS service as a log source
    question: How do I get Security Lake to collect logs from a native AWS service like S3 or CloudTrail?
  - id: CreateCustomLogSource
    intent: Add a third-party custom log source
    question: How do I get Security Lake to collect logs from a third-party custom source?
  - id: GetDataLakeSources
    intent: Get a snapshot of enabled accounts and sources
    question: Which accounts have Security Lake enabled in my region right now?
  - id: ListLogSources
    intent: List log sources across accounts and regions
    question: Which log sources are enabled in a particular region?
  phrasing_ops: 4
  slug: amazon-security-lake-log-sources-api
- baseURL: https://securitylake.{region}.amazonaws.com
  baseurl_source: declared
  description: Subscriber management for data access
  name: Amazon Security Lake Subscribers API
  phrasing_intents:
  - id: CreateSubscriber
    intent: Subscribe an account to Security Lake
    question: How do I let another account consume my Security Lake data?
  - id: ListSubscribers
    intent: List Security Lake subscribers
    question: Which accounts subscribe to my Security Lake?
  - id: GetSubscriber
    intent: Get a Security Lake subscriber
    question: What sources does a particular subscriber get?
  - id: UpdateSubscriber
    intent: Change a Security Lake subscriber's sources
    question: Can I stop a subscriber from consuming certain sources?
  - id: DeleteSubscriber
    intent: Remove a Security Lake subscriber
    question: How do I stop an account from consuming my Security Lake data?
  phrasing_ops: 5
  slug: amazon-security-lake-subscribers-api
- baseURL: https://securitylake.{region}.amazonaws.com
  baseurl_source: declared
  description: The Security Lake Notification API from Amazon Security Lake — 1 operation(s) for security lake notification.
  name: Amazon Security Lake Security Lake Notification API
  phrasing_intents:
  - id: CreateSubscriberNotification
    intent: Notify a subscriber of new data
    question: How do I get a subscriber notified when new data arrives in Security Lake?
  - id: DeleteSubscriberNotification
    intent: Delete a subscriber's notification
    question: How do I stop a subscriber from getting notifications?
  - id: UpdateSubscriberNotification
    intent: Update a subscriber's notification
    question: How do I change the SQS queue a subscriber gets notifications on?
  phrasing_ops: 3
  slug: amazon-security-lake-notification-api
- baseURL: https://securitylake.{region}.amazonaws.com
  baseurl_source: declared
  description: The Security Lake Tags API from Amazon Security Lake — 1 operation(s) for security lake tags.
  name: Amazon Security Lake Security Lake Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Security Lake resource
    question: Which tags are attached to my Security Lake subscriber?
  - id: TagResource
    intent: Add or update tags on a Security Lake resource
    question: How do I tag a Security Lake subscriber with a department label?
  - id: UntagResource
    intent: Remove tags from a Security Lake resource
    question: How do I remove a tag key from a Security Lake subscriber?
  phrasing_ops: 3
  slug: amazon-security-lake-tags-api
arazzos:
- description: Resolve a data lake, update its configuration, then delete its configuration object.
  name: Amazon Security Lake Decommission Data Lake
  slug: amazon-security-lake-decommission-data-lake-workflow
- description: Confirm a subscriber exists, then delete it and verify it is removed from the list.
  name: Amazon Security Lake Offboard Subscriber
  slug: amazon-security-lake-offboard-subscriber-workflow
- description: Add a natively supported AWS service as a log source and confirm it is collecting.
  name: Amazon Security Lake Onboard AWS Log Source
  slug: amazon-security-lake-onboard-aws-log-source-workflow
- description: Create a Security Lake data lake, confirm it is listed, and inspect its collecting sources.
  name: Amazon Security Lake Provision Data Lake
  slug: amazon-security-lake-provision-data-lake-workflow
- description: Create a subscriber, confirm its identity and status, and verify it is listed.
  name: Amazon Security Lake Provision Subscriber
  slug: amazon-security-lake-provision-subscriber-workflow
- description: Register a third-party custom log source and confirm it appears in the source list.
  name: Amazon Security Lake Register Custom Source
  slug: amazon-security-lake-register-custom-source-workflow
- description: Find a subscriber by name, confirm it, and update its name and description.
  name: Amazon Security Lake Rename Subscriber
  slug: amazon-security-lake-rename-subscriber-workflow
artifact_total: 74
collections:
- collection_type: postman
  name: Amazon Security Lake API
  slug: postman-amazon-security-lake
- collection_type: open
  name: Amazon Security Lake Data Lakes API
  slug: open-amazon-security-lake-data-lakes-api
- collection_type: open
  name: Amazon Security Lake Data Lakes Log Sources API
  slug: open-amazon-security-lake-log-sources-api
- collection_type: open
  name: Amazon Security Lake Data Lakes Subscribers API
  slug: open-amazon-security-lake-subscribers-api
- collection_type: open
  name: Amazon Security Lake API
  slug: open-amazon-security-lake
common:
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/rules/amazon-security-lake-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-security-lake-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/rules/amazon-security-lake-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-security-lake-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/rules/amazon-security-lake-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-security-lake-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/vocabulary/amazon-security-lake-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-security-lake-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/data-model/amazon-security-lake-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-security-lake-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/conventions/amazon-security-lake-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-security-lake-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/errors/amazon-security-lake-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-security-lake-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/conformance/amazon-security-lake-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-security-lake-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-security-lake/llms/amazon-security-lake-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-security-lake-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-security-lake/well-known/amazon-security-lake-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-security-lake-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-security-lake/well-known/amazon-security-lake-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-security-lake-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-security-lake/well-known/amazon-security-lake-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-security-lake-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-security-lake/hosts/amazon-security-lake-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-security-lake-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-security-lake/vendors/amazon-security-lake-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-security-lake-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-security-lake/packages/amazon-security-lake-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-security-lake-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-security-lake/packages/amazon-security-lake-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-security-lake-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: commercial
  href: https://artifacts.apis.io/amazon-security-lake/plans/amazon-security-lake-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-security-lake-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-security-lake/rate-limits/amazon-security-lake-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-security-lake-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-security-lake/finops/amazon-security-lake-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-security-lake-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/security-lake/
- group: agent
  href: https://artifacts.apis.io/amazon-security-lake/agentic-access/amazon-security-lake-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-security-lake-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-security-lake/security/amazon-security-lake-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-security-lake-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-security-lake/security/amazon-security-lake-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-security-lake-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-security-lake/security/amazon-security-lake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-security-lake-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-security-lake/authentication/amazon-security-lake-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-security-lake-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-security-lake/overview
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/arazzo/amazon-security-lake-decommission-data-lake-workflow.yml
  title: Amazon Security Lake Decommission Data Lake
  type: Arazzo
  url: arazzo/amazon-security-lake-decommission-data-lake-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/arazzo/amazon-security-lake-offboard-subscriber-workflow.yml
  title: Amazon Security Lake Offboard Subscriber
  type: Arazzo
  url: arazzo/amazon-security-lake-offboard-subscriber-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/arazzo/amazon-security-lake-onboard-aws-log-source-workflow.yml
  title: Amazon Security Lake Onboard AWS Log Source
  type: Arazzo
  url: arazzo/amazon-security-lake-onboard-aws-log-source-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/arazzo/amazon-security-lake-provision-data-lake-workflow.yml
  title: Amazon Security Lake Provision Data Lake
  type: Arazzo
  url: arazzo/amazon-security-lake-provision-data-lake-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/arazzo/amazon-security-lake-provision-subscriber-workflow.yml
  title: Amazon Security Lake Provision Subscriber
  type: Arazzo
  url: arazzo/amazon-security-lake-provision-subscriber-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/arazzo/amazon-security-lake-register-custom-source-workflow.yml
  title: Amazon Security Lake Register Custom Source
  type: Arazzo
  url: arazzo/amazon-security-lake-register-custom-source-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/arazzo/amazon-security-lake-rename-subscriber-workflow.yml
  title: Amazon Security Lake Rename Subscriber
  type: Arazzo
  url: arazzo/amazon-security-lake-rename-subscriber-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/security-lake/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/security-lake/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/security-lake/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/security-lake/latest/APIReference/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/securitylake/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/security-lake/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/security-lake/faqs/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/security/tag/amazon-security-lake/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-security-lake
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/rules/amazon-security-lake-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-security-lake-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/vocabulary/amazon-security-lake-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-security-lake-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/json-ld/amazon-security-lake-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-security-lake-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/json-structure/amazon-security-lake-data-lake-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-security-lake-data-lake-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/json-structure/amazon-security-lake-log-source-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-security-lake-log-source-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-security-lake/json-structure/amazon-security-lake-subscriber-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-security-lake-subscriber-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-security-lake/examples/amazon-security-lake-data-lake-example.json
  title: ''
  type: Examples
  url: examples/amazon-security-lake-data-lake-example.json
- group: build
  href: https://artifacts.apis.io/amazon-security-lake/examples/amazon-security-lake-log-source-example.json
  title: ''
  type: Examples
  url: examples/amazon-security-lake-log-source-example.json
- group: build
  href: https://artifacts.apis.io/amazon-security-lake/examples/amazon-security-lake-subscriber-example.json
  title: ''
  type: Examples
  url: examples/amazon-security-lake-subscriber-example.json
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-security-lake/terms/amazon-security-lake-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-security-lake-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-security-lake/privacy/amazon-security-lake-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-security-lake-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-security-lake/compliance/amazon-security-lake-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-security-lake-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-security-lake/data-license/amazon-security-lake-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-security-lake-data-license.yml
created: '2026-03-16'
description: Amazon Security Lake is a service that automatically centralizes an organization's security data from cloud, on-premises, and custom sources into a purpose-built data lake stored in your own Amazon S3. It manages the data lifecycle to help you optimize storage and supports OCSF (Open Cybersecurity Schema Framework) for normalized security data analysis.
examples:
- key_count: 6
  name: Amazon Security Lake Data Lake Example
  slug: amazon-security-lake-data-lake-example
- key_count: 3
  name: Amazon Security Lake Log Source Example
  slug: amazon-security-lake-log-source-example
- key_count: 9
  name: Amazon Security Lake Subscriber Example
  slug: amazon-security-lake-subscriber-example
features:
- description: Automatically centralizes security data from AWS services, third-party tools, and custom sources into a single data lake.
  name: Automatic Data Centralization
- description: Converts security data to the Open Cybersecurity Schema Framework (OCSF) for standardized analysis across tools.
  name: OCSF Normalization
- description: Stores all security data in Apache Parquet format optimized for analytical query performance.
  name: Apache Parquet Format
- description: Centralizes security data across an entire AWS Organization from all accounts and regions.
  name: Multi-Account Support
- description: Automatically manages storage lifecycle with configurable retention and tiering policies.
  name: Lifecycle Management
- description: Grant third-party SIEMs and analytics tools direct query access to your security data lake.
  name: Subscriber Access
- description: Native connectors for CloudTrail, VPC Flow Logs, Route 53, Security Hub, and EKS audit logs.
  name: Native AWS Integration
- description: Ingest custom and third-party security data sources in OCSF format.
  name: Custom Log Sources
finops:
- has_sources: true
  method: derived
  name: Amazon Security Lake Finops
  primary_unit: gb ingested
  service_category: ''
  slug: amazon-security-lake-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-security-lake.png
integrations:
- description: Native connector for management event and data event logs from CloudTrail.
  name: AWS CloudTrail
- description: Ingest VPC network flow logs for network traffic analysis.
  name: Amazon VPC Flow Logs
- description: Collect DNS query logs for domain analysis and threat detection.
  name: Amazon Route 53
- description: Aggregate Security Hub findings into the security data lake.
  name: AWS Security Hub
- description: Ingest Kubernetes audit logs from Amazon EKS clusters.
  name: Amazon EKS
- description: All security data is stored in S3 buckets within your own AWS account.
  name: Amazon S3
- description: Control fine-grained subscriber access using AWS Lake Formation permissions.
  name: AWS Lake Formation
- description: SIEM subscriber integration for Splunk to query Security Lake data directly.
  name: Splunk
- description: Connect Microsoft Sentinel as a subscriber to consume OCSF-normalized data.
  name: Microsoft Sentinel
- description: Ingest CrowdStrike endpoint detection findings as a custom log source.
  name: CrowdStrike
json_schemas:
- name: CreateSubscriberNotificationRequest
  property_count: 2
  slug: amazon-security-lake-create-subscriber-notification-request
- name: CreateSubscriberNotificationResponse
  property_count: 1
  slug: amazon-security-lake-create-subscriber-notification-response
- name: DataLake
  property_count: 6
  slug: amazon-security-lake-data-lake
- name: DeleteSubscriberNotificationRequest
  property_count: 1
  slug: amazon-security-lake-delete-subscriber-notification-request
- name: DeleteSubscriberNotificationResponse
  property_count: 0
  slug: amazon-security-lake-delete-subscriber-notification-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-security-lake-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-security-lake-list-tags-for-resource-response
- name: LogSource
  property_count: 3
  slug: amazon-security-lake-log-source
- name: Subscriber
  property_count: 9
  slug: amazon-security-lake-subscriber
- name: TagResourceRequest
  property_count: 2
  slug: amazon-security-lake-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-security-lake-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-security-lake-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-security-lake-untag-resource-response
- name: UpdateSubscriberNotificationRequest
  property_count: 2
  slug: amazon-security-lake-update-subscriber-notification-request
- name: UpdateSubscriberNotificationResponse
  property_count: 1
  slug: amazon-security-lake-update-subscriber-notification-response
json_structures:
- name: Amazon Security Lake Data Lake Structure
  property_count: 6
  slug: amazon-security-lake-data-lake-structure
- name: Amazon Security Lake Log Source Structure
  property_count: 3
  slug: amazon-security-lake-log-source-structure
- name: Amazon Security Lake Subscriber Structure
  property_count: 9
  slug: amazon-security-lake-subscriber-structure
jsonld:
- class_count: 3
  name: Amazon Security Lake Context
  property_count: 18
  slug: amazon-security-lake-context
layout: provider
modified: '2026-11-11'
name: Amazon Security Lake
nav: Providers
network: true
overview: 'Amazon Security Lake is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Data Lakes API, Log Sources API, Subscribers API, and 2 more. Tagged areas include Amazon Web Services, Data Lake, Security, SIEM, and Threat Detection.


  The Amazon Security Lake catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Security Lake''s developer surface includes signup flow, authentication, developer portal, getting-started guide, documentation, API reference, developer console, and 61 more developer resources.'
plans:
- name: Amazon Security Lake Plans Pricing
  plan_count: 4
  slug: amazon-security-lake-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Amazon Security Lake Rate Limits
  slug: amazon-security-lake-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Security Lake — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-security-lake-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon Security Lake API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: amazon-security-lake-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Amazon Security Lake API Rules
  rule_count: 27
  severity_counts:
    error: 8
    hint: 0
    info: 4
    warn: 15
  slug: amazon-security-lake-spectral-rules
score:
  band: exemplar
  composite: 75.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 72.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.71
  coverage:
    artifact_dirs: 43
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 84.7
    developer_ergonomics: 70.9
    discoverability: 91.1
    operational_transparency: 35.7
  previous_composite: 75.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-security-lake/amazon-security-lake-2026-06-20T171817.png
security:
- kind: authentication
  name: Amazon Security Lake Authentication
  slug: amazon-security-lake-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Security Lake Domain Security
  slug: amazon-security-lake-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Security Lake Vulnerability Disclosure
  slug: amazon-security-lake-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Security Lake Trust Center
  slug: amazon-security-lake-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-security-lake
tags:
- Amazon Web Services
- Data Lake
- Security
- SIEM
- Threat Detection
use_cases:
- description: Aggregate all security data from across a multi-account AWS environment into one queryable data lake.
  name: Security Data Centralization
- description: Provide SIEM platforms like Splunk, Sumo Logic, and Microsoft Sentinel direct access to normalized security data.
  name: SIEM Integration
- description: Enable security analysts to query normalized OCSF data for threat hunting and forensic investigation.
  name: Threat Hunting
- description: Retain security logs in a cost-optimized data lake for compliance audit requirements.
  name: Compliance Data Retention
- description: Run advanced analytics and ML models against normalized security data for anomaly detection.
  name: Security Analytics
- description: Centralize security data from on-premises and other cloud providers alongside AWS security data.
  name: Multi-Cloud Security Data
website: https://aws.amazon.com/security-lake/
---
