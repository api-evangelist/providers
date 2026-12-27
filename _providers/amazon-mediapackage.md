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
  band: agent-ready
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 2
  name: Amazon MediaPackage Agentic Access
  operation_count: 60
  slug: amazon-mediapackage-agentic-access
  summary_line: 60 operations · 37 acting · 2 human-in-the-loop
api_count: 10
apis:
- baseURL: http://mediapackage.{region}.amazonaws.com
  baseurl_source: declared
  description: The Channels API from Amazon MediaPackage — 5 operation(s) for channels.
  name: Amazon MediaPackage Channels API
  phrasing_intents:
  - id: CreateChannel
    intent: Create a VOD channel
    question: How do I create a new MediaPackage VOD channel?
  - id: ListChannels
    intent: List MediaPackage VOD channels
    question: Which MediaPackage VOD channels do I have?
  - id: DeleteChannel
    intent: Delete a VOD channel
    question: How do I delete a MediaPackage VOD channel?
  - id: DescribeChannel
    intent: Get a VOD channel's details
    question: What are the settings of a particular VOD channel?
  - id: UpdateChannel
    intent: Update a VOD channel
    question: Can I change the description of an existing VOD channel?
  - id: CreateChannel
    intent: Create a MediaPackage channel
    question: How do I create a channel to receive live content?
  - id: ListChannels
    intent: List channels in a channel group
    question: Which channels belong to a specific channel group?
  - id: GetChannel
    intent: Get a channel in a channel group
    question: What are the settings of a channel inside a channel group?
  phrasing_ops: 14
  slug: amazon-mediapackage-channels-api
- baseURL: http://mediapackage.{region}.amazonaws.com
  baseurl_source: declared
  description: The Harvest Jobs API from Amazon MediaPackage — 2 operation(s) for harvest jobs.
  name: Amazon MediaPackage Harvest Jobs API
  phrasing_intents:
  - id: CreateHarvestJob
    intent: Create a harvest job
    question: How do I export content from an origin endpoint to S3?
  - id: ListHarvestJobs
    intent: List live event harvest jobs
    question: Which live event harvest jobs have finished?
  - id: DescribeHarvestJob
    intent: Get a harvest job's details
    question: What is the status of a harvest job I created?
  - id: CreateHarvestJob
    intent: Harvest a channel group's content to S3
    question: How do I export all manifests of a channel group to an S3 bucket?
  - id: GetHarvestJob
    intent: Get a harvest job by name
    question: What are the details of a harvest job I named?
  - id: CancelHarvestJob
    intent: Cancel a harvest job
    question: How do I stop a harvest job that is in progress?
  - id: ListHarvestJobs
    intent: List harvest jobs for a channel group
    question: Which harvest jobs exist for a channel group?
  phrasing_ops: 7
  slug: amazon-mediapackage-harvest-jobs-api
- baseURL: http://mediapackage.{region}.amazonaws.com
  baseurl_source: declared
  description: The Origin Endpoints API from Amazon MediaPackage — 2 operation(s) for origin endpoints.
  name: Amazon MediaPackage Origin Endpoints API
  phrasing_intents:
  - id: CreateOriginEndpoint
    intent: Create an origin endpoint
    question: How do I create an origin endpoint for my channel?
  - id: ListOriginEndpoints
    intent: List origin endpoints
    question: Which origin endpoints exist in my MediaPackage channel?
  - id: DeleteOriginEndpoint
    intent: Delete an origin endpoint
    question: How do I stop an origin endpoint from serving content?
  - id: DescribeOriginEndpoint
    intent: Get an origin endpoint
    question: What packaging settings does an origin endpoint use?
  - id: UpdateOriginEndpoint
    intent: Update an origin endpoint
    question: Can I change the manifest name of an existing origin endpoint?
  - id: CreateOriginEndpoint
    intent: Create an endpoint on a channel
    question: How do I create an origin endpoint attached to a channel?
  - id: ListOriginEndpoints
    intent: List a channel's origin endpoints
    question: Which origin endpoints are configured for a channel?
  - id: GetOriginEndpoint
    intent: Get a channel endpoint's playback URL
    question: What playback URL does a channel's origin endpoint use?
  phrasing_ops: 10
  slug: amazon-mediapackage-origin-endpoints-api
- baseURL: http://mediapackage.{region}.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon MediaPackage — 2 operation(s) for tags.
  name: Amazon MediaPackage Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a MediaPackage resource
    question: Which tags are attached to a MediaPackage channel or endpoint?
  - id: TagResource
    intent: Tag a MediaPackage resource
    question: How do I tag a MediaPackage channel or endpoint?
  - id: UntagResource
    intent: Remove tags from a MediaPackage resource
    question: How do I remove a tag from a MediaPackage channel or endpoint?
  phrasing_ops: 3
  slug: amazon-mediapackage-tags-api
- baseURL: http://mediapackage.{region}.amazonaws.com
  baseurl_source: declared
  description: The Mediapackage Assets API from Amazon MediaPackage — 2 operation(s) for mediapackage assets.
  name: Amazon MediaPackage Mediapackage Assets API
  phrasing_intents:
  - id: CreateAsset
    intent: Create a VOD asset from an S3 source
    question: How do I add a video asset to MediaPackage from an S3 object?
  - id: ListAssets
    intent: List VOD assets in a packaging group
    question: Which VOD assets are in my MediaPackage packaging group?
  - id: DeleteAsset
    intent: Delete a VOD asset
    question: How do I remove a VOD asset I no longer need?
  - id: DescribeAsset
    intent: Get a VOD asset's details
    question: What are the details of a VOD asset?
  phrasing_ops: 4
  slug: amazon-mediapackage-assets-api
- baseURL: http://mediapackage.{region}.amazonaws.com
  baseurl_source: declared
  description: The Mediapackage Channelgroup API from Amazon MediaPackage — 2 operation(s) for mediapackage channelgroup.
  name: Amazon MediaPackage Mediapackage Channelgroup API
  phrasing_intents:
  - id: CreateChannelGroup
    intent: Create a channel group
    question: How do I group channels and origin endpoints under one DNS?
  - id: ListChannelGroups
    intent: List channel groups
    question: Which channel groups have I configured in MediaPackage?
  - id: GetChannelGroup
    intent: Get a channel group
    question: What channels and origin endpoints are in a channel group?
  - id: UpdateChannelGroup
    intent: Update a channel group's description
    question: Can I change the description of a channel group?
  - id: DeleteChannelGroup
    intent: Delete a channel group
    question: How do I delete a channel group?
  phrasing_ops: 5
  slug: amazon-mediapackage-channelgroup-api
