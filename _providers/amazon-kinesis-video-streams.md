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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Amazon Kinesis Video Streams Agentic Access
  operation_count: 32
  slug: amazon-kinesis-video-streams-agentic-access
  summary_line: 32 operations · 25 acting
api_count: 3
apis:
- baseURL: https://kinesisvideo.amazonaws.com
  baseurl_source: declared
  description: WebRTC signaling channel management
  name: Amazon Kinesis Video Streams Signaling Channels API
  phrasing_intents:
  - id: CreateSignalingChannel
    intent: Create a signaling channel
    question: How do I set up a signaling channel for WebRTC video calls?
  - id: DeleteSignalingChannel
    intent: Delete a signaling channel
    question: How do I delete a signaling channel I no longer need?
  - id: DescribeSignalingChannel
    intent: Describe a signaling channel
    question: What are the details of a signaling channel?
  - id: ListSignalingChannels
    intent: List signaling channels
    question: Which signaling channels exist in my account?
  phrasing_ops: 4
  slug: amazon-kinesis-video-streams-signaling-channels-api
- baseURL: https://kinesisvideo.amazonaws.com
  baseurl_source: declared
  description: Video stream management
  name: Amazon Kinesis Video Streams API
  phrasing_intents:
  - id: CreateStream
    intent: Create a Kinesis video stream
    question: How do I create a video stream for live camera feeds?
  - id: DeleteStream
    intent: Delete a Kinesis video stream
    question: How do I permanently delete a video stream?
  - id: DescribeStream
    intent: Describe a Kinesis video stream
    question: What are the current details of a video stream?
  - id: ListStreams
    intent: List Kinesis video streams
    question: Which video streams exist in my account?
  - id: UpdateStream
    intent: Update a Kinesis video stream's metadata
    question: How do I change the device name or media type on an existing stream?
  phrasing_ops: 5
  slug: amazon-kinesis-video-streams-streams-api
- baseURL: https://kinesisvideo.amazonaws.com
  baseurl_source: declared
  description: The Kinesis Video Streams Operations API from Amazon Kinesis Video Streams — 23 operation(s) for kinesis video streams operations.
  name: Amazon Kinesis Video Streams Kinesis Video Streams Operations API
  phrasing_intents:
  - id: DeleteEdgeConfiguration
    intent: Delete a stream's edge configuration
    question: How do I delete the edge configuration from a Kinesis video stream?
  - id: DescribeEdgeConfiguration
    intent: Describe a stream's edge configuration
    question: Is my stream's edge configuration in sync with the edge agent?
  - id: DescribeImageGenerationConfiguration
    intent: Get a stream's image generation config
    question: How do I see the image generation settings for a Kinesis video stream?
  - id: DescribeMappedResourceConfiguration
    intent: Describe a stream's mapped resource
    question: What mapped resource configuration is attached to a stream?
  - id: DescribeMediaStorageConfiguration
    intent: Describe a channel's media storage config
    question: Is media stored for a channel's stream?
  - id: DescribeNotificationConfiguration
    intent: Get a stream's notification config
    question: How do I see the notification settings for a Kinesis video stream?
  - id: DescribeStreamStorageConfiguration
    intent: Describe a stream's storage config
    question: What storage configuration does a Kinesis video stream have?
  - id: GetDataEndpoint
    intent: Get a stream's read or write endpoint
    question: How do I get an endpoint to read from or write to a Kinesis video stream?
  phrasing_ops: 34
  slug: amazon-kinesis-video-streams-operations-api
artifact_total: 45
collections:
- collection_type: postman
  name: Amazon Kinesis Video Streams Signaling Channels API
  slug: postman-amazon-kinesis-video-streams-signaling-channels-api
- collection_type: postman
  name: Amazon Kinesis Video Signaling Channels Streams API
  slug: postman-amazon-kinesis-video-streams-streams-api
- collection_type: open
  name: Amazon Kinesis Video Streams Signaling Channels API
  slug: open-amazon-kinesis-video-streams-signaling-channels-api
- collection_type: open
  name: Amazon Kinesis Video Signaling Channels Streams API
  slug: open-amazon-kinesis-video-streams-streams-api
- collection_type: open
  name: Amazon Kinesis Video Streams API
  slug: open-amazon-kinesis-video-streams
