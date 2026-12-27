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
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: Amazon MediaTailor Agentic Access
  operation_count: 57
  slug: amazon-mediatailor-agentic-access
  summary_line: 57 operations · 32 acting · 1 human-in-the-loop
api_count: 11
apis:
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Channel API from Amazon MediaTailor — 6 operation(s) for channel.
  name: Amazon MediaTailor Channel API
  phrasing_intents:
  - id: CreateChannel
    intent: Create a channel
    question: How do I create a channel that plays programs back-to-back?
  - id: DescribeChannel
    intent: Get a channel's configuration
    question: What outputs and playback mode does a MediaTailor channel use?
  - id: UpdateChannel
    intent: Update a channel's outputs
    question: How do I change the output properties of an existing channel?
  - id: DeleteChannel
    intent: Delete a channel
    question: How do I delete a channel I no longer need?
  - id: GetChannelSchedule
    intent: Get a channel's schedule
    question: What programs are scheduled on a channel over the next hour?
  - id: StartChannel
    intent: Start a channel
    question: How do I start a channel so it begins playing?
  - id: StopChannel
    intent: Stop a channel
    question: How do I stop a channel from playing?
  - id: PutChannelPolicy
    intent: Set a channel's IAM policy
    question: How do I grant a role access to a channel?
  phrasing_ops: 14
  slug: amazon-mediatailor-channel-api
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Channels API from Amazon MediaTailor — 1 operation(s) for channels.
  name: Amazon MediaTailor Channels API
  phrasing_intents:
  - id: CreateChannel
    intent: Create a MediaTailor live channel
    question: How do I create a live channel to deliver linear or looped ads?
  - id: DescribeChannel
    intent: Get a MediaTailor channel
    question: What outputs and settings does a MediaTailor channel have?
  - id: UpdateChannel
    intent: Update a MediaTailor channel
    question: How do I change the outputs of a channel?
  - id: DeleteChannel
    intent: Delete a MediaTailor channel
    question: How do I delete a channel I no longer need?
  - id: ListChannels
    intent: List MediaTailor channels
    question: Which channels are set up in my account?
  phrasing_ops: 5
  slug: amazon-mediatailor-channels-api
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon MediaTailor — 2 operation(s) for tags.
  name: Amazon MediaTailor Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a MediaTailor resource
    question: Which tags are attached to a MediaTailor channel or program?
  - id: TagResource
    intent: Tag a MediaTailor resource
    question: How do I add tags to a MediaTailor channel for cost tracking?
  - id: UntagResource
    intent: Remove tags from a MediaTailor resource
    question: How do I remove a tag from a MediaTailor channel?
  phrasing_ops: 3
  slug: amazon-mediatailor-tags-api
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Alerts API from Amazon MediaTailor — 1 operation(s) for alerts.
  name: Amazon MediaTailor Alerts API
  phrasing_intents:
  - id: ListAlerts
    intent: List alerts on a channel assembly
    question: What alerts are firing on a MediaTailor channel assembly?
  phrasing_ops: 1
  slug: amazon-mediatailor-alerts-api
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Mediatailor Function API from Amazon MediaTailor — 1 operation(s) for mediatailor function.
  name: Amazon MediaTailor Mediatailor Function API
  phrasing_intents:
  - id: PutFunction
    intent: Create or update a MediaTailor function
    question: How do I create a reusable function that runs at ad insertion hooks?
  - id: GetFunction
    intent: Get a MediaTailor function
    question: What is the configuration of a MediaTailor function?
  - id: DeleteFunction
    intent: Delete a MediaTailor function
    question: How do I delete a function I no longer use?
  - id: ListFunctions
    intent: List all MediaTailor functions
    question: Which functions exist in my MediaTailor account?
  phrasing_ops: 4
  slug: amazon-mediatailor-function-api
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Configure Logs API from Amazon MediaTailor — 2 operation(s) for configure logs.
  name: Amazon MediaTailor Configure Logs API
  phrasing_intents:
  - id: ConfigureLogsForPlaybackConfiguration
    intent: Configure where playback session logs are sent
    question: How do I send playback session logs from MediaTailor to CloudWatch Logs?
  - id: ConfigureLogsForChannel
    intent: Configure CloudWatch logs for a channel
    question: How do I turn on CloudWatch logging for a channel?
  phrasing_ops: 2
  slug: amazon-mediatailor-configure-logs-api
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Playback Configuration API from Amazon MediaTailor — 2 operation(s) for playback configuration.
  name: Amazon MediaTailor Playback Configuration API
  phrasing_intents:
  - id: PutPlaybackConfiguration
    intent: Create a playback configuration
    question: How do I set up a playback configuration for ad stitching?
  - id: GetPlaybackConfiguration
    intent: Get a playback configuration
    question: What ad decision server and insertion mode does a playback configuration use?
  - id: DeletePlaybackConfiguration
    intent: Delete a playback configuration
    question: How do I delete a playback configuration I no longer use?
  - id: ListPlaybackConfigurations
    intent: List playback configurations
    question: Which playback configurations exist in my MediaTailor account?
  phrasing_ops: 4
  slug: amazon-mediatailor-playback-configuration-api
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Playback Configurations API from Amazon MediaTailor — 1 operation(s) for playback configurations.
  name: Amazon MediaTailor Playback Configurations API
  phrasing_intents:
  - id: ListPlaybackConfigurations
    intent: List playback configurations
    question: What playback configurations are set up in MediaTailor?
  phrasing_ops: 1
  slug: amazon-mediatailor-playback-configurations-api
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Prefetch Schedule API from Amazon MediaTailor — 2 operation(s) for prefetch schedule.
  name: Amazon MediaTailor Prefetch Schedule API
  phrasing_intents:
  - id: CreatePrefetchSchedule
    intent: Create a prefetch schedule
    question: How do I tell MediaTailor to prefetch ads before an ad break?
  - id: GetPrefetchSchedule
    intent: Get a playback configuration's prefetch schedule
    question: How do I see the prefetch schedule for a playback configuration?
  - id: DeletePrefetchSchedule
    intent: Delete a prefetch schedule
    question: How do I remove an ad prefetch schedule?
  - id: ListPrefetchSchedules
    intent: List prefetch schedules for a playback configuration
    question: Which ad prefetch schedules exist for a playback configuration?
  phrasing_ops: 4
  slug: amazon-mediatailor-prefetch-schedule-api
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Source Location API from Amazon MediaTailor — 5 operation(s) for source location.
  name: Amazon MediaTailor Source Location API
  phrasing_intents:
  - id: CreateSourceLocation
    intent: Create a source location
    question: How do I create a container for sources?
  - id: DescribeSourceLocation
    intent: Get a source location
    question: What HTTP configuration does a source location use?
  - id: UpdateSourceLocation
    intent: Update a source location's HTTP settings
    question: How do I change the HTTP configuration of a source location?
  - id: DeleteSourceLocation
    intent: Delete a source location
    question: How do I remove a source location?
  - id: ListSourceLocations
    intent: List source locations
    question: Which source locations exist in my account?
  - id: CreateLiveSource
    intent: Create a live source
    question: How do I add a live source to a source location?
  - id: DescribeLiveSource
    intent: Get a live source
    question: What HTTP package configurations does a live source use?
  - id: UpdateLiveSource
    intent: Update a live source's HTTP packages
    question: How do I change the HTTP package configurations of a live source?
  phrasing_ops: 15
  slug: amazon-mediatailor-source-location-api
- baseURL: https://api.mediatailor.{region}.amazonaws.com
  baseurl_source: declared
  description: The Source Locations API from Amazon MediaTailor — 1 operation(s) for source locations.
  name: Amazon MediaTailor Source Locations API
  phrasing_intents:
  - id: ListSourceLocations
    intent: List source locations for a channel
    question: Which source locations are defined for my MediaTailor channel?
  phrasing_ops: 1
  slug: amazon-mediatailor-source-locations-api
artifact_total: 574
collections:
- collection_type: postman
  name: AWS MediaTailor Alerts#resourceArn API
  slug: postman-amazon-mediatailor-alerts-resourcearn-api
- collection_type: postman
  name: AWS MediaTailor Alerts#resourceArn Channel API
  slug: postman-amazon-mediatailor-channel-api
- collection_type: postman
  name: AWS MediaTailor Alerts#resourceArn Channels API
  slug: postman-amazon-mediatailor-channels-api
- collection_type: postman
  name: AWS MediaTailor Alerts#resourceArn ConfigureLogs API
  slug: postman-amazon-mediatailor-configurelogs-api
- collection_type: postman
  name: AWS MediaTailor Alerts#resourceArn PlaybackConfiguration API
  slug: postman-amazon-mediatailor-playbackconfiguration-api
- collection_type: postman
  name: AWS MediaTailor Alerts#resourceArn PlaybackConfigurations API
  slug: postman-amazon-mediatailor-playbackconfigurations-api
- collection_type: postman
  name: AWS MediaTailor Alerts#resourceArn PrefetchSchedule API
  slug: postman-amazon-mediatailor-prefetchschedule-api
- collection_type: postman
  name: AWS MediaTailor Alerts#resourceArn SourceLocation API
  slug: postman-amazon-mediatailor-sourcelocation-api
- collection_type: postman
  name: AWS MediaTailor Alerts#resourceArn SourceLocations API
  slug: postman-amazon-mediatailor-sourcelocations-api
- collection_type: postman
  name: AWS MediaTailor Alerts#resourceArn Tags API
  slug: postman-amazon-mediatailor-tags-api
- collection_type: open
  name: AWS MediaTailor Alerts#resourceArn API
  slug: open-amazon-mediatailor-alerts-resourcearn-api
- collection_type: open
  name: AWS MediaTailor Alerts#resourceArn Channel API
  slug: open-amazon-mediatailor-channel-api
- collection_type: open
  name: AWS MediaTailor Alerts#resourceArn Channels API
  slug: open-amazon-mediatailor-channels-api
- collection_type: open
  name: AWS MediaTailor Alerts#resourceArn ConfigureLogs API
  slug: open-amazon-mediatailor-configurelogs-api