- baseURL: http://mediapackage.{region}.amazonaws.com
  baseurl_source: declared
  description: The Mediapackage Operations API from Amazon MediaPackage — 2 operation(s) for mediapackage operations.
  name: Amazon MediaPackage Mediapackage Operations API
  phrasing_intents:
  - id: ResetChannelState
    intent: Reset a channel's ingest state
    question: How do I clear encoder errors by resetting a MediaPackage channel?
  - id: ResetOriginEndpointState
    intent: Reset an origin endpoint's packaging state
    question: How do I fix packaging issues on an origin endpoint?
  phrasing_ops: 2
  slug: amazon-mediapackage-operations-api
- baseURL: http://mediapackage.{region}.amazonaws.com
  baseurl_source: declared
  description: The Mediapackage Packaging Configurations API from Amazon MediaPackage — 2 operation(s) for mediapackage packaging configurations.
  name: Amazon MediaPackage Mediapackage Packaging Configurations API
  phrasing_intents:
  - id: CreatePackagingConfiguration
    intent: Create a VOD packaging configuration
    question: How do I package a VOD asset for delivery with MediaPackage?
  - id: ListPackagingConfigurations
    intent: List VOD packaging configurations
    question: Which VOD packaging configurations exist in my MediaPackage account?
  - id: DeletePackagingConfiguration
    intent: Delete a VOD packaging configuration
    question: How do I remove a VOD packaging configuration I no longer use?
  - id: DescribePackagingConfiguration
    intent: Get a VOD packaging configuration
    question: What does a specific VOD packaging configuration contain?
  phrasing_ops: 4
  slug: amazon-mediapackage-packaging-configurations-api
- baseURL: http://mediapackage.{region}.amazonaws.com
  baseurl_source: declared
  description: The Mediapackage Packaging Groups API from Amazon MediaPackage — 2 operation(s) for mediapackage packaging groups.
  name: Amazon MediaPackage Mediapackage Packaging Groups API
  phrasing_intents:
  - id: CreatePackagingGroup
    intent: Create a VOD packaging group
    question: How do I create a packaging group for VOD content?
  - id: ListPackagingGroups
    intent: List VOD packaging groups
    question: Which VOD packaging groups exist in my MediaPackage account?
  - id: DeletePackagingGroup
    intent: Delete a VOD packaging group
    question: How do I delete a packaging group I no longer use?
  - id: DescribePackagingGroup
    intent: Describe a VOD packaging group
    question: What are the settings of one packaging group?
  - id: UpdatePackagingGroup
    intent: Update a VOD packaging group
    question: Can I change the authorization settings of an existing packaging group?
  phrasing_ops: 5
  slug: amazon-mediapackage-packaging-groups-api
- baseURL: http://mediapackage.{region}.amazonaws.com
  baseurl_source: declared
  description: The Mediapackage Policy API from Amazon MediaPackage — 2 operation(s) for mediapackage policy.
  name: Amazon MediaPackage Mediapackage Policy API
  phrasing_intents:
  - id: PutChannelPolicy
    intent: Attach an IAM policy to a channel
    question: How do I restrict who can access a MediaPackage channel?
  - id: GetChannelPolicy
    intent: Get a channel's IAM policy
    question: What IAM policy is attached to a MediaPackage channel?
  - id: DeleteChannelPolicy
    intent: Remove a channel's IAM policy
    question: How do I remove the policy from a MediaPackage channel?
  - id: PutOriginEndpointPolicy
    intent: Attach an IAM policy to an origin endpoint
    question: How do I restrict who can access a MediaPackage origin endpoint?
  - id: GetOriginEndpointPolicy
    intent: Get an origin endpoint's IAM policy
    question: What policy controls access to a MediaPackage origin endpoint?
  - id: DeleteOriginEndpointPolicy
    intent: Remove an origin endpoint's IAM policy
    question: How do I remove the policy from a MediaPackage origin endpoint?
  phrasing_ops: 6
  slug: amazon-mediapackage-policy-api
artifact_total: 328
collections:
- collection_type: postman
  name: AWS Elemental MediaPackage Channels API
  slug: postman-amazon-mediapackage-channels-api
- collection_type: postman
  name: AWS Elemental MediaPackage Channels Harvest Jobs API
  slug: postman-amazon-mediapackage-harvest-jobs-api
- collection_type: postman
  name: AWS Elemental MediaPackage Channels Origin Endpoints API
  slug: postman-amazon-mediapackage-origin-endpoints-api
- collection_type: postman
  name: AWS Elemental MediaPackage Channels Tags API
  slug: postman-amazon-mediapackage-tags-api
- collection_type: open
  name: AWS Elemental MediaPackage Channels API
  slug: open-amazon-mediapackage-channels-api
- collection_type: open
  name: AWS Elemental MediaPackage Channels Harvest Jobs API
  slug: open-amazon-mediapackage-harvest-jobs-api
- collection_type: open
  name: AWS Elemental MediaPackage Channels Origin Endpoints API
  slug: open-amazon-mediapackage-origin-endpoints-api
- collection_type: open
  name: AWS Elemental MediaPackage Channels Tags API
  slug: open-amazon-mediapackage-tags-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/conventions/amazon-mediapackage-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-mediapackage-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/conventions/amazon-mediapackage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-mediapackage-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/lifecycle/amazon-mediapackage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-mediapackage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/rules/amazon-mediapackage-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mediapackage-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/rules/amazon-mediapackage-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mediapackage-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/rules/amazon-mediapackage-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mediapackage-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/json-ld/amazon-mediapackage-mediapackage-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-mediapackage-mediapackage-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/json-ld/amazon-mediapackage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-mediapackage-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/vocabulary/amazon-mediapackage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-mediapackage-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/data-model/amazon-mediapackage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-mediapackage-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/errors/amazon-mediapackage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-mediapackage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/conformance/amazon-mediapackage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-mediapackage-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-mediapackage/llms/amazon-mediapackage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-mediapackage-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-mediapackage/well-known/amazon-mediapackage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-mediapackage-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-mediapackage/well-known/amazon-mediapackage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-mediapackage-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-mediapackage/hosts/amazon-mediapackage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-mediapackage-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-mediapackage/vendors/amazon-mediapackage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-mediapackage-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-mediapackage/packages/amazon-mediapackage-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-mediapackage-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-mediapackage/packages/amazon-mediapackage-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-mediapackage-packages.yml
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
- group: operate
  title: ''
  type: ChangeLog
  url: https://aws.amazon.com/about-aws/whats-new/media-services/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-mediapackage/plans/amazon-mediapackage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-mediapackage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-mediapackage/rate-limits/amazon-mediapackage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-mediapackage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-mediapackage/finops/amazon-mediapackage-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-mediapackage-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/mediapackage/
- group: other
  href: https://artifacts.apis.io/amazon-mediapackage/capabilities/amazon-mediapackage-capability-edges.yml
  title: Amazon MediaPackage Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-mediapackage-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-mediapackage/overview
