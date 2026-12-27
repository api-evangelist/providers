---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 17.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Apache EventMesh Agentic Access
  operation_count: 10
  slug: apache-event-mesh-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- description: Event-driven messaging via TCP, HTTP, and gRPC protocols. Events follow the CloudEvents specification. Supports pub-sub, request-reply, and broadcast messaging patterns.
  name: Apache EventMesh Messaging API
  slug: eventmesh-messaging-api
- baseURL: http://localhost:10106
  baseurl_source: declared
  description: The Client API from Apache EventMesh — 1 operation(s) for client.
  name: Apache EventMesh Client API
  slug: apache-event-mesh-client-api
- baseURL: http://localhost:10106
  baseurl_source: declared
  description: The Event API from Apache EventMesh — 2 operation(s) for event.
  name: Apache EventMesh Event API
  slug: apache-event-mesh-event-api
- baseURL: http://localhost:10106
  baseurl_source: declared
  description: The Monitoring API from Apache EventMesh — 2 operation(s) for monitoring.
  name: Apache EventMesh Monitoring API
  slug: apache-event-mesh-monitoring-api
- baseURL: http://localhost:10106
  baseurl_source: declared
  description: The Registry API from Apache EventMesh — 1 operation(s) for registry.
  name: Apache EventMesh Registry API
  slug: apache-event-mesh-registry-api
- baseURL: http://localhost:10106
  baseurl_source: declared
  description: The Subscription API from Apache EventMesh — 1 operation(s) for subscription.
  name: Apache EventMesh Subscription API
  slug: apache-event-mesh-subscription-api
- baseURL: http://localhost:10106
  baseurl_source: declared
  description: The Topic API from Apache EventMesh — 3 operation(s) for topic.
  name: Apache EventMesh Topic API
  slug: apache-event-mesh-topic-api
artifact_total: 56
asyncapis:
- description: Apache EventMesh provides event-driven messaging via multiple protocols including TCP, HTTP, and gRPC. Events follow the CloudEvents specification. EventMesh decouples event producers and consumers, s
  name: Apache EventMesh Messaging API
  slug: eventmesh-messaging
collections:
- collection_type: open
  name: Apache EventMesh Admin Client API
  slug: open-apache-event-mesh-client-api
- collection_type: open
  name: Apache EventMesh Admin Client Event API
  slug: open-apache-event-mesh-event-api
- collection_type: open
  name: Apache EventMesh Admin Client Monitoring API
  slug: open-apache-event-mesh-monitoring-api
- collection_type: open
  name: Apache EventMesh Admin Client Registry API
  slug: open-apache-event-mesh-registry-api
- collection_type: open
  name: Apache EventMesh Admin Client Subscription API
  slug: open-apache-event-mesh-subscription-api
- collection_type: open
  name: Apache EventMesh Admin Client Topic API
  slug: open-apache-event-mesh-topic-api
- collection_type: open
  name: Apache EventMesh Admin API
  slug: open-eventmesh-admin
common:
- group: commercial
  href: https://artifacts.apis.io/apache-event-mesh/plans/apache-event-mesh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-event-mesh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-event-mesh/rate-limits/apache-event-mesh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-event-mesh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-event-mesh/finops/apache-event-mesh-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-event-mesh-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/eventmesh/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/eventmesh/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/eventmesh/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-event-mesh/agentic-access/apache-event-mesh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-event-mesh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-event-mesh/security/apache-event-mesh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-event-mesh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-event-mesh/security/apache-event-mesh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-event-mesh-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://eventmesh.apache.org/docs/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://eventmesh.apache.org/docs/instruction/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/eventmesh
- group: company
  title: ''
  type: Blog
  url: https://eventmesh.apache.org/blog
- group: operate
  title: ''
  type: Support
  url: https://eventmesh.apache.org/community
- group: design
  href: https://artifacts.apis.io/apache-event-mesh/rules/apache-event-mesh-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-event-mesh-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-event-mesh/vocabulary/apache-event-mesh-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-event-mesh-vocabulary.yaml
created: '2026-03-26'
description: Apache EventMesh is a dynamic event-driven application runtime used to decouple the application and backend middleware layer, providing a serverless platform for building distributed event-driven architectures with support for CloudEvents and multiple messaging protocols including HTTP, TCP, and gRPC.
examples:
- key_count: 2
  name: Eventmesh Admin Api Response Example
  slug: eventmesh-admin-api-response-example
- key_count: 8
  name: Eventmesh Admin Client Example
  slug: eventmesh-admin-client-example
- key_count: 10
  name: Eventmesh Admin Cloud Event Example
  slug: eventmesh-admin-cloud-event-example
- key_count: 4
  name: Eventmesh Admin Subscription Example
  slug: eventmesh-admin-subscription-example