- collection_type: open
  name: AWS MediaTailor Alerts#resourceArn PlaybackConfiguration API
  slug: open-amazon-mediatailor-playbackconfiguration-api
- collection_type: open
  name: AWS MediaTailor Alerts#resourceArn PlaybackConfigurations API
  slug: open-amazon-mediatailor-playbackconfigurations-api
- collection_type: open
  name: AWS MediaTailor Alerts#resourceArn PrefetchSchedule API
  slug: open-amazon-mediatailor-prefetchschedule-api
- collection_type: open
  name: AWS MediaTailor Alerts#resourceArn SourceLocation API
  slug: open-amazon-mediatailor-sourcelocation-api
- collection_type: open
  name: AWS MediaTailor Alerts#resourceArn SourceLocations API
  slug: open-amazon-mediatailor-sourcelocations-api
- collection_type: open
  name: AWS MediaTailor Alerts#resourceArn Tags API
  slug: open-amazon-mediatailor-tags-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/rules/amazon-mediatailor-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mediatailor-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/rules/amazon-mediatailor-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mediatailor-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/rules/amazon-mediatailor-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mediatailor-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/json-ld/amazon-mediatailor-mediatailor-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-mediatailor-mediatailor-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/json-ld/amazon-mediatailor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-mediatailor-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/vocabulary/amazon-mediatailor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-mediatailor-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-mediatailor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/data-model/amazon-mediatailor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-mediatailor-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-mediatailor/cli/amazon-mediatailor-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-mediatailor-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-mediatailor/changelog/amazon-mediatailor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-mediatailor-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/conventions/amazon-mediatailor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-mediatailor-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/lifecycle/amazon-mediatailor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-mediatailor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/errors/amazon-mediatailor-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-mediatailor-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/errors/amazon-mediatailor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-mediatailor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/conformance/amazon-mediatailor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-mediatailor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-mediatailor/llms/amazon-mediatailor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-mediatailor-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-mediatailor/mcp/amazon-mediatailor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-mediatailor-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mediatailor/well-known/amazon-mediatailor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-mediatailor-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-mediatailor/well-known/amazon-mediatailor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-mediatailor-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-mediatailor/hosts/amazon-mediatailor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-mediatailor-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-mediatailor/vendors/amazon-mediatailor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-mediatailor-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-mediatailor/packages/amazon-mediatailor-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-mediatailor-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-mediatailor/packages/amazon-mediatailor-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-mediatailor-packages.yml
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
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-mediatailor/plans/amazon-mediatailor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-mediatailor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-mediatailor/rate-limits/amazon-mediatailor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-mediatailor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-mediatailor/finops/amazon-mediatailor-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-mediatailor-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/mediatailor/
- group: other
  href: https://artifacts.apis.io/amazon-mediatailor/capabilities/amazon-mediatailor-capability-edges.yml
  title: Amazon MediaTailor Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-mediatailor-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-mediatailor/overview
- group: agent
  href: https://artifacts.apis.io/amazon-mediatailor/agentic-access/amazon-mediatailor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-mediatailor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mediatailor/security/amazon-mediatailor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-mediatailor-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mediatailor/security/amazon-mediatailor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-mediatailor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mediatailor/security/amazon-mediatailor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-mediatailor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mediatailor/authentication/amazon-mediatailor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-mediatailor-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/mediatailor/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/mediatailor/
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
  url: https://console.aws.amazon.com/mediatailor/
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
  href: https://artifacts.apis.io/amazon-mediatailor/rules/amazon-mediatailor-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-mediatailor-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mediatailor/vocabulary/amazon-mediatailor-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-mediatailor-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-mediatailor/terms/amazon-mediatailor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-mediatailor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-mediatailor/privacy/amazon-mediatailor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-mediatailor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-mediatailor/eligibility/amazon-mediatailor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-mediatailor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-mediatailor/ai-preferences/amazon-mediatailor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-mediatailor-ai-preferences.yml
created: '2026-03-16'
description: AWS Elemental MediaTailor is a channel assembly and personalized ad-insertion service that enables you to monetize your video content with server-side targeted advertising while maintaining broadcast-quality.
examples:
- key_count: 2
  name: Mediatailor Api Access Configuration Example
  slug: mediatailor-api-access-configuration-example
- key_count: 0
  name: Mediatailor Api Access Type Example
  slug: mediatailor-api-access-type-example
- key_count: 5
  name: Mediatailor Api Ad Break Example
  slug: mediatailor-api-ad-break-example
- key_count: 1
  name: Mediatailor Api Ad Marker Passthrough Example
  slug: mediatailor-api-ad-marker-passthrough-example
- key_count: 5
  name: Mediatailor Api Alert Example
  slug: mediatailor-api-alert-example
- key_count: 2
  name: Mediatailor Api Avail Matching Criteria Example
  slug: mediatailor-api-avail-matching-criteria-example
- key_count: 2
  name: Mediatailor Api Avail Suppression Example
  slug: mediatailor-api-avail-suppression-example
- key_count: 2
  name: Mediatailor Api Bumper Example
  slug: mediatailor-api-bumper-example
- key_count: 2
  name: Mediatailor Api Cdn Configuration Example
  slug: mediatailor-api-cdn-configuration-example
- key_count: 11
  name: Mediatailor Api Channel Example
  slug: mediatailor-api-channel-example
- key_count: 0
  name: Mediatailor Api Channel State Example
  slug: mediatailor-api-channel-state-example
- key_count: 1
  name: Mediatailor Api Clip Range Example
  slug: mediatailor-api-clip-range-example
- key_count: 0
  name: Mediatailor Api Configuration Aliases Request Example
  slug: mediatailor-api-configuration-aliases-request-example
- key_count: 0
  name: Mediatailor Api Configuration Aliases Response Example
  slug: mediatailor-api-configuration-aliases-response-example
- key_count: 2
  name: Mediatailor Api Configure Logs For Channel Request Example
  slug: mediatailor-api-configure-logs-for-channel-request-example
- key_count: 2
  name: Mediatailor Api Configure Logs For Channel Response Example
  slug: mediatailor-api-configure-logs-for-channel-response-example
- key_count: 2
  name: Mediatailor Api Configure Logs For Playback Configuration Request Example
  slug: mediatailor-api-configure-logs-for-playback-configuration-request-example
- key_count: 2
  name: Mediatailor Api Configure Logs For Playback Configuration Response Example
  slug: mediatailor-api-configure-logs-for-playback-configuration-response-example
- key_count: 5
  name: Mediatailor Api Create Channel Request Example
  slug: mediatailor-api-create-channel-request-example
- key_count: 10
  name: Mediatailor Api Create Channel Response Example
  slug: mediatailor-api-create-channel-response-example
- key_count: 2
  name: Mediatailor Api Create Live Source Request Example
  slug: mediatailor-api-create-live-source-request-example
- key_count: 7
  name: Mediatailor Api Create Live Source Response Example
  slug: mediatailor-api-create-live-source-response-example
- key_count: 3
  name: Mediatailor Api Create Prefetch Schedule Request Example
  slug: mediatailor-api-create-prefetch-schedule-request-example
- key_count: 6
  name: Mediatailor Api Create Prefetch Schedule Response Example
  slug: mediatailor-api-create-prefetch-schedule-response-example
- key_count: 5
  name: Mediatailor Api Create Program Request Example
  slug: mediatailor-api-create-program-request-example
- key_count: 11
  name: Mediatailor Api Create Program Response Example
  slug: mediatailor-api-create-program-response-example
- key_count: 5
  name: Mediatailor Api Create Source Location Request Example
  slug: mediatailor-api-create-source-location-request-example
- key_count: 9
  name: Mediatailor Api Create Source Location Response Example
  slug: mediatailor-api-create-source-location-response-example
- key_count: 2
  name: Mediatailor Api Create Vod Source Request Example
  slug: mediatailor-api-create-vod-source-request-example
- key_count: 7
  name: Mediatailor Api Create Vod Source Response Example
  slug: mediatailor-api-create-vod-source-response-example
- key_count: 3
  name: Mediatailor Api Dash Configuration Example
  slug: mediatailor-api-dash-configuration-example
- key_count: 2
  name: Mediatailor Api Dash Configuration For Put Example
  slug: mediatailor-api-dash-configuration-for-put-example
- key_count: 4
  name: Mediatailor Api Dash Playlist Settings Example
  slug: mediatailor-api-dash-playlist-settings-example
- key_count: 1
  name: Mediatailor Api Default Segment Delivery Configuration Example
  slug: mediatailor-api-default-segment-delivery-configuration-example
- key_count: 0
  name: Mediatailor Api Delete Channel Policy Request Example
  slug: mediatailor-api-delete-channel-policy-request-example
- key_count: 0
  name: Mediatailor Api Delete Channel Policy Response Example
  slug: mediatailor-api-delete-channel-policy-response-example
- key_count: 0
  name: Mediatailor Api Delete Channel Request Example
  slug: mediatailor-api-delete-channel-request-example
- key_count: 0
  name: Mediatailor Api Delete Channel Response Example
  slug: mediatailor-api-delete-channel-response-example
- key_count: 0
  name: Mediatailor Api Delete Live Source Request Example
  slug: mediatailor-api-delete-live-source-request-example
- key_count: 0
  name: Mediatailor Api Delete Live Source Response Example
  slug: mediatailor-api-delete-live-source-response-example
- key_count: 0
  name: Mediatailor Api Delete Playback Configuration Request Example
  slug: mediatailor-api-delete-playback-configuration-request-example
- key_count: 0
  name: Mediatailor Api Delete Playback Configuration Response Example
  slug: mediatailor-api-delete-playback-configuration-response-example
- key_count: 0
  name: Mediatailor Api Delete Prefetch Schedule Request Example
  slug: mediatailor-api-delete-prefetch-schedule-request-example
- key_count: 0
  name: Mediatailor Api Delete Prefetch Schedule Response Example
  slug: mediatailor-api-delete-prefetch-schedule-response-example
- key_count: 0
  name: Mediatailor Api Delete Program Request Example
  slug: mediatailor-api-delete-program-request-example
- key_count: 0
  name: Mediatailor Api Delete Program Response Example
  slug: mediatailor-api-delete-program-response-example