- group: agent
  href: https://artifacts.apis.io/amazon-mediapackage/agentic-access/amazon-mediapackage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-mediapackage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mediapackage/security/amazon-mediapackage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-mediapackage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mediapackage/security/amazon-mediapackage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-mediapackage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mediapackage/security/amazon-mediapackage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-mediapackage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mediapackage/authentication/amazon-mediapackage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-mediapackage-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/mediapackage/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/mediapackage/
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
  url: https://aws.amazon.com/blogs/media/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/mediapackage/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/rules/amazon-mediapackage-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-mediapackage-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediapackage/vocabulary/amazon-mediapackage-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-mediapackage-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-mediapackage/terms/amazon-mediapackage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-mediapackage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-mediapackage/privacy/amazon-mediapackage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-mediapackage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-mediapackage/eligibility/amazon-mediapackage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-mediapackage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-mediapackage/ai-preferences/amazon-mediapackage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-mediapackage-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-mediapackage/data-license/amazon-mediapackage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-mediapackage-data-license.yml
created: '2026-03-16'
description: AWS Elemental MediaPackage is a video origination and just-in-time packaging service that reliably prepares and protects video for delivery over the internet, creating multiple output formats from a single video input.
examples:
- key_count: 0
  name: Mediapackage Api Ad Markers Example
  slug: mediapackage-api-ad-markers-example
- key_count: 0
  name: Mediapackage Api Ad Triggers Example
  slug: mediapackage-api-ad-triggers-example
- key_count: 0
  name: Mediapackage Api Ads On Delivery Restrictions Example
  slug: mediapackage-api-ads-on-delivery-restrictions-example
- key_count: 2
  name: Mediapackage Api Authorization Example
  slug: mediapackage-api-authorization-example
- key_count: 8
  name: Mediapackage Api Channel Example
  slug: mediapackage-api-channel-example
- key_count: 4
  name: Mediapackage Api Cmaf Encryption Example
  slug: mediapackage-api-cmaf-encryption-example
- key_count: 0
  name: Mediapackage Api Cmaf Encryption Method Example
  slug: mediapackage-api-cmaf-encryption-method-example
- key_count: 5
  name: Mediapackage Api Cmaf Package Create Or Update Parameters Example
  slug: mediapackage-api-cmaf-package-create-or-update-parameters-example
- key_count: 5
  name: Mediapackage Api Cmaf Package Example
  slug: mediapackage-api-cmaf-package-example
- key_count: 2
  name: Mediapackage Api Configure Logs Request Example
  slug: mediapackage-api-configure-logs-request-example
- key_count: 8
  name: Mediapackage Api Configure Logs Response Example
  slug: mediapackage-api-configure-logs-response-example
- key_count: 3
  name: Mediapackage Api Create Channel Request Example
  slug: mediapackage-api-create-channel-request-example
- key_count: 8
  name: Mediapackage Api Create Channel Response Example
  slug: mediapackage-api-create-channel-response-example
- key_count: 5
  name: Mediapackage Api Create Harvest Job Request Example
  slug: mediapackage-api-create-harvest-job-request-example
- key_count: 9
  name: Mediapackage Api Create Harvest Job Response Example
  slug: mediapackage-api-create-harvest-job-response-example
- key_count: 14
  name: Mediapackage Api Create Origin Endpoint Request Example
  slug: mediapackage-api-create-origin-endpoint-request-example
- key_count: 17
  name: Mediapackage Api Create Origin Endpoint Response Example
  slug: mediapackage-api-create-origin-endpoint-response-example
- key_count: 2
  name: Mediapackage Api Dash Encryption Example
  slug: mediapackage-api-dash-encryption-example
- key_count: 16
  name: Mediapackage Api Dash Package Example
  slug: mediapackage-api-dash-package-example
- key_count: 0
  name: Mediapackage Api Delete Channel Request Example
  slug: mediapackage-api-delete-channel-request-example
- key_count: 0
  name: Mediapackage Api Delete Channel Response Example
  slug: mediapackage-api-delete-channel-response-example
- key_count: 0
  name: Mediapackage Api Delete Origin Endpoint Request Example
  slug: mediapackage-api-delete-origin-endpoint-request-example
- key_count: 0
  name: Mediapackage Api Delete Origin Endpoint Response Example
  slug: mediapackage-api-delete-origin-endpoint-response-example
- key_count: 0
  name: Mediapackage Api Describe Channel Request Example
  slug: mediapackage-api-describe-channel-request-example
- key_count: 8
  name: Mediapackage Api Describe Channel Response Example
  slug: mediapackage-api-describe-channel-response-example
- key_count: 0
  name: Mediapackage Api Describe Harvest Job Request Example
  slug: mediapackage-api-describe-harvest-job-request-example
- key_count: 9
  name: Mediapackage Api Describe Harvest Job Response Example
  slug: mediapackage-api-describe-harvest-job-response-example
- key_count: 0
  name: Mediapackage Api Describe Origin Endpoint Request Example
  slug: mediapackage-api-describe-origin-endpoint-request-example
- key_count: 17
  name: Mediapackage Api Describe Origin Endpoint Response Example
  slug: mediapackage-api-describe-origin-endpoint-response-example
- key_count: 1
  name: Mediapackage Api Egress Access Logs Example
  slug: mediapackage-api-egress-access-logs-example
- key_count: 2
  name: Mediapackage Api Encryption Contract Configuration Example
  slug: mediapackage-api-encryption-contract-configuration-example
- key_count: 0
  name: Mediapackage Api Encryption Method Example
  slug: mediapackage-api-encryption-method-example
- key_count: 9
  name: Mediapackage Api Harvest Job Example
  slug: mediapackage-api-harvest-job-example
- key_count: 5
  name: Mediapackage Api Hls Encryption Example
  slug: mediapackage-api-hls-encryption-example
- key_count: 1
  name: Mediapackage Api Hls Ingest Example
  slug: mediapackage-api-hls-ingest-example
- key_count: 9
  name: Mediapackage Api Hls Manifest Create Or Update Parameters Example
  slug: mediapackage-api-hls-manifest-create-or-update-parameters-example
- key_count: 10
  name: Mediapackage Api Hls Manifest Example
  slug: mediapackage-api-hls-manifest-example
- key_count: 12
  name: Mediapackage Api Hls Package Example
  slug: mediapackage-api-hls-package-example
- key_count: 4
  name: Mediapackage Api Ingest Endpoint Example
  slug: mediapackage-api-ingest-endpoint-example
- key_count: 1
  name: Mediapackage Api Ingress Access Logs Example
  slug: mediapackage-api-ingress-access-logs-example
