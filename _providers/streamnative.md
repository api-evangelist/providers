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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: StreamNative Agentic Access
  operation_count: 59
  slug: streamnative-agentic-access
  summary_line: 59 operations · 32 acting
api_count: 20
apis:
- baseURL: https://api.streamnative.cloud
  baseurl_source: declared
  description: The cloudStreamnativeIo_v1alpha1 API from StreamNative — 20 operation(s) for cloudstreamnativeio_v1alpha1.
  name: StreamNative Cloud Streamnative Io V1alpha1 API
  phrasing_intents:
  - id: listCloudStreamnativeIoV1alpha1NamespacedAPIKey
    intent: List API keys in a namespace
    question: Which API keys are issued in my namespace?
  - id: readCloudStreamnativeIoV1alpha1NamespacedAPIKey
    intent: Get an API key
    question: What are the details of one API key?
  - id: replaceCloudStreamnativeIoV1alpha1NamespacedAPIKey
    intent: Replace an API key
    question: How do I overwrite an API key's spec?
  - id: deleteCloudStreamnativeIoV1alpha1NamespacedAPIKey
    intent: Delete an API key
    question: How do I revoke an API key?
  - id: patchCloudStreamnativeIoV1alpha1NamespacedAPIKey
    intent: Patch an API key
    question: Can I rotate an API key's secret without replacing it?
  - id: listCloudStreamnativeIoV1alpha1NamespacedCloudConnection
    intent: List cloud connections in a namespace
    question: Which cloud connections exist in my namespace?
  - id: readCloudStreamnativeIoV1alpha1NamespacedCloudConnection
    intent: Get a cloud connection
    question: What are the details of one cloud connection?
  - id: replaceCloudStreamnativeIoV1alpha1NamespacedCloudConnection
    intent: Replace a cloud connection
    question: How do I overwrite a cloud connection's spec?
  phrasing_ops: 48
  slug: streamnative-cloudstreamnativeio-v1alpha1-api
- baseURL: https://api.streamnative.cloud
  baseurl_source: declared
  description: The ksn-consumer-group API from StreamNative — 4 operation(s) for ksn-consumer-group.
  name: StreamNative Ksn Consumer Group API
  phrasing_intents:
  - id: listConsumerGroups
    intent: List consumer groups in the cluster
    question: Which consumer groups exist in my Kafka cluster?
  - id: getConsumerGroupLags
    intent: Get consumer lag for a group
    question: How far behind are the consumers in a group?
  - id: listConsumerGroupsSpecifiedByTheConsumerGroupId
    intent: Get a consumer group's details
    question: What state is a particular consumer group in?
  - id: listConsumersBySpecifiedConsumerGroup
    intent: List consumers in a group
    question: Which consumers are members of a consumer group?
  phrasing_ops: 4
  slug: streamnative-ksn-consumer-group-api
- baseURL: https://api.streamnative.cloud
  baseurl_source: declared
  description: The ksn-topics API from StreamNative — 5 operation(s) for ksn-topics.
  name: StreamNative Ksn Topics API
  phrasing_intents:
  - id: listTopics
    intent: List topics in a namespace
    question: Which topics exist in my Kafka namespace?
  - id: createTopic
    intent: Create a Kafka topic
    question: How do I create a new topic with a given number of partitions?
  - id: getTopic
    intent: Get a topic's configuration
    question: What is the replication factor and partition count of a topic?
  - id: deleteTopic
    intent: Delete a topic
    question: How do I permanently delete a topic and its data?
  - id: getTopicMessages
    intent: Read messages from a topic
    question: How do I read messages from a topic starting at a given offset?
  - id: produceRecords
    intent: Produce records to a topic
    question: How do I send messages to a Kafka topic?
  - id: unloadTopic
    intent: Unload a topic from memory
    question: How do I free memory used by a topic that isn't being read?
  phrasing_ops: 7
  slug: streamnative-ksn-topics-api
artifact_total: 40
common:
- group: commercial
  href: https://artifacts.apis.io/streamnative/finops/streamnative-finops.yml
  title: ''
  type: FinOps
  url: finops/streamnative-finops.yml
- group: build
  href: https://artifacts.apis.io/streamnative/integrations/streamnative-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/streamnative-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/streamnative/capabilities/streamnative-capability-edges.yml
  title: StreamNative Business Capability Map
  type: CapabilityMap
  url: capabilities/streamnative-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/streamnative/agentic-access/streamnative-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streamnative-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/streamnative/plans/streamnative-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streamnative-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/streamnative/rules/streamnative-rules.yml
  title: ''
  type: Spectral
  url: rules/streamnative-rules.yml