- key_count: 0
  name: Mediatailor Api Delete Source Location Request Example
  slug: mediatailor-api-delete-source-location-request-example
- key_count: 0
  name: Mediatailor Api Delete Source Location Response Example
  slug: mediatailor-api-delete-source-location-response-example
- key_count: 0
  name: Mediatailor Api Delete Vod Source Request Example
  slug: mediatailor-api-delete-vod-source-request-example
- key_count: 0
  name: Mediatailor Api Delete Vod Source Response Example
  slug: mediatailor-api-delete-vod-source-response-example
- key_count: 0
  name: Mediatailor Api Describe Channel Request Example
  slug: mediatailor-api-describe-channel-request-example
- key_count: 11
  name: Mediatailor Api Describe Channel Response Example
  slug: mediatailor-api-describe-channel-response-example
- key_count: 0
  name: Mediatailor Api Describe Live Source Request Example
  slug: mediatailor-api-describe-live-source-request-example
- key_count: 7
  name: Mediatailor Api Describe Live Source Response Example
  slug: mediatailor-api-describe-live-source-response-example
- key_count: 0
  name: Mediatailor Api Describe Program Request Example
  slug: mediatailor-api-describe-program-request-example
- key_count: 11
  name: Mediatailor Api Describe Program Response Example
  slug: mediatailor-api-describe-program-response-example
- key_count: 0
  name: Mediatailor Api Describe Source Location Request Example
  slug: mediatailor-api-describe-source-location-request-example
- key_count: 9
  name: Mediatailor Api Describe Source Location Response Example
  slug: mediatailor-api-describe-source-location-response-example
- key_count: 0
  name: Mediatailor Api Describe Vod Source Request Example
  slug: mediatailor-api-describe-vod-source-request-example
- key_count: 7
  name: Mediatailor Api Describe Vod Source Response Example
  slug: mediatailor-api-describe-vod-source-response-example
- key_count: 0
  name: Mediatailor Api Get Channel Policy Request Example
  slug: mediatailor-api-get-channel-policy-request-example
- key_count: 1
  name: Mediatailor Api Get Channel Policy Response Example
  slug: mediatailor-api-get-channel-policy-response-example
- key_count: 0
  name: Mediatailor Api Get Channel Schedule Request Example
  slug: mediatailor-api-get-channel-schedule-request-example
- key_count: 2
  name: Mediatailor Api Get Channel Schedule Response Example
  slug: mediatailor-api-get-channel-schedule-response-example
- key_count: 0
  name: Mediatailor Api Get Playback Configuration Request Example
  slug: mediatailor-api-get-playback-configuration-request-example
- key_count: 19
  name: Mediatailor Api Get Playback Configuration Response Example
  slug: mediatailor-api-get-playback-configuration-response-example
- key_count: 0
  name: Mediatailor Api Get Prefetch Schedule Request Example
  slug: mediatailor-api-get-prefetch-schedule-request-example
- key_count: 6
  name: Mediatailor Api Get Prefetch Schedule Response Example
  slug: mediatailor-api-get-prefetch-schedule-response-example
- key_count: 1
  name: Mediatailor Api Hls Configuration Example
  slug: mediatailor-api-hls-configuration-example
- key_count: 1
  name: Mediatailor Api Hls Playlist Settings Example
  slug: mediatailor-api-hls-playlist-settings-example
- key_count: 1
  name: Mediatailor Api Http Configuration Example
  slug: mediatailor-api-http-configuration-example
- key_count: 3
  name: Mediatailor Api Http Package Configuration Example
  slug: mediatailor-api-http-package-configuration-example
- key_count: 0
  name: Mediatailor Api Http Package Configurations Example
  slug: mediatailor-api-http-package-configurations-example
- key_count: 0
  name: Mediatailor Api Integer Example
  slug: mediatailor-api-integer-example
- key_count: 0
  name: Mediatailor Api List Alerts Request Example
  slug: mediatailor-api-list-alerts-request-example
- key_count: 2
  name: Mediatailor Api List Alerts Response Example
  slug: mediatailor-api-list-alerts-response-example
- key_count: 0
  name: Mediatailor Api List Channels Request Example
  slug: mediatailor-api-list-channels-request-example
- key_count: 2
  name: Mediatailor Api List Channels Response Example
  slug: mediatailor-api-list-channels-response-example
- key_count: 0
  name: Mediatailor Api List Live Sources Request Example
  slug: mediatailor-api-list-live-sources-request-example
- key_count: 2
  name: Mediatailor Api List Live Sources Response Example
  slug: mediatailor-api-list-live-sources-response-example
- key_count: 0
  name: Mediatailor Api List Playback Configurations Request Example
  slug: mediatailor-api-list-playback-configurations-request-example
- key_count: 2
  name: Mediatailor Api List Playback Configurations Response Example
  slug: mediatailor-api-list-playback-configurations-response-example
- key_count: 3
  name: Mediatailor Api List Prefetch Schedules Request Example
  slug: mediatailor-api-list-prefetch-schedules-request-example
- key_count: 2
  name: Mediatailor Api List Prefetch Schedules Response Example
  slug: mediatailor-api-list-prefetch-schedules-response-example
- key_count: 0
  name: Mediatailor Api List Source Locations Request Example
  slug: mediatailor-api-list-source-locations-request-example
- key_count: 2
  name: Mediatailor Api List Source Locations Response Example
  slug: mediatailor-api-list-source-locations-response-example
- key_count: 0
  name: Mediatailor Api List Tags For Resource Request Example
  slug: mediatailor-api-list-tags-for-resource-request-example
- key_count: 1
  name: Mediatailor Api List Tags For Resource Response Example
  slug: mediatailor-api-list-tags-for-resource-response-example
- key_count: 0
  name: Mediatailor Api List Vod Sources Request Example
  slug: mediatailor-api-list-vod-sources-request-example
- key_count: 2
  name: Mediatailor Api List Vod Sources Response Example
  slug: mediatailor-api-list-vod-sources-response-example
- key_count: 2
  name: Mediatailor Api Live Pre Roll Configuration Example
  slug: mediatailor-api-live-pre-roll-configuration-example
- key_count: 7
  name: Mediatailor Api Live Source Example
  slug: mediatailor-api-live-source-example
- key_count: 1
  name: Mediatailor Api Log Configuration Example
  slug: mediatailor-api-log-configuration-example
- key_count: 1
  name: Mediatailor Api Log Configuration For Channel Example
  slug: mediatailor-api-log-configuration-for-channel-example
- key_count: 0
  name: Mediatailor Api Log Type Example
  slug: mediatailor-api-log-type-example
- key_count: 0
  name: Mediatailor Api Log Types Example
  slug: mediatailor-api-log-types-example
- key_count: 0
  name: Mediatailor Api Long Example
  slug: mediatailor-api-long-example
- key_count: 1
  name: Mediatailor Api Manifest Processing Rules Example
  slug: mediatailor-api-manifest-processing-rules-example
- key_count: 0
  name: Mediatailor Api Max Results Example
  slug: mediatailor-api-max-results-example
- key_count: 0
  name: Mediatailor Api Message Type Example
  slug: mediatailor-api-message-type-example
- key_count: 0
  name: Mediatailor Api Mode Example
  slug: mediatailor-api-mode-example
- key_count: 0
  name: Mediatailor Api Operator Example
  slug: mediatailor-api-operator-example
- key_count: 0
  name: Mediatailor Api Origin Manifest Type Example
  slug: mediatailor-api-origin-manifest-type-example
- key_count: 19
  name: Mediatailor Api Playback Configuration Example
  slug: mediatailor-api-playback-configuration-example
- key_count: 0
  name: Mediatailor Api Playback Mode Example
  slug: mediatailor-api-playback-mode-example
- key_count: 3
  name: Mediatailor Api Prefetch Consumption Example
  slug: mediatailor-api-prefetch-consumption-example
- key_count: 3
  name: Mediatailor Api Prefetch Retrieval Example
  slug: mediatailor-api-prefetch-retrieval-example
- key_count: 6
  name: Mediatailor Api Prefetch Schedule Example
  slug: mediatailor-api-prefetch-schedule-example
- key_count: 1
  name: Mediatailor Api Put Channel Policy Request Example
  slug: mediatailor-api-put-channel-policy-request-example
- key_count: 0
  name: Mediatailor Api Put Channel Policy Response Example
  slug: mediatailor-api-put-channel-policy-response-example
- key_count: 14
  name: Mediatailor Api Put Playback Configuration Request Example
  slug: mediatailor-api-put-playback-configuration-request-example
- key_count: 19
  name: Mediatailor Api Put Playback Configuration Response Example
  slug: mediatailor-api-put-playback-configuration-response-example
- key_count: 0
  name: Mediatailor Api Relative Position Example
  slug: mediatailor-api-relative-position-example
- key_count: 4
  name: Mediatailor Api Request Output Item Example
  slug: mediatailor-api-request-output-item-example
- key_count: 0
  name: Mediatailor Api Request Outputs Example
  slug: mediatailor-api-request-outputs-example
- key_count: 5
  name: Mediatailor Api Response Output Item Example
  slug: mediatailor-api-response-output-item-example
- key_count: 0
  name: Mediatailor Api Response Outputs Example
  slug: mediatailor-api-response-outputs-example
- key_count: 4
  name: Mediatailor Api Schedule Ad Break Example
  slug: mediatailor-api-schedule-ad-break-example
- key_count: 2
  name: Mediatailor Api Schedule Configuration Example
  slug: mediatailor-api-schedule-configuration-example
- key_count: 10
  name: Mediatailor Api Schedule Entry Example
  slug: mediatailor-api-schedule-entry-example
- key_count: 0
  name: Mediatailor Api Schedule Entry Type Example
  slug: mediatailor-api-schedule-entry-type-example
- key_count: 3
  name: Mediatailor Api Secrets Manager Access Token Configuration Example
  slug: mediatailor-api-secrets-manager-access-token-configuration-example
- key_count: 2
  name: Mediatailor Api Segment Delivery Configuration Example
  slug: mediatailor-api-segment-delivery-configuration-example
- key_count: 8
  name: Mediatailor Api Segmentation Descriptor Example
  slug: mediatailor-api-segmentation-descriptor-example