features:
- description: Native CloudEvents specification support for standardized event envelopes across all messaging protocols.
  name: CloudEvents Support
- description: Support for HTTP, TCP, and gRPC messaging protocols enabling flexible client connectivity.
  name: Multi-Protocol Messaging
- description: Publish-subscribe messaging pattern with topic-based routing for event-driven architectures.
  name: Pub-Sub Messaging
- description: Synchronous request-reply messaging over asynchronous infrastructure for RPC-style interactions.
  name: Request-Reply Pattern
- description: Durable event storage with replay capability for reliable event delivery and audit trails.
  name: Event Store
- description: Event-driven workflow engine for coordinating distributed business processes and sagas.
  name: Workflow Orchestration
- description: Pluggable connector model supporting Kafka, RocketMQ, Pulsar, and other messaging backends.
  name: Multi-Runtime Support
finops:
- has_sources: false
  method: generated
  name: Apache EventMesh Finops
  primary_unit: request
  service_category: API
  slug: apache-event-mesh-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-event-mesh.png
integrations:
- description: Kafka connector for event streaming with durable storage and consumer groups.
  name: Apache Kafka
- description: RocketMQ connector for high-throughput message queueing and topic management.
  name: Apache RocketMQ
- description: Pulsar connector for multi-tenant event streaming with geo-replication.
  name: Apache Pulsar
- description: Cloud-native deployment on Kubernetes with operator support for cluster management.
  name: Kubernetes
json_schemas:
- name: ApiResponse
  property_count: 2
  slug: apache-event-mesh-api-response
- name: Client
  property_count: 8
  slug: apache-event-mesh-client
- name: Subscription
  property_count: 4
  slug: apache-event-mesh-subscription
- name: CloudEvents v1.0
  property_count: 10
  slug: cloudevent
- name: ApiResponse
  property_count: 2
  slug: eventmesh-admin-api-response
- name: Client
  property_count: 8
  slug: eventmesh-admin-client
- name: CloudEvent
  property_count: 10
  slug: eventmesh-admin-cloud-event
- name: Subscription
  property_count: 4
  slug: eventmesh-admin-subscription
json_structures:
- name: Eventmesh Admin Api Response Structure
  property_count: 2
  slug: eventmesh-admin-api-response-structure
- name: Eventmesh Admin Client Structure
  property_count: 8
  slug: eventmesh-admin-client-structure
- name: Eventmesh Admin Cloud Event Structure
  property_count: 10
  slug: eventmesh-admin-cloud-event-structure
- name: Eventmesh Admin Subscription Structure
  property_count: 4
  slug: eventmesh-admin-subscription-structure
jsonld:
- class_count: 5
  name: Apache Event Mesh Admin Context
  property_count: 21
  slug: apache-event-mesh-admin-context
layout: provider
modified: '2026-05-19'
name: Apache EventMesh
nav: Providers
network: true
overview: 'Apache EventMesh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Messaging API, Client API, Event API, and 4 more. Tagged areas include Apache, CloudEvents, Event-Driven, Messaging, and Open Source.


  The Apache EventMesh catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Apache EventMesh''s developer surface includes documentation, getting-started guide, engineering blog, support, and 15 more developer resources.'
plans:
- name: Apache EventMesh Plans Pricing
  plan_count: 3
  slug: apache-event-mesh-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Apache EventMesh Rate Limits
  slug: apache-event-mesh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 29
  extends:
  - spectral:asyncapi
  name: Apache EventMesh — asyncapi rules
  rule_count: 2
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 2
  slug: apache-event-mesh-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache EventMesh — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: apache-event-mesh-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Apache EventMesh API Rules
  rule_count: 14
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 9
  slug: apache-event-mesh-spectral-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: 3.3
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.4
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 55.5
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 65.0
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-event-mesh/apache-event-mesh-2026-06-20T172059.png
security:
- kind: domain-security
  name: Apache EventMesh Domain Security
  slug: apache-event-mesh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache EventMesh Vulnerability Disclosure
  slug: apache-event-mesh-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-event-mesh
tags:
- Apache
- CloudEvents
- Event-Driven
- Messaging
- Open Source
- Pub/Sub
- Serverless
use_cases:
- description: Decouple microservices through asynchronous event-driven communication reducing direct service dependencies.
  name: Microservices Decoupling
- description: Build scalable event streaming pipelines with durable delivery and replay capabilities.
  name: Event Streaming Pipelines
- description: Orchestrate distributed business processes using event-driven saga and choreography patterns.
  name: Distributed Workflows
- description: Ingest and process high-volume IoT device events through standardized CloudEvents format.
  name: IoT Event Ingestion
website: https://www.apache.org/
---