- group: design
  href: https://artifacts.apis.io/streamnative/json-ld/streamnative-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/streamnative-context.jsonld
- group: design
  href: https://artifacts.apis.io/streamnative/vocabulary/streamnative-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/streamnative-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/streamnative/data-model/streamnative-data-model.yml
  title: ''
  type: DataModel
  url: data-model/streamnative-data-model.yml
- group: auth
  href: https://artifacts.apis.io/streamnative/authentication/streamnative-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streamnative-authentication.yml
- group: design
  href: https://artifacts.apis.io/streamnative/errors/streamnative-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/streamnative-problem-types.yml
- group: design
  href: https://artifacts.apis.io/streamnative/conformance/streamnative-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streamnative-conformance.yml
- group: agent
  href: https://artifacts.apis.io/streamnative/llms/streamnative-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streamnative-llms.txt
- group: other
  href: https://artifacts.apis.io/streamnative/a2a/streamnative-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/streamnative-a2a.yml
- group: agent
  href: https://artifacts.apis.io/streamnative/mcp/streamnative-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/streamnative-mcp.yml
- group: agent
  href: https://artifacts.apis.io/streamnative/well-known/streamnative-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/streamnative-well-known.yml
- group: other
  href: https://artifacts.apis.io/streamnative/hosts/streamnative-hosts.yml
  title: ''
  type: Hosts
  url: hosts/streamnative-hosts.yml
- group: other
  href: https://artifacts.apis.io/streamnative/vendors/streamnative-vendors.yml
  title: ''
  type: Vendors
  url: vendors/streamnative-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.streamnative.io/
- group: company
  title: ''
  type: Newsroom
  url: https://streamnative.io/news
- group: auth
  href: https://artifacts.apis.io/streamnative/security/streamnative-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamnative-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streamnative.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.streamnative.io/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.streamnative.io/api-references/cloudapi/cloud-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.streamnative.io/cloud/get-started/quickstart-kafka
- group: operate
  title: ''
  type: Support
  url: https://support.streamnative.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.streamnative.io/
- group: company
  title: ''
  type: Blog
  url: https://streamnative.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/streamnative
- group: commercial
  title: ''
  type: Pricing
  url: https://streamnative.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.streamnative.cloud/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streamnative.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streamnative.io/privacy
- group: commercial
  href: https://artifacts.apis.io/streamnative/terms/streamnative-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/streamnative-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/streamnative/privacy/streamnative-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/streamnative-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/streamnative/eligibility/streamnative-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/streamnative-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/streamnative/ai-preferences/streamnative-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/streamnative-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/streamnative/streamnative-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/streamnative/dataplusagent-hackathon-tutorial
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.streamnative.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.streamnative.io/.well-known/skills/index.json
created: '2026-10-13'
description: StreamNative is the company founded by the original creators of Apache Pulsar, offering StreamNative Cloud - a managed data streaming platform that runs Apache Pulsar and Apache Kafka-compatible (Kafka protocol) clusters as Serverless, Dedicated, BYOC and self-managed Private Cloud deployments, with Lakehouse storage integration, connectors and Pulsar Functions. It publishes a Kubernetes-style Cloud API at api.streamnative.cloud for managing API keys, service accounts, Pulsar instances, clusters and gateways, a Kafka REST API, and an MCP server.
finops:
- has_sources: true
  method: derived
  name: StreamNative Finops
  primary_unit: ''
  service_category: ''
  slug: streamnative-finops
  template: true
image: https://streamnative.io/imgs/og-default.webp
json_schemas:
- name: cloud.v1alpha1.APIKeyList
  property_count: 4
  slug: streamnative-cloud-v1alpha1-apikey-list
- name: cloud.v1alpha1.APIKey
  property_count: 5
  slug: streamnative-cloud-v1alpha1-apikey
- name: cloud.v1alpha1.CloudConnectionList
  property_count: 4
  slug: streamnative-cloud-v1alpha1-cloud-connection-list
- name: cloud.v1alpha1.CloudConnection
  property_count: 5
  slug: streamnative-cloud-v1alpha1-cloud-connection
- name: cloud.v1alpha1.CloudEnvironmentList
  property_count: 4
  slug: streamnative-cloud-v1alpha1-cloud-environment-list