- key_count: 0
  name: Mediapackage Api List Channels Request Example
  slug: mediapackage-api-list-channels-request-example
- key_count: 2
  name: Mediapackage Api List Channels Response Example
  slug: mediapackage-api-list-channels-response-example
- key_count: 0
  name: Mediapackage Api List Harvest Jobs Request Example
  slug: mediapackage-api-list-harvest-jobs-request-example
- key_count: 2
  name: Mediapackage Api List Harvest Jobs Response Example
  slug: mediapackage-api-list-harvest-jobs-response-example
- key_count: 0
  name: Mediapackage Api List Origin Endpoints Request Example
  slug: mediapackage-api-list-origin-endpoints-request-example
- key_count: 2
  name: Mediapackage Api List Origin Endpoints Response Example
  slug: mediapackage-api-list-origin-endpoints-response-example
- key_count: 0
  name: Mediapackage Api List Tags For Resource Request Example
  slug: mediapackage-api-list-tags-for-resource-request-example
- key_count: 1
  name: Mediapackage Api List Tags For Resource Response Example
  slug: mediapackage-api-list-tags-for-resource-response-example
- key_count: 0
  name: Mediapackage Api Manifest Layout Example
  slug: mediapackage-api-manifest-layout-example
- key_count: 0
  name: Mediapackage Api Max Results Example
  slug: mediapackage-api-max-results-example
- key_count: 1
  name: Mediapackage Api Mss Encryption Example
  slug: mediapackage-api-mss-encryption-example
- key_count: 4
  name: Mediapackage Api Mss Package Example
  slug: mediapackage-api-mss-package-example
- key_count: 17
  name: Mediapackage Api Origin Endpoint Example
  slug: mediapackage-api-origin-endpoint-example
- key_count: 0
  name: Mediapackage Api Origination Example
  slug: mediapackage-api-origination-example
- key_count: 0
  name: Mediapackage Api Playlist Type Example
  slug: mediapackage-api-playlist-type-example
- key_count: 0
  name: Mediapackage Api Preset Speke20 Audio Example
  slug: mediapackage-api-preset-speke20-audio-example
- key_count: 0
  name: Mediapackage Api Preset Speke20 Video Example
  slug: mediapackage-api-preset-speke20-video-example
- key_count: 0
  name: Mediapackage Api Profile Example
  slug: mediapackage-api-profile-example
- key_count: 0
  name: Mediapackage Api Rotate Channel Credentials Request Example
  slug: mediapackage-api-rotate-channel-credentials-request-example
- key_count: 8
  name: Mediapackage Api Rotate Channel Credentials Response Example
  slug: mediapackage-api-rotate-channel-credentials-response-example
- key_count: 0
  name: Mediapackage Api Rotate Ingest Endpoint Credentials Request Example
  slug: mediapackage-api-rotate-ingest-endpoint-credentials-request-example
- key_count: 8
  name: Mediapackage Api Rotate Ingest Endpoint Credentials Response Example
  slug: mediapackage-api-rotate-ingest-endpoint-credentials-response-example
- key_count: 3
  name: Mediapackage Api S3 Destination Example
  slug: mediapackage-api-s3-destination-example
- key_count: 0
  name: Mediapackage Api Segment Template Format Example
  slug: mediapackage-api-segment-template-format-example
- key_count: 6
  name: Mediapackage Api Speke Key Provider Example
  slug: mediapackage-api-speke-key-provider-example
- key_count: 0
  name: Mediapackage Api Status Example
  slug: mediapackage-api-status-example
- key_count: 0
  name: Mediapackage Api Stream Order Example
  slug: mediapackage-api-stream-order-example
- key_count: 3
  name: Mediapackage Api Stream Selection Example
  slug: mediapackage-api-stream-selection-example
- key_count: 1
  name: Mediapackage Api Tag Resource Request Example
  slug: mediapackage-api-tag-resource-request-example
- key_count: 0
  name: Mediapackage Api Tags Example
  slug: mediapackage-api-tags-example
- key_count: 0
  name: Mediapackage Api Untag Resource Request Example
  slug: mediapackage-api-untag-resource-request-example
- key_count: 1
  name: Mediapackage Api Update Channel Request Example
  slug: mediapackage-api-update-channel-request-example
- key_count: 8
  name: Mediapackage Api Update Channel Response Example
  slug: mediapackage-api-update-channel-response-example
- key_count: 11
  name: Mediapackage Api Update Origin Endpoint Request Example
  slug: mediapackage-api-update-origin-endpoint-request-example
- key_count: 17
  name: Mediapackage Api Update Origin Endpoint Response Example
  slug: mediapackage-api-update-origin-endpoint-response-example
- key_count: 0
  name: Mediapackage Api Utc Timing Example
  slug: mediapackage-api-utc-timing-example
features:
- description: Package live video into HLS, DASH, CMAF, and Microsoft Smooth Streaming formats on demand.
  name: Just-in-Time Packaging
- description: Integrated DRM support with PlayReady, Widevine, FairPlay, and SPEKE standard.
  name: Content Protection
- description: Enable start-over, catch-up TV, and pause live TV with configurable time windows.
  name: Time-Shifted Viewing
- description: Direct integration with CloudFront for scalable content delivery.
  name: CDN Integration
- description: Clip and archive live stream segments to S3 for VOD asset creation.
  name: Harvest Jobs
finops:
- has_sources: true
  method: derived
  name: Amazon MediaPackage Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-mediapackage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-mediapackage.png
integrations:
- description: Receive live encoded streams from MediaLive for packaging.
  name: AWS Elemental MediaLive
- description: Distribute packaged content globally via CloudFront CDN.
  name: Amazon CloudFront
- description: Store harvested clips and VOD assets in S3.
  name: Amazon S3
- description: Manage DRM encryption keys with AWS KMS integration.
  name: AWS Key Management Service
json_schemas:
- name: ConfigureLogsResponse
  property_count: 8
  slug: amazon-mediapackage-configure-logs-response
- name: CreateAssetRequest
  property_count: 6
  slug: amazon-mediapackage-create-asset-request
- name: CreateAssetResponse
  property_count: 9
  slug: amazon-mediapackage-create-asset-response
- name: CreateChannelGroupRequest
  property_count: 4
  slug: amazon-mediapackage-create-channel-group-request
- name: CreateChannelGroupResponse
  property_count: 8
  slug: amazon-mediapackage-create-channel-group-response
- name: CreateHarvestJobResponse
  property_count: 9
  slug: amazon-mediapackage-create-harvest-job-response
- name: CreateOriginEndpointResponse
  property_count: 17
  slug: amazon-mediapackage-create-origin-endpoint-response
- name: CreatePackagingConfigurationRequest
  property_count: 7
  slug: amazon-mediapackage-create-packaging-configuration-request