- key_count: 0
  name: Mediatailor Api Segmentation Descriptor List Example
  slug: mediatailor-api-segmentation-descriptor-list-example
- key_count: 2
  name: Mediatailor Api Slate Source Example
  slug: mediatailor-api-slate-source-example
- key_count: 9
  name: Mediatailor Api Source Location Example
  slug: mediatailor-api-source-location-example
- key_count: 4
  name: Mediatailor Api Splice Insert Message Example
  slug: mediatailor-api-splice-insert-message-example
- key_count: 0
  name: Mediatailor Api Start Channel Request Example
  slug: mediatailor-api-start-channel-request-example
- key_count: 0
  name: Mediatailor Api Start Channel Response Example
  slug: mediatailor-api-start-channel-response-example
- key_count: 0
  name: Mediatailor Api Stop Channel Request Example
  slug: mediatailor-api-stop-channel-request-example
- key_count: 0
  name: Mediatailor Api Stop Channel Response Example
  slug: mediatailor-api-stop-channel-response-example
- key_count: 0
  name: Mediatailor Api String Example
  slug: mediatailor-api-string-example
- key_count: 1
  name: Mediatailor Api Tag Resource Request Example
  slug: mediatailor-api-tag-resource-request-example
- key_count: 0
  name: Mediatailor Api Tier Example
  slug: mediatailor-api-tier-example
- key_count: 1
  name: Mediatailor Api Time Signal Message Example
  slug: mediatailor-api-time-signal-message-example
- key_count: 5
  name: Mediatailor Api Transition Example
  slug: mediatailor-api-transition-example
- key_count: 0
  name: Mediatailor Api Type Example
  slug: mediatailor-api-type-example
- key_count: 0
  name: Mediatailor Api Untag Resource Request Example
  slug: mediatailor-api-untag-resource-request-example
- key_count: 2
  name: Mediatailor Api Update Channel Request Example
  slug: mediatailor-api-update-channel-request-example
- key_count: 10
  name: Mediatailor Api Update Channel Response Example
  slug: mediatailor-api-update-channel-response-example
- key_count: 1
  name: Mediatailor Api Update Live Source Request Example
  slug: mediatailor-api-update-live-source-request-example
- key_count: 7
  name: Mediatailor Api Update Live Source Response Example
  slug: mediatailor-api-update-live-source-response-example
- key_count: 2
  name: Mediatailor Api Update Program Request Example
  slug: mediatailor-api-update-program-request-example
- key_count: 11
  name: Mediatailor Api Update Program Response Example
  slug: mediatailor-api-update-program-response-example
- key_count: 2
  name: Mediatailor Api Update Program Schedule Configuration Example
  slug: mediatailor-api-update-program-schedule-configuration-example
- key_count: 2
  name: Mediatailor Api Update Program Transition Example
  slug: mediatailor-api-update-program-transition-example
- key_count: 4
  name: Mediatailor Api Update Source Location Request Example
  slug: mediatailor-api-update-source-location-request-example
- key_count: 9
  name: Mediatailor Api Update Source Location Response Example
  slug: mediatailor-api-update-source-location-response-example
- key_count: 1
  name: Mediatailor Api Update Vod Source Request Example
  slug: mediatailor-api-update-vod-source-request-example
- key_count: 7
  name: Mediatailor Api Update Vod Source Response Example
  slug: mediatailor-api-update-vod-source-response-example
- key_count: 7
  name: Mediatailor Api Vod Source Example
  slug: mediatailor-api-vod-source-example
features:
- description: Seamless ad replacement at the server side for consistent viewer experience across devices.
  name: Server-Side Ad Insertion
- description: Insert targeted ads based on viewer demographics, geography, and behavioral data.
  name: Personalized Ad Targeting
- description: Create linear channels from VOD assets and live streams with automated ad scheduling.
  name: Channel Assembly
- description: Connect to any VAST/VPAID-compliant ad decision server for programmatic advertising.
  name: Ad Decision Server Integration
- description: Configure ad insertion parameters, slate, and CDN settings per playback session.
  name: Playback Configuration
finops:
- has_sources: true
  method: derived
  name: Amazon MediaTailor Finops
  primary_unit: minute
  service_category: ''
  slug: amazon-mediatailor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-mediatailor.png
integrations:
- description: Ingest packaged live streams for ad insertion.
  name: AWS Elemental MediaPackage
- description: Deliver ad-inserted content via CloudFront with low latency.
  name: Amazon CloudFront
- description: Store VOD source content and slate media assets in S3.
  name: Amazon S3
- description: Monitor ad insertion metrics and playback session data.
  name: Amazon CloudWatch
json_schemas:
- name: ConfigureLogsForChannelRequest
  property_count: 2
  slug: amazon-mediatailor-configure-logs-for-channel-request
- name: ConfigureLogsForChannelResponse
  property_count: 2
  slug: amazon-mediatailor-configure-logs-for-channel-response
- name: ConfigureLogsForPlaybackConfigurationRequest
  property_count: 5
  slug: amazon-mediatailor-configure-logs-for-playback-configuration-request
- name: ConfigureLogsForPlaybackConfigurationResponse
  property_count: 5
  slug: amazon-mediatailor-configure-logs-for-playback-configuration-response
- name: CreateChannelRequest
  property_count: 8
  slug: amazon-mediatailor-create-channel-request
- name: CreateChannelResponse
  property_count: 12
  slug: amazon-mediatailor-create-channel-response
- name: CreateLiveSourceRequest
  property_count: 4
  slug: amazon-mediatailor-create-live-source-request
- name: CreateLiveSourceResponse
  property_count: 7
  slug: amazon-mediatailor-create-live-source-response
- name: CreatePrefetchScheduleRequest
  property_count: 8
  slug: amazon-mediatailor-create-prefetch-schedule-request
- name: CreatePrefetchScheduleResponse
  property_count: 9
  slug: amazon-mediatailor-create-prefetch-schedule-response
- name: CreateProgramResponse
  property_count: 13
  slug: amazon-mediatailor-create-program-response
- name: CreateSourceLocationRequest
  property_count: 6
  slug: amazon-mediatailor-create-source-location-request
- name: CreateSourceLocationResponse
  property_count: 9
  slug: amazon-mediatailor-create-source-location-response
- name: CreateVodSourceRequest
  property_count: 4
  slug: amazon-mediatailor-create-vod-source-request
- name: CreateVodSourceResponse
  property_count: 7
  slug: amazon-mediatailor-create-vod-source-response
- name: DeleteFunctionRequest
  property_count: 1
  slug: amazon-mediatailor-delete-function-request
- name: DescribeChannelResponse
  property_count: 13
  slug: amazon-mediatailor-describe-channel-response
- name: DescribeLiveSourceResponse
  property_count: 7
  slug: amazon-mediatailor-describe-live-source-response
- name: DescribeProgramResponse
  property_count: 13
  slug: amazon-mediatailor-describe-program-response
- name: DescribeSourceLocationResponse
  property_count: 9
  slug: amazon-mediatailor-describe-source-location-response
- name: DescribeVodSourceResponse
  property_count: 8
  slug: amazon-mediatailor-describe-vod-source-response
- name: GetFunctionResponse
  property_count: 11
  slug: amazon-mediatailor-get-function-response
- name: GetPlaybackConfigurationRequest
  property_count: 1
  slug: amazon-mediatailor-get-playback-configuration-request
- name: GetPlaybackConfigurationResponse
  property_count: 29
  slug: amazon-mediatailor-get-playback-configuration-response
- name: GetPrefetchScheduleRequest
  property_count: 2
  slug: amazon-mediatailor-get-prefetch-schedule-request
- name: GetPrefetchScheduleResponse
  property_count: 9
  slug: amazon-mediatailor-get-prefetch-schedule-response
- name: ListAlertsRequest
  property_count: 3
  slug: amazon-mediatailor-list-alerts-request
- name: ListAlertsResponse
  property_count: 2
  slug: amazon-mediatailor-list-alerts-response
- name: ListChannelsRequest
  property_count: 2
  slug: amazon-mediatailor-list-channels-request
- name: ListFunctionsRequest
  property_count: 2
  slug: amazon-mediatailor-list-functions-request
- name: ListFunctionsResponse
  property_count: 2
  slug: amazon-mediatailor-list-functions-response
- name: ListLiveSourcesRequest
  property_count: 3
  slug: amazon-mediatailor-list-live-sources-request
- name: ListLiveSourcesResponse
  property_count: 2
  slug: amazon-mediatailor-list-live-sources-response
- name: ListPlaybackConfigurationsRequest
  property_count: 2
  slug: amazon-mediatailor-list-playback-configurations-request
- name: ListPlaybackConfigurationsResponse
  property_count: 2
  slug: amazon-mediatailor-list-playback-configurations-response
- name: ListPrefetchSchedulesRequest
  property_count: 5
  slug: amazon-mediatailor-list-prefetch-schedules-request
- name: ListPrefetchSchedulesResponse
  property_count: 2
  slug: amazon-mediatailor-list-prefetch-schedules-response
- name: ListSourceLocationsRequest
  property_count: 2
  slug: amazon-mediatailor-list-source-locations-request
- name: ListSourceLocationsResponse
  property_count: 2
  slug: amazon-mediatailor-list-source-locations-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-mediatailor-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-mediatailor-list-tags-for-resource-response
- name: ListVodSourcesRequest
  property_count: 3
  slug: amazon-mediatailor-list-vod-sources-request
- name: ListVodSourcesResponse
  property_count: 2
  slug: amazon-mediatailor-list-vod-sources-response
- name: PutFunctionRequest
  property_count: 10
  slug: amazon-mediatailor-put-function-request
- name: PutFunctionResponse
  property_count: 11
  slug: amazon-mediatailor-put-function-response
- name: PutPlaybackConfigurationRequest
  property_count: 22
  slug: amazon-mediatailor-put-playback-configuration-request
- name: PutPlaybackConfigurationResponse
  property_count: 29
  slug: amazon-mediatailor-put-playback-configuration-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-mediatailor-tag-resource-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-mediatailor-untag-resource-request