- name: cloud.v1alpha1.CloudEnvironment
  property_count: 5
  slug: streamnative-cloud-v1alpha1-cloud-environment
- name: cloud.v1alpha1.PulsarClusterList
  property_count: 4
  slug: streamnative-cloud-v1alpha1-pulsar-cluster-list
- name: cloud.v1alpha1.PulsarCluster
  property_count: 5
  slug: streamnative-cloud-v1alpha1-pulsar-cluster
- name: cloud.v1alpha1.PulsarGatewayList
  property_count: 4
  slug: streamnative-cloud-v1alpha1-pulsar-gateway-list
- name: cloud.v1alpha1.PulsarGateway
  property_count: 5
  slug: streamnative-cloud-v1alpha1-pulsar-gateway
- name: cloud.v1alpha1.PulsarInstanceList
  property_count: 4
  slug: streamnative-cloud-v1alpha1-pulsar-instance-list
- name: cloud.v1alpha1.PulsarInstance
  property_count: 5
  slug: streamnative-cloud-v1alpha1-pulsar-instance
- name: cloud.v1alpha1.SecretList
  property_count: 4
  slug: streamnative-cloud-v1alpha1-secret-list
- name: cloud.v1alpha1.Secret
  property_count: 10
  slug: streamnative-cloud-v1alpha1-secret
- name: cloud.v1alpha1.ServiceAccountBindingList
  property_count: 4
  slug: streamnative-cloud-v1alpha1-service-account-binding-list
- name: cloud.v1alpha1.ServiceAccountBinding
  property_count: 5
  slug: streamnative-cloud-v1alpha1-service-account-binding
- name: cloud.v1alpha1.ServiceAccountList
  property_count: 4
  slug: streamnative-cloud-v1alpha1-service-account-list
- name: cloud.v1alpha1.ServiceAccount
  property_count: 5
  slug: streamnative-cloud-v1alpha1-service-account
- name: cloud.v1alpha1.UserList
  property_count: 4
  slug: streamnative-cloud-v1alpha1-user-list
- name: cloud.v1alpha1.User
  property_count: 5
  slug: streamnative-cloud-v1alpha1-user
- name: io.k8s.apimachinery.pkg.apis.meta.v1.Patch
  property_count: 0
  slug: streamnative-io-k8s-apimachinery-pkg-apis-meta-v1-patch
- name: io.k8s.apimachinery.pkg.apis.meta.v1.Status
  property_count: 8
  slug: streamnative-io-k8s-apimachinery-pkg-apis-meta-v1-status
- name: KafkaConsumerGroupList
  property_count: 3
  slug: streamnative-kafka-consumer-group-list
- name: KafkaConsumerGroup
  property_count: 7
  slug: streamnative-kafka-consumer-group
- name: KafkaConsumerLagList
  property_count: 3
  slug: streamnative-kafka-consumer-lag-list
- name: KafkaConsumerList
  property_count: 3
  slug: streamnative-kafka-consumer-list
- name: KafkaTopicList
  property_count: 3
  slug: streamnative-kafka-topic-list
- name: TopicMessageEventDTO
  property_count: 4
  slug: streamnative-topic-message-event-dto
jsonld:
- class_count: 101
  name: Streamnative Context
  property_count: 200
  slug: streamnative-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.streamnative.io.
  name: StreamNative MCP Servers
  slug: streamnative-mcp-servers
modified: '2026-10-13'
name: StreamNative
nav: Providers
network: true
overview: 'StreamNative publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Cloud Streamnative Io V1alpha1 API, Ksn Consumer Group API, and Ksn Topics API. Tagged areas include Company, Data Streaming, Apache Pulsar, Apache Kafka, and Messaging.


  The StreamNative catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StreamNative''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: StreamNative Plans Pricing
  plan_count: 3
  slug: streamnative-plans-pricing
- name: StreamNative Price Estimates
  plan_count: 0
  slug: streamnative-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: StreamNative API Rules
  rule_count: 47
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 12
  slug: streamnative-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.55
  coverage:
    artifact_dirs: 36
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 52.8
    discoverability: 81.7
    operational_transparency: 4.8
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/streamnative/streamnative-2026-11-03T143922.png
security:
- kind: authentication
  name: StreamNative Authentication
  slug: streamnative-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: StreamNative Domain Security
  slug: streamnative-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: streamnative
tags:
- Company
- Data Streaming
- Apache Pulsar
- Apache Kafka
- Messaging
- Event Streaming
- Cloud
website: https://streamnative.io
---