- name: CreatePackagingConfigurationResponse
  property_count: 9
  slug: amazon-mediapackage-create-packaging-configuration-response
- name: CreatePackagingGroupRequest
  property_count: 4
  slug: amazon-mediapackage-create-packaging-group-request
- name: CreatePackagingGroupResponse
  property_count: 7
  slug: amazon-mediapackage-create-packaging-group-response
- name: DeleteAssetRequest
  property_count: 1
  slug: amazon-mediapackage-delete-asset-request
- name: DeleteOriginEndpointPolicyRequest
  property_count: 3
  slug: amazon-mediapackage-delete-origin-endpoint-policy-request
- name: DeletePackagingConfigurationRequest
  property_count: 1
  slug: amazon-mediapackage-delete-packaging-configuration-request
- name: DescribeAssetResponse
  property_count: 9
  slug: amazon-mediapackage-describe-asset-response
- name: DescribeHarvestJobResponse
  property_count: 9
  slug: amazon-mediapackage-describe-harvest-job-response
- name: DescribePackagingConfigurationResponse
  property_count: 9
  slug: amazon-mediapackage-describe-packaging-configuration-response
- name: DescribePackagingGroupResponse
  property_count: 8
  slug: amazon-mediapackage-describe-packaging-group-response
- name: GetChannelGroupResponse
  property_count: 8
  slug: amazon-mediapackage-get-channel-group-response
- name: GetChannelPolicyResponse
  property_count: 3
  slug: amazon-mediapackage-get-channel-policy-response
- name: GetChannelResponse
  property_count: 16
  slug: amazon-mediapackage-get-channel-response
- name: GetHarvestJobResponse
  property_count: 15
  slug: amazon-mediapackage-get-harvest-job-response
- name: GetOriginEndpointPolicyRequest
  property_count: 3
  slug: amazon-mediapackage-get-origin-endpoint-policy-request
- name: GetOriginEndpointPolicyResponse
  property_count: 5
  slug: amazon-mediapackage-get-origin-endpoint-policy-response
- name: GetOriginEndpointResponse
  property_count: 20
  slug: amazon-mediapackage-get-origin-endpoint-response
- name: ListAssetsRequest
  property_count: 3
  slug: amazon-mediapackage-list-assets-request
- name: ListAssetsResponse
  property_count: 2
  slug: amazon-mediapackage-list-assets-response
- name: ListChannelGroupsResponse
  property_count: 2
  slug: amazon-mediapackage-list-channel-groups-response
- name: ListPackagingConfigurationsRequest
  property_count: 3
  slug: amazon-mediapackage-list-packaging-configurations-request
- name: ListPackagingConfigurationsResponse
  property_count: 2
  slug: amazon-mediapackage-list-packaging-configurations-response
- name: ListPackagingGroupsRequest
  property_count: 2
  slug: amazon-mediapackage-list-packaging-groups-request
- name: ListPackagingGroupsResponse
  property_count: 2
  slug: amazon-mediapackage-list-packaging-groups-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-mediapackage-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-mediapackage-list-tags-for-resource-response
- name: Mediapackagev2CreateChannelRequest
  property_count: 10
  slug: amazon-mediapackage-mediapackagev2-create-channel-request
- name: Mediapackagev2CreateChannelResponse
  property_count: 15
  slug: amazon-mediapackage-mediapackagev2-create-channel-response
- name: Mediapackagev2CreateHarvestJobRequest
  property_count: 10
  slug: amazon-mediapackage-mediapackagev2-create-harvest-job-request
- name: Mediapackagev2CreateHarvestJobResponse
  property_count: 15
  slug: amazon-mediapackage-mediapackagev2-create-harvest-job-response
- name: Mediapackagev2CreateOriginEndpointRequest
  property_count: 16
  slug: amazon-mediapackage-mediapackagev2-create-origin-endpoint-request
- name: Mediapackagev2CreateOriginEndpointResponse
  property_count: 19
  slug: amazon-mediapackage-mediapackagev2-create-origin-endpoint-response
- name: Mediapackagev2ListHarvestJobsRequest
  property_count: 6
  slug: amazon-mediapackage-mediapackagev2-list-harvest-jobs-request
- name: Mediapackagev2UpdateChannelRequest
  property_count: 7
  slug: amazon-mediapackage-mediapackagev2-update-channel-request
- name: Mediapackagev2UpdateChannelResponse
  property_count: 15
  slug: amazon-mediapackage-mediapackagev2-update-channel-response
- name: Mediapackagev2UpdateOriginEndpointRequest
  property_count: 15
  slug: amazon-mediapackage-mediapackagev2-update-origin-endpoint-request
- name: Mediapackagev2UpdateOriginEndpointResponse
  property_count: 19
  slug: amazon-mediapackage-mediapackagev2-update-origin-endpoint-response
- name: PutChannelPolicyRequest
  property_count: 3
  slug: amazon-mediapackage-put-channel-policy-request
- name: PutOriginEndpointPolicyRequest
  property_count: 5
  slug: amazon-mediapackage-put-origin-endpoint-policy-request
- name: ResetChannelStateRequest
  property_count: 2
  slug: amazon-mediapackage-reset-channel-state-request
- name: ResetChannelStateResponse
  property_count: 4
  slug: amazon-mediapackage-reset-channel-state-response
- name: ResetOriginEndpointStateRequest
  property_count: 3
  slug: amazon-mediapackage-reset-origin-endpoint-state-request
- name: ResetOriginEndpointStateResponse
  property_count: 5
  slug: amazon-mediapackage-reset-origin-endpoint-state-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-mediapackage-tag-resource-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-mediapackage-untag-resource-request
- name: UpdateChannelGroupRequest
  property_count: 3
  slug: amazon-mediapackage-update-channel-group-request
- name: UpdateChannelGroupResponse
  property_count: 8
  slug: amazon-mediapackage-update-channel-group-response
- name: UpdatePackagingGroupResponse
  property_count: 8
  slug: amazon-mediapackage-update-packaging-group-response
- name: AdMarkers
  property_count: 0
  slug: mediapackage-api-ad-markers
- name: AdTriggers
  property_count: 0
  slug: mediapackage-api-ad-triggers
- name: AdsOnDeliveryRestrictions
  property_count: 0
  slug: mediapackage-api-ads-on-delivery-restrictions
- name: Authorization
  property_count: 2
  slug: mediapackage-api-authorization
- name: Channel
  property_count: 8
  slug: mediapackage-api-channel
- name: CmafEncryptionMethod
  property_count: 0
  slug: mediapackage-api-cmaf-encryption-method
- name: CmafEncryption
  property_count: 4
  slug: mediapackage-api-cmaf-encryption
- name: CmafPackageCreateOrUpdateParameters
  property_count: 5
  slug: mediapackage-api-cmaf-package-create-or-update-parameters