- name: UpdateChannelRequest
  property_count: 5
  slug: amazon-mediatailor-update-channel-request
- name: UpdateChannelResponse
  property_count: 12
  slug: amazon-mediatailor-update-channel-response
- name: UpdateLiveSourceRequest
  property_count: 3
  slug: amazon-mediatailor-update-live-source-request
- name: UpdateLiveSourceResponse
  property_count: 7
  slug: amazon-mediatailor-update-live-source-response
- name: UpdateProgramResponse
  property_count: 13
  slug: amazon-mediatailor-update-program-response
- name: UpdateSourceLocationRequest
  property_count: 5
  slug: amazon-mediatailor-update-source-location-request
- name: UpdateSourceLocationResponse
  property_count: 9
  slug: amazon-mediatailor-update-source-location-response
- name: UpdateVodSourceRequest
  property_count: 3
  slug: amazon-mediatailor-update-vod-source-request
- name: UpdateVodSourceResponse
  property_count: 7
  slug: amazon-mediatailor-update-vod-source-response
- name: AccessConfiguration
  property_count: 2
  slug: mediatailor-api-access-configuration
- name: AccessType
  property_count: 0
  slug: mediatailor-api-access-type
- name: AdBreak
  property_count: 5
  slug: mediatailor-api-ad-break
- name: AdMarkerPassthrough
  property_count: 1
  slug: mediatailor-api-ad-marker-passthrough
- name: Alert
  property_count: 5
  slug: mediatailor-api-alert
- name: AvailMatchingCriteria
  property_count: 2
  slug: mediatailor-api-avail-matching-criteria
- name: AvailSuppression
  property_count: 2
  slug: mediatailor-api-avail-suppression
- name: Bumper
  property_count: 2
  slug: mediatailor-api-bumper
- name: CdnConfiguration
  property_count: 2
  slug: mediatailor-api-cdn-configuration
- name: Channel
  property_count: 11
  slug: mediatailor-api-channel
- name: ChannelState
  property_count: 0
  slug: mediatailor-api-channel-state
- name: ClipRange
  property_count: 1
  slug: mediatailor-api-clip-range
- name: ConfigurationAliasesRequest
  property_count: 0
  slug: mediatailor-api-configuration-aliases-request
- name: ConfigurationAliasesResponse
  property_count: 0
  slug: mediatailor-api-configuration-aliases-response
- name: ConfigureLogsForChannelRequest
  property_count: 2
  slug: mediatailor-api-configure-logs-for-channel-request
- name: ConfigureLogsForChannelResponse
  property_count: 2
  slug: mediatailor-api-configure-logs-for-channel-response
- name: ConfigureLogsForPlaybackConfigurationRequest
  property_count: 2
  slug: mediatailor-api-configure-logs-for-playback-configuration-request
- name: ConfigureLogsForPlaybackConfigurationResponse
  property_count: 2
  slug: mediatailor-api-configure-logs-for-playback-configuration-response
- name: CreateChannelRequest
  property_count: 5
  slug: mediatailor-api-create-channel-request
- name: CreateChannelResponse
  property_count: 10
  slug: mediatailor-api-create-channel-response
- name: CreateLiveSourceRequest
  property_count: 2
  slug: mediatailor-api-create-live-source-request
- name: CreateLiveSourceResponse
  property_count: 7
  slug: mediatailor-api-create-live-source-response
- name: CreatePrefetchScheduleRequest
  property_count: 3
  slug: mediatailor-api-create-prefetch-schedule-request
- name: CreatePrefetchScheduleResponse
  property_count: 6
  slug: mediatailor-api-create-prefetch-schedule-response
- name: CreateProgramRequest
  property_count: 5
  slug: mediatailor-api-create-program-request
- name: CreateProgramResponse
  property_count: 11
  slug: mediatailor-api-create-program-response
- name: CreateSourceLocationRequest
  property_count: 5
  slug: mediatailor-api-create-source-location-request
- name: CreateSourceLocationResponse
  property_count: 9
  slug: mediatailor-api-create-source-location-response
- name: CreateVodSourceRequest
  property_count: 2
  slug: mediatailor-api-create-vod-source-request
- name: CreateVodSourceResponse
  property_count: 7
  slug: mediatailor-api-create-vod-source-response
- name: DashConfigurationForPut
  property_count: 2
  slug: mediatailor-api-dash-configuration-for-put
- name: DashConfiguration
  property_count: 3
  slug: mediatailor-api-dash-configuration
- name: DashPlaylistSettings
  property_count: 4
  slug: mediatailor-api-dash-playlist-settings
- name: DefaultSegmentDeliveryConfiguration
  property_count: 1
  slug: mediatailor-api-default-segment-delivery-configuration
- name: DeleteChannelPolicyRequest
  property_count: 0
  slug: mediatailor-api-delete-channel-policy-request
- name: DeleteChannelPolicyResponse
  property_count: 0
  slug: mediatailor-api-delete-channel-policy-response
- name: DeleteChannelRequest
  property_count: 0
  slug: mediatailor-api-delete-channel-request
- name: DeleteChannelResponse
  property_count: 0
  slug: mediatailor-api-delete-channel-response
- name: DeleteLiveSourceRequest
  property_count: 0
  slug: mediatailor-api-delete-live-source-request
- name: DeleteLiveSourceResponse
  property_count: 0
  slug: mediatailor-api-delete-live-source-response
- name: DeletePlaybackConfigurationRequest
  property_count: 0
  slug: mediatailor-api-delete-playback-configuration-request
- name: DeletePlaybackConfigurationResponse
  property_count: 0
  slug: mediatailor-api-delete-playback-configuration-response
- name: DeletePrefetchScheduleRequest
  property_count: 0
  slug: mediatailor-api-delete-prefetch-schedule-request
- name: DeletePrefetchScheduleResponse
  property_count: 0
  slug: mediatailor-api-delete-prefetch-schedule-response
- name: DeleteProgramRequest
  property_count: 0
  slug: mediatailor-api-delete-program-request
- name: DeleteProgramResponse
  property_count: 0
  slug: mediatailor-api-delete-program-response
- name: DeleteSourceLocationRequest
  property_count: 0
  slug: mediatailor-api-delete-source-location-request
- name: DeleteSourceLocationResponse
  property_count: 0
  slug: mediatailor-api-delete-source-location-response
- name: DeleteVodSourceRequest
  property_count: 0
  slug: mediatailor-api-delete-vod-source-request
- name: DeleteVodSourceResponse
  property_count: 0
  slug: mediatailor-api-delete-vod-source-response
- name: DescribeChannelRequest
  property_count: 0
  slug: mediatailor-api-describe-channel-request
- name: DescribeChannelResponse
  property_count: 11
  slug: mediatailor-api-describe-channel-response
- name: DescribeLiveSourceRequest
  property_count: 0
  slug: mediatailor-api-describe-live-source-request
- name: DescribeLiveSourceResponse
  property_count: 7
  slug: mediatailor-api-describe-live-source-response
- name: DescribeProgramRequest
  property_count: 0
  slug: mediatailor-api-describe-program-request
- name: DescribeProgramResponse
  property_count: 11
  slug: mediatailor-api-describe-program-response
- name: DescribeSourceLocationRequest
  property_count: 0
  slug: mediatailor-api-describe-source-location-request
- name: DescribeSourceLocationResponse
  property_count: 9
  slug: mediatailor-api-describe-source-location-response
- name: DescribeVodSourceRequest
  property_count: 0
  slug: mediatailor-api-describe-vod-source-request
- name: DescribeVodSourceResponse
  property_count: 7
  slug: mediatailor-api-describe-vod-source-response
- name: GetChannelPolicyRequest
  property_count: 0
  slug: mediatailor-api-get-channel-policy-request
- name: GetChannelPolicyResponse
  property_count: 1
  slug: mediatailor-api-get-channel-policy-response
- name: GetChannelScheduleRequest
  property_count: 0
  slug: mediatailor-api-get-channel-schedule-request
- name: GetChannelScheduleResponse
  property_count: 2
  slug: mediatailor-api-get-channel-schedule-response
- name: GetPlaybackConfigurationRequest
  property_count: 0
  slug: mediatailor-api-get-playback-configuration-request
- name: GetPlaybackConfigurationResponse
  property_count: 19
  slug: mediatailor-api-get-playback-configuration-response
- name: GetPrefetchScheduleRequest
  property_count: 0
  slug: mediatailor-api-get-prefetch-schedule-request
- name: GetPrefetchScheduleResponse
  property_count: 6
  slug: mediatailor-api-get-prefetch-schedule-response
- name: HlsConfiguration
  property_count: 1
  slug: mediatailor-api-hls-configuration
- name: HlsPlaylistSettings
  property_count: 1
  slug: mediatailor-api-hls-playlist-settings
- name: HttpConfiguration
  property_count: 1
  slug: mediatailor-api-http-configuration
- name: HttpPackageConfiguration
  property_count: 3
  slug: mediatailor-api-http-package-configuration
- name: HttpPackageConfigurations
  property_count: 0
  slug: mediatailor-api-http-package-configurations
- name: Integer
  property_count: 0
  slug: mediatailor-api-integer
- name: ListAlertsRequest
  property_count: 0
  slug: mediatailor-api-list-alerts-request
- name: ListAlertsResponse
  property_count: 2
  slug: mediatailor-api-list-alerts-response
- name: ListChannelsRequest
  property_count: 0
  slug: mediatailor-api-list-channels-request
- name: ListChannelsResponse
  property_count: 2
  slug: mediatailor-api-list-channels-response
- name: ListLiveSourcesRequest
  property_count: 0
  slug: mediatailor-api-list-live-sources-request
- name: ListLiveSourcesResponse
  property_count: 2
  slug: mediatailor-api-list-live-sources-response
- name: ListPlaybackConfigurationsRequest
  property_count: 0
  slug: mediatailor-api-list-playback-configurations-request
- name: ListPlaybackConfigurationsResponse
  property_count: 2
  slug: mediatailor-api-list-playback-configurations-response
- name: ListPrefetchSchedulesRequest
  property_count: 3
  slug: mediatailor-api-list-prefetch-schedules-request