common:
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/rules/amazon-kinesis-video-streams-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-kinesis-video-streams-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/rules/amazon-kinesis-video-streams-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-kinesis-video-streams-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/rules/amazon-kinesis-video-streams-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-kinesis-video-streams-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/vocabulary/amazon-kinesis-video-streams-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-kinesis-video-streams-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/data-model/amazon-kinesis-video-streams-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-kinesis-video-streams-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/changelog/amazon-kinesis-video-streams-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-kinesis-video-streams-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/conventions/amazon-kinesis-video-streams-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-kinesis-video-streams-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/lifecycle/amazon-kinesis-video-streams-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-kinesis-video-streams-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/errors/amazon-kinesis-video-streams-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-kinesis-video-streams-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/conformance/amazon-kinesis-video-streams-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-kinesis-video-streams-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/llms/amazon-kinesis-video-streams-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-kinesis-video-streams-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/well-known/amazon-kinesis-video-streams-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-kinesis-video-streams-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/well-known/amazon-kinesis-video-streams-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-kinesis-video-streams-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/hosts/amazon-kinesis-video-streams-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-kinesis-video-streams-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/vendors/amazon-kinesis-video-streams-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-kinesis-video-streams-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/packages/amazon-kinesis-video-streams-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-kinesis-video-streams-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/packages/amazon-kinesis-video-streams-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-kinesis-video-streams-packages.yml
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
  title: ''
  type: Pricing
  url: https://aws.amazon.com/kinesis/video-streams/pricing/
- group: operate
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/rate-limits/amazon-kinesis-video-streams-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-kinesis-video-streams-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/finops/amazon-kinesis-video-streams-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-kinesis-video-streams-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/plans/amazon-kinesis-video-streams-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-kinesis-video-streams-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/kinesis/video-streams/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-kinesis-video-streams/overview
- group: agent
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/agentic-access/amazon-kinesis-video-streams-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-kinesis-video-streams-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/security/amazon-kinesis-video-streams-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-kinesis-video-streams-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/security/amazon-kinesis-video-streams-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-kinesis-video-streams-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/security/amazon-kinesis-video-streams-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-kinesis-video-streams-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/authentication/amazon-kinesis-video-streams-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-kinesis-video-streams-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/kinesis/video-streams/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/kinesisvideostreams/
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/kinesisvideo/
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
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/rules/amazon-kinesis-video-streams-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-kinesis-video-streams-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/vocabulary/amazon-kinesis-video-streams-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-kinesis-video-streams-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/terms/amazon-kinesis-video-streams-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-kinesis-video-streams-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/privacy/amazon-kinesis-video-streams-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-kinesis-video-streams-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/amazon-kinesis-video-streams/ai-preferences/amazon-kinesis-video-streams-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-kinesis-video-streams-ai-preferences.yml
created: '2026-03-16'
description: Amazon Kinesis Video Streams makes it easy to securely stream video from connected devices to AWS for analytics, machine learning, playback, and other processing. It automatically provisions and elastically scales all the infrastructure needed to ingest streaming video data from millions of devices.
examples:
- key_count: 5
  name: Amazon Kinesis Video Streams Channel Example
  slug: amazon-kinesis-video-streams-channel-example
- key_count: 5
  name: Amazon Kinesis Video Streams Stream Example
  slug: amazon-kinesis-video-streams-stream-example
features:
- description: Stores, encrypts, and indexes video data in streams and allows access to data through APIs.
  name: Durable Video Storage
- description: Provides signaling and relay services for two-way real-time media streaming between WebRTC-enabled devices.
  name: WebRTC Support
- description: Integrates with Amazon Rekognition Video for real-time computer vision and object detection.
  name: ML Integration
- description: Automatically provisions and elastically scales infrastructure to ingest video from millions of devices.
  name: Scalable Ingestion
- description: Supports live and on-demand playback with HLS streaming.
  name: Playback
finops:
- has_sources: true
  method: derived
  name: Amazon Kinesis Video Streams Finops
  primary_unit: gb ingested
  service_category: ''
  slug: amazon-kinesis-video-streams-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-kinesis-video-streams.png
integrations:
- description: Analyze streaming video with computer vision for object and face detection.
  name: Amazon Rekognition