- name: CmafPackage
  property_count: 5
  slug: mediapackage-api-cmaf-package
- name: ConfigureLogsRequest
  property_count: 2
  slug: mediapackage-api-configure-logs-request
- name: ConfigureLogsResponse
  property_count: 8
  slug: mediapackage-api-configure-logs-response
- name: CreateChannelRequest
  property_count: 3
  slug: mediapackage-api-create-channel-request
- name: CreateChannelResponse
  property_count: 8
  slug: mediapackage-api-create-channel-response
- name: CreateHarvestJobRequest
  property_count: 5
  slug: mediapackage-api-create-harvest-job-request
- name: CreateHarvestJobResponse
  property_count: 9
  slug: mediapackage-api-create-harvest-job-response
- name: CreateOriginEndpointRequest
  property_count: 14
  slug: mediapackage-api-create-origin-endpoint-request
- name: CreateOriginEndpointResponse
  property_count: 17
  slug: mediapackage-api-create-origin-endpoint-response
- name: DashEncryption
  property_count: 2
  slug: mediapackage-api-dash-encryption
- name: DashPackage
  property_count: 16
  slug: mediapackage-api-dash-package
- name: DeleteChannelRequest
  property_count: 0
  slug: mediapackage-api-delete-channel-request
- name: DeleteChannelResponse
  property_count: 0
  slug: mediapackage-api-delete-channel-response
- name: DeleteOriginEndpointRequest
  property_count: 0
  slug: mediapackage-api-delete-origin-endpoint-request
- name: DeleteOriginEndpointResponse
  property_count: 0
  slug: mediapackage-api-delete-origin-endpoint-response
- name: DescribeChannelRequest
  property_count: 0
  slug: mediapackage-api-describe-channel-request
- name: DescribeChannelResponse
  property_count: 8
  slug: mediapackage-api-describe-channel-response
- name: DescribeHarvestJobRequest
  property_count: 0
  slug: mediapackage-api-describe-harvest-job-request
- name: DescribeHarvestJobResponse
  property_count: 9
  slug: mediapackage-api-describe-harvest-job-response
- name: DescribeOriginEndpointRequest
  property_count: 0
  slug: mediapackage-api-describe-origin-endpoint-request
- name: DescribeOriginEndpointResponse
  property_count: 17
  slug: mediapackage-api-describe-origin-endpoint-response
- name: EgressAccessLogs
  property_count: 1
  slug: mediapackage-api-egress-access-logs
- name: EncryptionContractConfiguration
  property_count: 2
  slug: mediapackage-api-encryption-contract-configuration
- name: EncryptionMethod
  property_count: 0
  slug: mediapackage-api-encryption-method
- name: HarvestJob
  property_count: 9
  slug: mediapackage-api-harvest-job
- name: HlsEncryption
  property_count: 5
  slug: mediapackage-api-hls-encryption
- name: HlsIngest
  property_count: 1
  slug: mediapackage-api-hls-ingest
- name: HlsManifestCreateOrUpdateParameters
  property_count: 9
  slug: mediapackage-api-hls-manifest-create-or-update-parameters
- name: HlsManifest
  property_count: 10
  slug: mediapackage-api-hls-manifest
- name: HlsPackage
  property_count: 12
  slug: mediapackage-api-hls-package
- name: IngestEndpoint
  property_count: 4
  slug: mediapackage-api-ingest-endpoint
- name: IngressAccessLogs
  property_count: 1
  slug: mediapackage-api-ingress-access-logs
- name: ListChannelsRequest
  property_count: 0
  slug: mediapackage-api-list-channels-request
- name: ListChannelsResponse
  property_count: 2
  slug: mediapackage-api-list-channels-response
- name: ListHarvestJobsRequest
  property_count: 0
  slug: mediapackage-api-list-harvest-jobs-request
- name: ListHarvestJobsResponse
  property_count: 2
  slug: mediapackage-api-list-harvest-jobs-response
- name: ListOriginEndpointsRequest
  property_count: 0
  slug: mediapackage-api-list-origin-endpoints-request
- name: ListOriginEndpointsResponse
  property_count: 2
  slug: mediapackage-api-list-origin-endpoints-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: mediapackage-api-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: mediapackage-api-list-tags-for-resource-response
- name: ManifestLayout
  property_count: 0
  slug: mediapackage-api-manifest-layout
- name: MaxResults
  property_count: 0
  slug: mediapackage-api-max-results
- name: MssEncryption
  property_count: 1
  slug: mediapackage-api-mss-encryption
- name: MssPackage
  property_count: 4
  slug: mediapackage-api-mss-package
- name: OriginEndpoint
  property_count: 17
  slug: mediapackage-api-origin-endpoint
- name: Origination
  property_count: 0
  slug: mediapackage-api-origination
- name: PlaylistType
  property_count: 0
  slug: mediapackage-api-playlist-type
- name: PresetSpeke20Audio
  property_count: 0
  slug: mediapackage-api-preset-speke20-audio
- name: PresetSpeke20Video
  property_count: 0
  slug: mediapackage-api-preset-speke20-video
- name: Profile
  property_count: 0
  slug: mediapackage-api-profile
- name: RotateChannelCredentialsRequest
  property_count: 0
  slug: mediapackage-api-rotate-channel-credentials-request
- name: RotateChannelCredentialsResponse
  property_count: 8
  slug: mediapackage-api-rotate-channel-credentials-response
- name: RotateIngestEndpointCredentialsRequest
  property_count: 0
  slug: mediapackage-api-rotate-ingest-endpoint-credentials-request
- name: RotateIngestEndpointCredentialsResponse
  property_count: 8
  slug: mediapackage-api-rotate-ingest-endpoint-credentials-response
- name: S3Destination
  property_count: 3
  slug: mediapackage-api-s3-destination
- name: SegmentTemplateFormat
  property_count: 0
  slug: mediapackage-api-segment-template-format
- name: SpekeKeyProvider
  property_count: 6
  slug: mediapackage-api-speke-key-provider
- name: Status
  property_count: 0
  slug: mediapackage-api-status
- name: StreamOrder
  property_count: 0
  slug: mediapackage-api-stream-order
- name: StreamSelection
  property_count: 3
  slug: mediapackage-api-stream-selection
- name: TagResourceRequest
  property_count: 1
  slug: mediapackage-api-tag-resource-request
- name: Tags
  property_count: 0
  slug: mediapackage-api-tags
- name: UntagResourceRequest
  property_count: 0
  slug: mediapackage-api-untag-resource-request
- name: UpdateChannelRequest
  property_count: 1
  slug: mediapackage-api-update-channel-request
- name: UpdateChannelResponse
  property_count: 8
  slug: mediapackage-api-update-channel-response