- name: ListPrefetchSchedulesResponse
  property_count: 2
  slug: mediatailor-api-list-prefetch-schedules-response
- name: ListSourceLocationsRequest
  property_count: 0
  slug: mediatailor-api-list-source-locations-request
- name: ListSourceLocationsResponse
  property_count: 2
  slug: mediatailor-api-list-source-locations-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: mediatailor-api-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: mediatailor-api-list-tags-for-resource-response
- name: ListVodSourcesRequest
  property_count: 0
  slug: mediatailor-api-list-vod-sources-request
- name: ListVodSourcesResponse
  property_count: 2
  slug: mediatailor-api-list-vod-sources-response
- name: LivePreRollConfiguration
  property_count: 2
  slug: mediatailor-api-live-pre-roll-configuration
- name: LiveSource
  property_count: 7
  slug: mediatailor-api-live-source
- name: LogConfigurationForChannel
  property_count: 1
  slug: mediatailor-api-log-configuration-for-channel
- name: LogConfiguration
  property_count: 1
  slug: mediatailor-api-log-configuration
- name: LogType
  property_count: 0
  slug: mediatailor-api-log-type
- name: LogTypes
  property_count: 0
  slug: mediatailor-api-log-types
- name: Long
  property_count: 0
  slug: mediatailor-api-long
- name: ManifestProcessingRules
  property_count: 1
  slug: mediatailor-api-manifest-processing-rules
- name: MaxResults
  property_count: 0
  slug: mediatailor-api-max-results
- name: MessageType
  property_count: 0
  slug: mediatailor-api-message-type
- name: Mode
  property_count: 0
  slug: mediatailor-api-mode
- name: Operator
  property_count: 0
  slug: mediatailor-api-operator
- name: OriginManifestType
  property_count: 0
  slug: mediatailor-api-origin-manifest-type
- name: PlaybackConfiguration
  property_count: 19
  slug: mediatailor-api-playback-configuration
- name: PlaybackMode
  property_count: 0
  slug: mediatailor-api-playback-mode
- name: PrefetchConsumption
  property_count: 3
  slug: mediatailor-api-prefetch-consumption
- name: PrefetchRetrieval
  property_count: 3
  slug: mediatailor-api-prefetch-retrieval
- name: PrefetchSchedule
  property_count: 6
  slug: mediatailor-api-prefetch-schedule
- name: PutChannelPolicyRequest
  property_count: 1
  slug: mediatailor-api-put-channel-policy-request
- name: PutChannelPolicyResponse
  property_count: 0
  slug: mediatailor-api-put-channel-policy-response
- name: PutPlaybackConfigurationRequest
  property_count: 14
  slug: mediatailor-api-put-playback-configuration-request
- name: PutPlaybackConfigurationResponse
  property_count: 19
  slug: mediatailor-api-put-playback-configuration-response
- name: RelativePosition
  property_count: 0
  slug: mediatailor-api-relative-position
- name: RequestOutputItem
  property_count: 4
  slug: mediatailor-api-request-output-item
- name: RequestOutputs
  property_count: 0
  slug: mediatailor-api-request-outputs
- name: ResponseOutputItem
  property_count: 5
  slug: mediatailor-api-response-output-item
- name: ResponseOutputs
  property_count: 0
  slug: mediatailor-api-response-outputs
- name: ScheduleAdBreak
  property_count: 4
  slug: mediatailor-api-schedule-ad-break
- name: ScheduleConfiguration
  property_count: 2
  slug: mediatailor-api-schedule-configuration
- name: ScheduleEntry
  property_count: 10
  slug: mediatailor-api-schedule-entry
- name: ScheduleEntryType
  property_count: 0
  slug: mediatailor-api-schedule-entry-type
- name: SecretsManagerAccessTokenConfiguration
  property_count: 3
  slug: mediatailor-api-secrets-manager-access-token-configuration
- name: SegmentDeliveryConfiguration
  property_count: 2
  slug: mediatailor-api-segment-delivery-configuration
- name: SegmentationDescriptorList
  property_count: 0
  slug: mediatailor-api-segmentation-descriptor-list
- name: SegmentationDescriptor
  property_count: 8
  slug: mediatailor-api-segmentation-descriptor
- name: SlateSource
  property_count: 2
  slug: mediatailor-api-slate-source
- name: SourceLocation
  property_count: 9
  slug: mediatailor-api-source-location
- name: SpliceInsertMessage
  property_count: 4
  slug: mediatailor-api-splice-insert-message
- name: StartChannelRequest
  property_count: 0
  slug: mediatailor-api-start-channel-request
- name: StartChannelResponse
  property_count: 0
  slug: mediatailor-api-start-channel-response
- name: StopChannelRequest
  property_count: 0
  slug: mediatailor-api-stop-channel-request
- name: StopChannelResponse
  property_count: 0
  slug: mediatailor-api-stop-channel-response
- name: String
  property_count: 0
  slug: mediatailor-api-string
- name: TagResourceRequest
  property_count: 1
  slug: mediatailor-api-tag-resource-request
- name: Tier
  property_count: 0
  slug: mediatailor-api-tier
- name: TimeSignalMessage
  property_count: 1
  slug: mediatailor-api-time-signal-message
- name: Transition
  property_count: 5
  slug: mediatailor-api-transition
- name: Type
  property_count: 0
  slug: mediatailor-api-type
- name: UntagResourceRequest
  property_count: 0
  slug: mediatailor-api-untag-resource-request
- name: UpdateChannelRequest
  property_count: 2
  slug: mediatailor-api-update-channel-request
- name: UpdateChannelResponse
  property_count: 10
  slug: mediatailor-api-update-channel-response
- name: UpdateLiveSourceRequest
  property_count: 1
  slug: mediatailor-api-update-live-source-request
- name: UpdateLiveSourceResponse
  property_count: 7
  slug: mediatailor-api-update-live-source-response
- name: UpdateProgramRequest
  property_count: 2
  slug: mediatailor-api-update-program-request
- name: UpdateProgramResponse
  property_count: 11
  slug: mediatailor-api-update-program-response
- name: UpdateProgramScheduleConfiguration
  property_count: 2
  slug: mediatailor-api-update-program-schedule-configuration
- name: UpdateProgramTransition
  property_count: 2
  slug: mediatailor-api-update-program-transition
- name: UpdateSourceLocationRequest
  property_count: 4
  slug: mediatailor-api-update-source-location-request
- name: UpdateSourceLocationResponse
  property_count: 9
  slug: mediatailor-api-update-source-location-response
- name: UpdateVodSourceRequest
  property_count: 1
  slug: mediatailor-api-update-vod-source-request
- name: UpdateVodSourceResponse
  property_count: 7
  slug: mediatailor-api-update-vod-source-response
- name: VodSource
  property_count: 7
  slug: mediatailor-api-vod-source
json_structures:
- name: Mediatailor Api Access Configuration Structure
  property_count: 2
  slug: mediatailor-api-access-configuration-structure
- name: Mediatailor Api Access Type Structure
  property_count: 0
  slug: mediatailor-api-access-type-structure
- name: Mediatailor Api Ad Break Structure
  property_count: 5
  slug: mediatailor-api-ad-break-structure
- name: Mediatailor Api Ad Marker Passthrough Structure
  property_count: 1
  slug: mediatailor-api-ad-marker-passthrough-structure
- name: Mediatailor Api Alert Structure
  property_count: 5
  slug: mediatailor-api-alert-structure
- name: Mediatailor Api Avail Matching Criteria Structure
  property_count: 2
  slug: mediatailor-api-avail-matching-criteria-structure
- name: Mediatailor Api Avail Suppression Structure
  property_count: 2
  slug: mediatailor-api-avail-suppression-structure
- name: Mediatailor Api Bumper Structure
  property_count: 2
  slug: mediatailor-api-bumper-structure
- name: Mediatailor Api Cdn Configuration Structure
  property_count: 2
  slug: mediatailor-api-cdn-configuration-structure
- name: Mediatailor Api Channel State Structure
  property_count: 0
  slug: mediatailor-api-channel-state-structure
- name: Mediatailor Api Channel Structure
  property_count: 11
  slug: mediatailor-api-channel-structure
- name: Mediatailor Api Clip Range Structure
  property_count: 1
  slug: mediatailor-api-clip-range-structure
- name: Mediatailor Api Configuration Aliases Request Structure
  property_count: 0
  slug: mediatailor-api-configuration-aliases-request-structure
- name: Mediatailor Api Configuration Aliases Response Structure
  property_count: 0
  slug: mediatailor-api-configuration-aliases-response-structure
- name: Mediatailor Api Configure Logs For Channel Request Structure
  property_count: 2
  slug: mediatailor-api-configure-logs-for-channel-request-structure
- name: Mediatailor Api Configure Logs For Channel Response Structure
  property_count: 2
  slug: mediatailor-api-configure-logs-for-channel-response-structure
- name: Mediatailor Api Configure Logs For Playback Configuration Request Structure
  property_count: 2
  slug: mediatailor-api-configure-logs-for-playback-configuration-request-structure
- name: Mediatailor Api Configure Logs For Playback Configuration Response Structure
  property_count: 2
  slug: mediatailor-api-configure-logs-for-playback-configuration-response-structure
- name: Mediatailor Api Create Channel Request Structure
  property_count: 5
  slug: mediatailor-api-create-channel-request-structure
- name: Mediatailor Api Create Channel Response Structure
  property_count: 10
  slug: mediatailor-api-create-channel-response-structure
- name: Mediatailor Api Create Live Source Request Structure
  property_count: 2
  slug: mediatailor-api-create-live-source-request-structure
- name: Mediatailor Api Create Live Source Response Structure
  property_count: 7
  slug: mediatailor-api-create-live-source-response-structure
- name: Mediatailor Api Create Prefetch Schedule Request Structure
  property_count: 3
  slug: mediatailor-api-create-prefetch-schedule-request-structure
- name: Mediatailor Api Create Prefetch Schedule Response Structure
  property_count: 6
  slug: mediatailor-api-create-prefetch-schedule-response-structure
- name: Mediatailor Api Create Program Request Structure
  property_count: 5
  slug: mediatailor-api-create-program-request-structure