- description: Connect IoT cameras and devices to stream video to Amazon Kinesis Video Streams.
  name: AWS IoT Core
- description: Use video data for machine learning model training and inference.
  name: Amazon SageMaker
json_schemas:
- name: Channel
  property_count: 5
  slug: amazon-kinesis-video-streams-channel
- name: DescribeEdgeConfigurationOutput
  property_count: 8
  slug: amazon-kinesis-video-streams-describe-edge-configuration-output
- name: GetDASHStreamingSessionURLInput
  property_count: 8
  slug: amazon-kinesis-video-streams-get-dashstreaming-session-urlinput
- name: GetHLSStreamingSessionURLInput
  property_count: 9
  slug: amazon-kinesis-video-streams-get-hlsstreaming-session-urlinput
- name: GetImagesInput
  property_count: 12
  slug: amazon-kinesis-video-streams-get-images-input
- name: StartEdgeConfigurationUpdateOutput
  property_count: 7
  slug: amazon-kinesis-video-streams-start-edge-configuration-update-output
- name: Stream
  property_count: 5
  slug: amazon-kinesis-video-streams-stream
- name: UpdateDataRetentionInput
  property_count: 5
  slug: amazon-kinesis-video-streams-update-data-retention-input
json_structures:
- name: Amazon Kinesis Video Streams Channel Structure
  property_count: 5
  slug: amazon-kinesis-video-streams-channel-structure
- name: Amazon Kinesis Video Streams Stream Structure
  property_count: 5
  slug: amazon-kinesis-video-streams-stream-structure
jsonld:
- class_count: 2
  name: Amazon Kinesis Video Streams Context
  property_count: 7
  slug: amazon-kinesis-video-streams-context
layout: provider
modified: '2026-09-16'
name: Amazon Kinesis Video Streams
nav: Providers
network: true
overview: 'Amazon Kinesis Video Streams is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Signaling Channels API, Kinesis Video Streams Operations API, and 1 more. Tagged areas include Amazon Web Services, IoT, Machine Learning, Media, and Video Streaming.


  The Amazon Kinesis Video Streams catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Kinesis Video Streams'' developer surface includes changelog, getting-started guide, pricing, authentication, developer portal, documentation, support, and 41 more developer resources.'
plans:
- name: Amazon Kinesis Video Streams Plans Pricing
  plan_count: 5
  slug: amazon-kinesis-video-streams-plans-pricing
- name: Amazon Kinesis Video Streams Price Estimates
  plan_count: 0
  slug: amazon-kinesis-video-streams-price-estimates
random_paper: 1
rate_limits:
- limit_count: 29
  name: Amazon Kinesis Video Streams Rate Limits
  slug: amazon-kinesis-video-streams-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Kinesis Video Streams — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-kinesis-video-streams-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Amazon Kinesis Video Streams API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: amazon-kinesis-video-streams-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon Kinesis Video Streams API Rules
  rule_count: 24
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 15
  slug: amazon-kinesis-video-streams-spectral-rules
score:
  band: exemplar
  composite: 75.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 72.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.33
  coverage:
    artifact_dirs: 43
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 77.0
    developer_ergonomics: 61.6
    discoverability: 91.1
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.3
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
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-kinesis-video-streams/amazon-kinesis-video-streams-2026-06-20T171720.png
security:
- kind: authentication
  name: Amazon Kinesis Video Streams Authentication
  slug: amazon-kinesis-video-streams-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Kinesis Video Streams Domain Security
  slug: amazon-kinesis-video-streams-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Kinesis Video Streams Vulnerability Disclosure
  slug: amazon-kinesis-video-streams-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Kinesis Video Streams Trust Center
  slug: amazon-kinesis-video-streams-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-kinesis-video-streams
tags:
- Amazon Web Services
- IoT
- Machine Learning
- Media
- Video Streaming
use_cases:
- description: Stream video from security cameras for real-time monitoring and alerts.
  name: Smart Home Security
- description: Monitor manufacturing processes and equipment with video analytics.
  name: Industrial Monitoring
- description: Ingest sensor and video streams from autonomous vehicles for ML model training.
  name: Autonomous Vehicles
- description: Deliver live video streams to viewers with low latency using WebRTC.
  name: Live Video Streaming
website: https://aws.amazon.com/kinesis/video-streams/
---