- name: UpdateOriginEndpointRequest
  property_count: 11
  slug: mediapackage-api-update-origin-endpoint-request
- name: UpdateOriginEndpointResponse
  property_count: 17
  slug: mediapackage-api-update-origin-endpoint-response
- name: UtcTiming
  property_count: 0
  slug: mediapackage-api-utc-timing
json_structures:
- name: Mediapackage Api Ad Markers Structure
  property_count: 0
  slug: mediapackage-api-ad-markers-structure
- name: Mediapackage Api Ad Triggers Structure
  property_count: 0
  slug: mediapackage-api-ad-triggers-structure
- name: Mediapackage Api Ads On Delivery Restrictions Structure
  property_count: 0
  slug: mediapackage-api-ads-on-delivery-restrictions-structure
- name: Mediapackage Api Authorization Structure
  property_count: 2
  slug: mediapackage-api-authorization-structure
- name: Mediapackage Api Channel Structure
  property_count: 8
  slug: mediapackage-api-channel-structure
- name: Mediapackage Api Cmaf Encryption Method Structure
  property_count: 0
  slug: mediapackage-api-cmaf-encryption-method-structure
- name: Mediapackage Api Cmaf Encryption Structure
  property_count: 4
  slug: mediapackage-api-cmaf-encryption-structure
- name: Mediapackage Api Cmaf Package Create Or Update Parameters Structure
  property_count: 5
  slug: mediapackage-api-cmaf-package-create-or-update-parameters-structure
- name: Mediapackage Api Cmaf Package Structure
  property_count: 5
  slug: mediapackage-api-cmaf-package-structure
- name: Mediapackage Api Configure Logs Request Structure
  property_count: 2
  slug: mediapackage-api-configure-logs-request-structure
- name: Mediapackage Api Configure Logs Response Structure
  property_count: 8
  slug: mediapackage-api-configure-logs-response-structure
- name: Mediapackage Api Create Channel Request Structure
  property_count: 3
  slug: mediapackage-api-create-channel-request-structure
- name: Mediapackage Api Create Channel Response Structure
  property_count: 8
  slug: mediapackage-api-create-channel-response-structure
- name: Mediapackage Api Create Harvest Job Request Structure
  property_count: 5
  slug: mediapackage-api-create-harvest-job-request-structure
- name: Mediapackage Api Create Harvest Job Response Structure
  property_count: 9
  slug: mediapackage-api-create-harvest-job-response-structure
- name: Mediapackage Api Create Origin Endpoint Request Structure
  property_count: 14
  slug: mediapackage-api-create-origin-endpoint-request-structure
- name: Mediapackage Api Create Origin Endpoint Response Structure
  property_count: 17
  slug: mediapackage-api-create-origin-endpoint-response-structure
- name: Mediapackage Api Dash Encryption Structure
  property_count: 2
  slug: mediapackage-api-dash-encryption-structure
- name: Mediapackage Api Dash Package Structure
  property_count: 16
  slug: mediapackage-api-dash-package-structure
- name: Mediapackage Api Delete Channel Request Structure
  property_count: 0
  slug: mediapackage-api-delete-channel-request-structure
- name: Mediapackage Api Delete Channel Response Structure
  property_count: 0
  slug: mediapackage-api-delete-channel-response-structure
- name: Mediapackage Api Delete Origin Endpoint Request Structure
  property_count: 0
  slug: mediapackage-api-delete-origin-endpoint-request-structure
- name: Mediapackage Api Delete Origin Endpoint Response Structure
  property_count: 0
  slug: mediapackage-api-delete-origin-endpoint-response-structure
- name: Mediapackage Api Describe Channel Request Structure
  property_count: 0
  slug: mediapackage-api-describe-channel-request-structure
- name: Mediapackage Api Describe Channel Response Structure
  property_count: 8
  slug: mediapackage-api-describe-channel-response-structure
- name: Mediapackage Api Describe Harvest Job Request Structure
  property_count: 0
  slug: mediapackage-api-describe-harvest-job-request-structure
- name: Mediapackage Api Describe Harvest Job Response Structure
  property_count: 9
  slug: mediapackage-api-describe-harvest-job-response-structure
- name: Mediapackage Api Describe Origin Endpoint Request Structure
  property_count: 0
  slug: mediapackage-api-describe-origin-endpoint-request-structure
- name: Mediapackage Api Describe Origin Endpoint Response Structure
  property_count: 17
  slug: mediapackage-api-describe-origin-endpoint-response-structure
- name: Mediapackage Api Egress Access Logs Structure
  property_count: 1
  slug: mediapackage-api-egress-access-logs-structure
- name: Mediapackage Api Encryption Contract Configuration Structure
  property_count: 2
  slug: mediapackage-api-encryption-contract-configuration-structure
- name: Mediapackage Api Encryption Method Structure
  property_count: 0
  slug: mediapackage-api-encryption-method-structure
- name: Mediapackage Api Harvest Job Structure
  property_count: 9
  slug: mediapackage-api-harvest-job-structure
- name: Mediapackage Api Hls Encryption Structure
  property_count: 5
  slug: mediapackage-api-hls-encryption-structure
- name: Mediapackage Api Hls Ingest Structure
  property_count: 1
  slug: mediapackage-api-hls-ingest-structure
- name: Mediapackage Api Hls Manifest Create Or Update Parameters Structure
  property_count: 9
  slug: mediapackage-api-hls-manifest-create-or-update-parameters-structure
- name: Mediapackage Api Hls Manifest Structure
  property_count: 10
  slug: mediapackage-api-hls-manifest-structure
- name: Mediapackage Api Hls Package Structure
  property_count: 12
  slug: mediapackage-api-hls-package-structure
- name: Mediapackage Api Ingest Endpoint Structure
  property_count: 4
  slug: mediapackage-api-ingest-endpoint-structure
- name: Mediapackage Api Ingress Access Logs Structure
  property_count: 1
  slug: mediapackage-api-ingress-access-logs-structure
- name: Mediapackage Api List Channels Request Structure
  property_count: 0
  slug: mediapackage-api-list-channels-request-structure
- name: Mediapackage Api List Channels Response Structure
  property_count: 2
  slug: mediapackage-api-list-channels-response-structure
- name: Mediapackage Api List Harvest Jobs Request Structure
  property_count: 0
  slug: mediapackage-api-list-harvest-jobs-request-structure
- name: Mediapackage Api List Harvest Jobs Response Structure
  property_count: 2
  slug: mediapackage-api-list-harvest-jobs-response-structure
- name: Mediapackage Api List Origin Endpoints Request Structure
  property_count: 0
  slug: mediapackage-api-list-origin-endpoints-request-structure
- name: Mediapackage Api List Origin Endpoints Response Structure
  property_count: 2
  slug: mediapackage-api-list-origin-endpoints-response-structure