- name: Mediatailor Api Create Program Response Structure
  property_count: 11
  slug: mediatailor-api-create-program-response-structure
- name: Mediatailor Api Create Source Location Request Structure
  property_count: 5
  slug: mediatailor-api-create-source-location-request-structure
- name: Mediatailor Api Create Source Location Response Structure
  property_count: 9
  slug: mediatailor-api-create-source-location-response-structure
- name: Mediatailor Api Create Vod Source Request Structure
  property_count: 2
  slug: mediatailor-api-create-vod-source-request-structure
- name: Mediatailor Api Create Vod Source Response Structure
  property_count: 7
  slug: mediatailor-api-create-vod-source-response-structure
- name: Mediatailor Api Dash Configuration For Put Structure
  property_count: 2
  slug: mediatailor-api-dash-configuration-for-put-structure
- name: Mediatailor Api Dash Configuration Structure
  property_count: 3
  slug: mediatailor-api-dash-configuration-structure
- name: Mediatailor Api Dash Playlist Settings Structure
  property_count: 4
  slug: mediatailor-api-dash-playlist-settings-structure
- name: Mediatailor Api Default Segment Delivery Configuration Structure
  property_count: 1
  slug: mediatailor-api-default-segment-delivery-configuration-structure
- name: Mediatailor Api Delete Channel Policy Request Structure
  property_count: 0
  slug: mediatailor-api-delete-channel-policy-request-structure
- name: Mediatailor Api Delete Channel Policy Response Structure
  property_count: 0
  slug: mediatailor-api-delete-channel-policy-response-structure
- name: Mediatailor Api Delete Channel Request Structure
  property_count: 0
  slug: mediatailor-api-delete-channel-request-structure
- name: Mediatailor Api Delete Channel Response Structure
  property_count: 0
  slug: mediatailor-api-delete-channel-response-structure
- name: Mediatailor Api Delete Live Source Request Structure
  property_count: 0
  slug: mediatailor-api-delete-live-source-request-structure
- name: Mediatailor Api Delete Live Source Response Structure
  property_count: 0
  slug: mediatailor-api-delete-live-source-response-structure
- name: Mediatailor Api Delete Playback Configuration Request Structure
  property_count: 0
  slug: mediatailor-api-delete-playback-configuration-request-structure
- name: Mediatailor Api Delete Playback Configuration Response Structure
  property_count: 0
  slug: mediatailor-api-delete-playback-configuration-response-structure
- name: Mediatailor Api Delete Prefetch Schedule Request Structure
  property_count: 0
  slug: mediatailor-api-delete-prefetch-schedule-request-structure
- name: Mediatailor Api Delete Prefetch Schedule Response Structure
  property_count: 0
  slug: mediatailor-api-delete-prefetch-schedule-response-structure
- name: Mediatailor Api Delete Program Request Structure
  property_count: 0
  slug: mediatailor-api-delete-program-request-structure
- name: Mediatailor Api Delete Program Response Structure
  property_count: 0
  slug: mediatailor-api-delete-program-response-structure
- name: Mediatailor Api Delete Source Location Request Structure
  property_count: 0
  slug: mediatailor-api-delete-source-location-request-structure
- name: Mediatailor Api Delete Source Location Response Structure
  property_count: 0
  slug: mediatailor-api-delete-source-location-response-structure
- name: Mediatailor Api Delete Vod Source Request Structure
  property_count: 0
  slug: mediatailor-api-delete-vod-source-request-structure
- name: Mediatailor Api Delete Vod Source Response Structure
  property_count: 0
  slug: mediatailor-api-delete-vod-source-response-structure
- name: Mediatailor Api Describe Channel Request Structure
  property_count: 0
  slug: mediatailor-api-describe-channel-request-structure
- name: Mediatailor Api Describe Channel Response Structure
  property_count: 11
  slug: mediatailor-api-describe-channel-response-structure
- name: Mediatailor Api Describe Live Source Request Structure
  property_count: 0
  slug: mediatailor-api-describe-live-source-request-structure
- name: Mediatailor Api Describe Live Source Response Structure
  property_count: 7
  slug: mediatailor-api-describe-live-source-response-structure
- name: Mediatailor Api Describe Program Request Structure
  property_count: 0
  slug: mediatailor-api-describe-program-request-structure
- name: Mediatailor Api Describe Program Response Structure
  property_count: 11
  slug: mediatailor-api-describe-program-response-structure
- name: Mediatailor Api Describe Source Location Request Structure
  property_count: 0
  slug: mediatailor-api-describe-source-location-request-structure
- name: Mediatailor Api Describe Source Location Response Structure
  property_count: 9
  slug: mediatailor-api-describe-source-location-response-structure
- name: Mediatailor Api Describe Vod Source Request Structure
  property_count: 0
  slug: mediatailor-api-describe-vod-source-request-structure
- name: Mediatailor Api Describe Vod Source Response Structure
  property_count: 7
  slug: mediatailor-api-describe-vod-source-response-structure
- name: Mediatailor Api Get Channel Policy Request Structure
  property_count: 0
  slug: mediatailor-api-get-channel-policy-request-structure
- name: Mediatailor Api Get Channel Policy Response Structure
  property_count: 1
  slug: mediatailor-api-get-channel-policy-response-structure
- name: Mediatailor Api Get Channel Schedule Request Structure
  property_count: 0
  slug: mediatailor-api-get-channel-schedule-request-structure
- name: Mediatailor Api Get Channel Schedule Response Structure
  property_count: 2
  slug: mediatailor-api-get-channel-schedule-response-structure
- name: Mediatailor Api Get Playback Configuration Request Structure
  property_count: 0
  slug: mediatailor-api-get-playback-configuration-request-structure
- name: Mediatailor Api Get Playback Configuration Response Structure
  property_count: 19
  slug: mediatailor-api-get-playback-configuration-response-structure
- name: Mediatailor Api Get Prefetch Schedule Request Structure
  property_count: 0
  slug: mediatailor-api-get-prefetch-schedule-request-structure
- name: Mediatailor Api Get Prefetch Schedule Response Structure
  property_count: 6
  slug: mediatailor-api-get-prefetch-schedule-response-structure
- name: Mediatailor Api Hls Configuration Structure
  property_count: 1
  slug: mediatailor-api-hls-configuration-structure
- name: Mediatailor Api Hls Playlist Settings Structure
  property_count: 1
  slug: mediatailor-api-hls-playlist-settings-structure
- name: Mediatailor Api Http Configuration Structure
  property_count: 1
  slug: mediatailor-api-http-configuration-structure
- name: Mediatailor Api Http Package Configuration Structure
  property_count: 3
  slug: mediatailor-api-http-package-configuration-structure
- name: Mediatailor Api Http Package Configurations Structure
  property_count: 0
  slug: mediatailor-api-http-package-configurations-structure
- name: Mediatailor Api Integer Structure
  property_count: 0
  slug: mediatailor-api-integer-structure
- name: Mediatailor Api List Alerts Request Structure
  property_count: 0
  slug: mediatailor-api-list-alerts-request-structure
- name: Mediatailor Api List Alerts Response Structure
  property_count: 2
  slug: mediatailor-api-list-alerts-response-structure
- name: Mediatailor Api List Channels Request Structure
  property_count: 0
  slug: mediatailor-api-list-channels-request-structure
- name: Mediatailor Api List Channels Response Structure
  property_count: 2
  slug: mediatailor-api-list-channels-response-structure
- name: Mediatailor Api List Live Sources Request Structure
  property_count: 0
  slug: mediatailor-api-list-live-sources-request-structure
- name: Mediatailor Api List Live Sources Response Structure
  property_count: 2
  slug: mediatailor-api-list-live-sources-response-structure
- name: Mediatailor Api List Playback Configurations Request Structure
  property_count: 0
  slug: mediatailor-api-list-playback-configurations-request-structure
- name: Mediatailor Api List Playback Configurations Response Structure
  property_count: 2
  slug: mediatailor-api-list-playback-configurations-response-structure
- name: Mediatailor Api List Prefetch Schedules Request Structure
  property_count: 3
  slug: mediatailor-api-list-prefetch-schedules-request-structure
- name: Mediatailor Api List Prefetch Schedules Response Structure
  property_count: 2
  slug: mediatailor-api-list-prefetch-schedules-response-structure
- name: Mediatailor Api List Source Locations Request Structure
  property_count: 0
  slug: mediatailor-api-list-source-locations-request-structure
- name: Mediatailor Api List Source Locations Response Structure
  property_count: 2
  slug: mediatailor-api-list-source-locations-response-structure
- name: Mediatailor Api List Tags For Resource Request Structure
  property_count: 0
  slug: mediatailor-api-list-tags-for-resource-request-structure
- name: Mediatailor Api List Tags For Resource Response Structure
  property_count: 1
  slug: mediatailor-api-list-tags-for-resource-response-structure
- name: Mediatailor Api List Vod Sources Request Structure
  property_count: 0
  slug: mediatailor-api-list-vod-sources-request-structure
- name: Mediatailor Api List Vod Sources Response Structure
  property_count: 2
  slug: mediatailor-api-list-vod-sources-response-structure
- name: Mediatailor Api Live Pre Roll Configuration Structure
  property_count: 2
  slug: mediatailor-api-live-pre-roll-configuration-structure
- name: Mediatailor Api Live Source Structure
  property_count: 7
  slug: mediatailor-api-live-source-structure
- name: Mediatailor Api Log Configuration For Channel Structure
  property_count: 1
  slug: mediatailor-api-log-configuration-for-channel-structure
- name: Mediatailor Api Log Configuration Structure
  property_count: 1
  slug: mediatailor-api-log-configuration-structure
- name: Mediatailor Api Log Type Structure
  property_count: 0
  slug: mediatailor-api-log-type-structure
- name: Mediatailor Api Log Types Structure
  property_count: 0
  slug: mediatailor-api-log-types-structure
- name: Mediatailor Api Long Structure
  property_count: 0
  slug: mediatailor-api-long-structure
- name: Mediatailor Api Manifest Processing Rules Structure
  property_count: 1
  slug: mediatailor-api-manifest-processing-rules-structure