- name: Mediapackage Api List Tags For Resource Request Structure
  property_count: 0
  slug: mediapackage-api-list-tags-for-resource-request-structure
- name: Mediapackage Api List Tags For Resource Response Structure
  property_count: 1
  slug: mediapackage-api-list-tags-for-resource-response-structure
- name: Mediapackage Api Manifest Layout Structure
  property_count: 0
  slug: mediapackage-api-manifest-layout-structure
- name: Mediapackage Api Max Results Structure
  property_count: 0
  slug: mediapackage-api-max-results-structure
- name: Mediapackage Api Mss Encryption Structure
  property_count: 1
  slug: mediapackage-api-mss-encryption-structure
- name: Mediapackage Api Mss Package Structure
  property_count: 4
  slug: mediapackage-api-mss-package-structure
- name: Mediapackage Api Origin Endpoint Structure
  property_count: 17
  slug: mediapackage-api-origin-endpoint-structure
- name: Mediapackage Api Origination Structure
  property_count: 0
  slug: mediapackage-api-origination-structure
- name: Mediapackage Api Playlist Type Structure
  property_count: 0
  slug: mediapackage-api-playlist-type-structure
- name: Mediapackage Api Preset Speke20 Audio Structure
  property_count: 0
  slug: mediapackage-api-preset-speke20-audio-structure
- name: Mediapackage Api Preset Speke20 Video Structure
  property_count: 0
  slug: mediapackage-api-preset-speke20-video-structure
- name: Mediapackage Api Profile Structure
  property_count: 0
  slug: mediapackage-api-profile-structure
- name: Mediapackage Api Rotate Channel Credentials Request Structure
  property_count: 0
  slug: mediapackage-api-rotate-channel-credentials-request-structure
- name: Mediapackage Api Rotate Channel Credentials Response Structure
  property_count: 8
  slug: mediapackage-api-rotate-channel-credentials-response-structure
- name: Mediapackage Api Rotate Ingest Endpoint Credentials Request Structure
  property_count: 0
  slug: mediapackage-api-rotate-ingest-endpoint-credentials-request-structure
- name: Mediapackage Api Rotate Ingest Endpoint Credentials Response Structure
  property_count: 8
  slug: mediapackage-api-rotate-ingest-endpoint-credentials-response-structure
- name: Mediapackage Api S3 Destination Structure
  property_count: 3
  slug: mediapackage-api-s3-destination-structure
- name: Mediapackage Api Segment Template Format Structure
  property_count: 0
  slug: mediapackage-api-segment-template-format-structure
- name: Mediapackage Api Speke Key Provider Structure
  property_count: 6
  slug: mediapackage-api-speke-key-provider-structure
- name: Mediapackage Api Status Structure
  property_count: 0
  slug: mediapackage-api-status-structure
- name: Mediapackage Api Stream Order Structure
  property_count: 0
  slug: mediapackage-api-stream-order-structure
- name: Mediapackage Api Stream Selection Structure
  property_count: 3
  slug: mediapackage-api-stream-selection-structure
- name: Mediapackage Api Tag Resource Request Structure
  property_count: 1
  slug: mediapackage-api-tag-resource-request-structure
- name: Mediapackage Api Tags Structure
  property_count: 0
  slug: mediapackage-api-tags-structure
- name: Mediapackage Api Untag Resource Request Structure
  property_count: 0
  slug: mediapackage-api-untag-resource-request-structure
- name: Mediapackage Api Update Channel Request Structure
  property_count: 1
  slug: mediapackage-api-update-channel-request-structure
- name: Mediapackage Api Update Channel Response Structure
  property_count: 8
  slug: mediapackage-api-update-channel-response-structure
- name: Mediapackage Api Update Origin Endpoint Request Structure
  property_count: 11
  slug: mediapackage-api-update-origin-endpoint-request-structure
- name: Mediapackage Api Update Origin Endpoint Response Structure
  property_count: 17
  slug: mediapackage-api-update-origin-endpoint-response-structure
- name: Mediapackage Api Utc Timing Structure
  property_count: 0
  slug: mediapackage-api-utc-timing-structure
jsonld:
- class_count: 120
  name: Amazon Mediapackage Context
  property_count: 134
  slug: amazon-mediapackage-context
- class_count: 79
  name: Amazon Mediapackage Mediapackage Api Context
  property_count: 73
  slug: amazon-mediapackage-mediapackage-api-context
layout: provider
modified: '2026-09-16'
name: Amazon MediaPackage
nav: Providers
network: true
overview: 'Amazon MediaPackage is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Channels API, Harvest Jobs API, Origin Endpoints API, and 7 more. Tagged areas include Amazon Web Services, Broadcasting, Media Processing, and Media.


  The Amazon MediaPackage catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon MediaPackage''s developer surface includes signup flow, changelog, getting-started guide, authentication, developer portal, documentation, support, and 48 more developer resources.'
plans:
- name: Amazon MediaPackage Plans Pricing
  plan_count: 4
  slug: amazon-mediapackage-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Amazon MediaPackage Rate Limits
  slug: amazon-mediapackage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon MediaPackage — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-mediapackage-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon MediaPackage API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 7
  slug: amazon-mediapackage-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon MediaPackage API Rules
  rule_count: 26
  severity_counts:
    error: 9
    hint: 0
    info: 4
    warn: 13
  slug: amazon-mediapackage-spectral-rules
score:
  band: exemplar
  composite: 74.2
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
    base: 71.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.15
  coverage:
    artifact_dirs: 45
    catalog_earned: 82.0
    catalog_earned_first_party: 12.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 84.6
    developer_ergonomics: 64.0
    discoverability: 82.1
    operational_transparency: 50.0
  previous_composite: 74.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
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
screenshot: https://apis.io/screenshots/amazon-mediapackage/amazon-mediapackage-2026-06-20T171746.png
security:
- kind: authentication
  name: Amazon MediaPackage Authentication
  slug: amazon-mediapackage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon MediaPackage Domain Security
  slug: amazon-mediapackage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon MediaPackage Vulnerability Disclosure
  slug: amazon-mediapackage-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon MediaPackage Trust Center
  slug: amazon-mediapackage-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-mediapackage
tags:
- Amazon Web Services
- Broadcasting
- Media Processing
- Media
use_cases:
- description: Package live video for over-the-top delivery to mobile and connected devices.
  name: Live OTT Streaming
- description: Enable catch-up TV and start-over viewing experiences.
  name: Time-Shifted Television
- description: Protect premium content with multiple DRM systems simultaneously.
  name: Multi-DRM Content Protection
- description: Create VOD clips from live streams for highlights and replays.
  name: Live Clipping
website: https://aws.amazon.com/mediapackage/
---