- name: Mediatailor Api Max Results Structure
  property_count: 0
  slug: mediatailor-api-max-results-structure
- name: Mediatailor Api Message Type Structure
  property_count: 0
  slug: mediatailor-api-message-type-structure
- name: Mediatailor Api Mode Structure
  property_count: 0
  slug: mediatailor-api-mode-structure
- name: Mediatailor Api Operator Structure
  property_count: 0
  slug: mediatailor-api-operator-structure
- name: Mediatailor Api Origin Manifest Type Structure
  property_count: 0
  slug: mediatailor-api-origin-manifest-type-structure
- name: Mediatailor Api Playback Configuration Structure
  property_count: 19
  slug: mediatailor-api-playback-configuration-structure
- name: Mediatailor Api Playback Mode Structure
  property_count: 0
  slug: mediatailor-api-playback-mode-structure
- name: Mediatailor Api Prefetch Consumption Structure
  property_count: 3
  slug: mediatailor-api-prefetch-consumption-structure
- name: Mediatailor Api Prefetch Retrieval Structure
  property_count: 3
  slug: mediatailor-api-prefetch-retrieval-structure
- name: Mediatailor Api Prefetch Schedule Structure
  property_count: 6
  slug: mediatailor-api-prefetch-schedule-structure
- name: Mediatailor Api Put Channel Policy Request Structure
  property_count: 1
  slug: mediatailor-api-put-channel-policy-request-structure
- name: Mediatailor Api Put Channel Policy Response Structure
  property_count: 0
  slug: mediatailor-api-put-channel-policy-response-structure
- name: Mediatailor Api Put Playback Configuration Request Structure
  property_count: 14
  slug: mediatailor-api-put-playback-configuration-request-structure
- name: Mediatailor Api Put Playback Configuration Response Structure
  property_count: 19
  slug: mediatailor-api-put-playback-configuration-response-structure
- name: Mediatailor Api Relative Position Structure
  property_count: 0
  slug: mediatailor-api-relative-position-structure
- name: Mediatailor Api Request Output Item Structure
  property_count: 4
  slug: mediatailor-api-request-output-item-structure
- name: Mediatailor Api Request Outputs Structure
  property_count: 0
  slug: mediatailor-api-request-outputs-structure
- name: Mediatailor Api Response Output Item Structure
  property_count: 5
  slug: mediatailor-api-response-output-item-structure
- name: Mediatailor Api Response Outputs Structure
  property_count: 0
  slug: mediatailor-api-response-outputs-structure
- name: Mediatailor Api Schedule Ad Break Structure
  property_count: 4
  slug: mediatailor-api-schedule-ad-break-structure
- name: Mediatailor Api Schedule Configuration Structure
  property_count: 2
  slug: mediatailor-api-schedule-configuration-structure
- name: Mediatailor Api Schedule Entry Structure
  property_count: 10
  slug: mediatailor-api-schedule-entry-structure
- name: Mediatailor Api Schedule Entry Type Structure
  property_count: 0
  slug: mediatailor-api-schedule-entry-type-structure
- name: Mediatailor Api Secrets Manager Access Token Configuration Structure
  property_count: 3
  slug: mediatailor-api-secrets-manager-access-token-configuration-structure
- name: Mediatailor Api Segment Delivery Configuration Structure
  property_count: 2
  slug: mediatailor-api-segment-delivery-configuration-structure
- name: Mediatailor Api Segmentation Descriptor List Structure
  property_count: 0
  slug: mediatailor-api-segmentation-descriptor-list-structure
- name: Mediatailor Api Segmentation Descriptor Structure
  property_count: 8
  slug: mediatailor-api-segmentation-descriptor-structure
- name: Mediatailor Api Slate Source Structure
  property_count: 2
  slug: mediatailor-api-slate-source-structure
- name: Mediatailor Api Source Location Structure
  property_count: 9
  slug: mediatailor-api-source-location-structure
- name: Mediatailor Api Splice Insert Message Structure
  property_count: 4
  slug: mediatailor-api-splice-insert-message-structure
- name: Mediatailor Api Start Channel Request Structure
  property_count: 0
  slug: mediatailor-api-start-channel-request-structure
- name: Mediatailor Api Start Channel Response Structure
  property_count: 0
  slug: mediatailor-api-start-channel-response-structure
- name: Mediatailor Api Stop Channel Request Structure
  property_count: 0
  slug: mediatailor-api-stop-channel-request-structure
- name: Mediatailor Api Stop Channel Response Structure
  property_count: 0
  slug: mediatailor-api-stop-channel-response-structure
- name: Mediatailor Api String Structure
  property_count: 0
  slug: mediatailor-api-string-structure
- name: Mediatailor Api Tag Resource Request Structure
  property_count: 1
  slug: mediatailor-api-tag-resource-request-structure
- name: Mediatailor Api Tier Structure
  property_count: 0
  slug: mediatailor-api-tier-structure
- name: Mediatailor Api Time Signal Message Structure
  property_count: 1
  slug: mediatailor-api-time-signal-message-structure
- name: Mediatailor Api Transition Structure
  property_count: 5
  slug: mediatailor-api-transition-structure
- name: Mediatailor Api Type Structure
  property_count: 0
  slug: mediatailor-api-type-structure
- name: Mediatailor Api Untag Resource Request Structure
  property_count: 0
  slug: mediatailor-api-untag-resource-request-structure
- name: Mediatailor Api Update Channel Request Structure
  property_count: 2
  slug: mediatailor-api-update-channel-request-structure
- name: Mediatailor Api Update Channel Response Structure
  property_count: 10
  slug: mediatailor-api-update-channel-response-structure
- name: Mediatailor Api Update Live Source Request Structure
  property_count: 1
  slug: mediatailor-api-update-live-source-request-structure
- name: Mediatailor Api Update Live Source Response Structure
  property_count: 7
  slug: mediatailor-api-update-live-source-response-structure
- name: Mediatailor Api Update Program Request Structure
  property_count: 2
  slug: mediatailor-api-update-program-request-structure
- name: Mediatailor Api Update Program Response Structure
  property_count: 11
  slug: mediatailor-api-update-program-response-structure
- name: Mediatailor Api Update Program Schedule Configuration Structure
  property_count: 2
  slug: mediatailor-api-update-program-schedule-configuration-structure
- name: Mediatailor Api Update Program Transition Structure
  property_count: 2
  slug: mediatailor-api-update-program-transition-structure
- name: Mediatailor Api Update Source Location Request Structure
  property_count: 4
  slug: mediatailor-api-update-source-location-request-structure
- name: Mediatailor Api Update Source Location Response Structure
  property_count: 9
  slug: mediatailor-api-update-source-location-response-structure
- name: Mediatailor Api Update Vod Source Request Structure
  property_count: 1
  slug: mediatailor-api-update-vod-source-request-structure
- name: Mediatailor Api Update Vod Source Response Structure
  property_count: 7
  slug: mediatailor-api-update-vod-source-response-structure
- name: Mediatailor Api Vod Source Structure
  property_count: 7
  slug: mediatailor-api-vod-source-structure
jsonld:
- class_count: 120
  name: Amazon Mediatailor Context
  property_count: 162
  slug: amazon-mediatailor-context
- class_count: 154
  name: Amazon Mediatailor Mediatailor Api Context
  property_count: 116
  slug: amazon-mediatailor-mediatailor-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at aws-mcp.us-east-1.api.aws.
  name: AWS MCP Server (covers Amazon MediaTailor)
  slug: aws-mcp-server-covers-amazon-mediatailor
modified: '2026-09-16'
name: Amazon MediaTailor
nav: Providers
network: true
overview: 'Amazon MediaTailor is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Channel API, Channels API, Tags API, and 8 more. Tagged areas include Amazon Web Services, Broadcasting, Media Processing, and Media.


  The Amazon MediaTailor catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon MediaTailor''s developer surface includes CLI, changelog, signup flow, getting-started guide, authentication, developer portal, documentation, and 49 more developer resources.'
plans:
- name: Amazon MediaTailor Plans Pricing
  plan_count: 10
  slug: amazon-mediatailor-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: Amazon MediaTailor Rate Limits
  slug: amazon-mediatailor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon MediaTailor — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-mediatailor-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Amazon MediaTailor API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: amazon-mediatailor-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon MediaTailor API Rules
  rule_count: 25
  severity_counts:
    error: 9
    hint: 0
    info: 5
    warn: 11
  slug: amazon-mediatailor-spectral-rules
score:
  band: exemplar
  composite: 77.2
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
    base: 74.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.23
  coverage:
    artifact_dirs: 48
    catalog_earned: 91.0
    catalog_earned_first_party: 24.0
    catalog_gap: 24.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 78.2
    developer_ergonomics: 75.0
    discoverability: 83.3
    operational_transparency: 71.4
  previous_composite: 77.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/amazon-mediatailor/amazon-mediatailor-2026-06-20T171741.png
security:
- kind: authentication
  name: Amazon MediaTailor Authentication
  slug: amazon-mediatailor-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon MediaTailor Domain Security
  slug: amazon-mediatailor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon MediaTailor Vulnerability Disclosure
  slug: amazon-mediatailor-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon MediaTailor Trust Center
  slug: amazon-mediatailor-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: ad-insertion-setup
  slug: amazon-mediatailor-ad-insertion-setup
  url: https://artifacts.apis.io/amazon-mediatailor/skills/amazon-mediatailor-ad-insertion-setup.md
- name: channel-assembly
  slug: amazon-mediatailor-channel-assembly
  url: https://artifacts.apis.io/amazon-mediatailor/skills/amazon-mediatailor-channel-assembly.md
slug: amazon-mediatailor
tags:
- Amazon Web Services
- Broadcasting
- Media Processing
- Media
use_cases:
- description: Insert targeted ads into video-on-demand content for revenue generation.
  name: VOD Monetization
- description: Replace live ad markers with personalized ads during live events.
  name: Live Stream Advertising
- description: Build free ad-supported streaming TV channels from VOD libraries.
  name: FAST Channel Creation
- description: Deliver personalized ad experiences to individual viewers at scale.
  name: Addressable Advertising
website: https://aws.amazon.com/mediatailor/
---
