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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Strimzi Agentic Access
  operation_count: 14
  slug: strimzi-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- description: The Strimzi Operator API is expressed through Kubernetes Custom Resource Definitions (CRDs). Operators are controlled by creating and modifying Kafka, KafkaTopic, KafkaUser, KafkaConnect, KafkaMirrorM
  name: Strimzi Operator API
  slug: strimzi-operator-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Endpoints for managing consumer groups and consuming messages from Kafka topics via HTTP long-polling.
  name: Strimzi Consumer API
  slug: strimzi-consumer-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Endpoints for producing (sending) messages to Kafka topics via HTTP. Supports JSON and binary message formats.
  name: Strimzi Producer API
  slug: strimzi-producer-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Endpoints for seeking consumer positions within topic partitions.
  name: Strimzi Seek API
  slug: strimzi-seek-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Endpoints for querying Kafka topic metadata including partition counts, offsets, and configuration.
  name: Strimzi Topics API
  slug: strimzi-topics-api
artifact_total: 22
collections:
- collection_type: open
  name: Strimzi Kafka Bridge REST Consumer API
  slug: open-strimzi-consumer-api
- collection_type: open
  name: Strimzi Kafka Bridge REST API
  slug: open-strimzi-kafka-bridge
- collection_type: open
  name: Strimzi Kafka Bridge REST Consumer Producer API
  slug: open-strimzi-producer-api
- collection_type: open
  name: Strimzi Kafka Bridge REST Consumer Seek API
  slug: open-strimzi-seek-api
- collection_type: open
  name: Strimzi Kafka Bridge REST Consumer Topics API
  slug: open-strimzi-topics-api
common:
- group: commercial
  href: https://artifacts.apis.io/strimzi/plans/strimzi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strimzi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/strimzi/rate-limits/strimzi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/strimzi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/strimzi/finops/strimzi-finops.yml
  title: ''
  type: FinOps
  url: finops/strimzi-finops.yml
- group: agent
  href: https://artifacts.apis.io/strimzi/agentic-access/strimzi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/strimzi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/strimzi/security/strimzi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strimzi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/strimzi
- group: company
  title: ''
  type: Website
  url: https://strimzi.io
- group: docs
  title: ''
  type: Documentation
  url: https://strimzi.io/docs/operators/latest/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/strimzi/strimzi-kafka-operator
- group: company
  title: ''
  type: Blog
  url: https://strimzi.io/blog/
- group: other
  title: ''
  type: Helm Chart
  url: https://artifacthub.io/packages/helm/strimzi/strimzi-kafka-operator
- group: operate
  title: ''
  type: Slack
  url: https://slack.cncf.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/strimzi/strimzi-kafka-operator/releases
- group: other
  title: ''
  type: CNCF
  url: https://www.cncf.io/projects/strimzi/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/strimzi/refs/heads/main/openapi/strimzi-kafka-bridge-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/strimzi/refs/heads/main/json-schema/strimzi-kafka-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/strimzi/refs/heads/main/json-ld/strimzi-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strimzi/mcp
crds:
- name: kafka crd
  url: https://artifacts.apis.io/strimzi/crd/kafka-crd.yml
- name: kafkatopic crd
  url: https://artifacts.apis.io/strimzi/crd/kafkatopic-crd.yml
- name: kafkauser crd
  url: https://artifacts.apis.io/strimzi/crd/kafkauser-crd.yml
created: '2025-01-01'
description: Strimzi is a CNCF project providing a Kubernetes-native operator for running Apache Kafka on Kubernetes and OpenShift. It simplifies the deployment, management, scaling, and configuration of Kafka clusters using Kubernetes Custom Resource Definitions (CRDs). Strimzi manages the full Kafka ecosystem including brokers, ZooKeeper/KRaft, Kafka Connect, Kafka MirrorMaker 2, Kafka Bridge, and Schema Registry. The operator pattern lets teams declare desired Kafka topology via YAML manifests managed by Kubernetes.
examples:
- key_count: 3
  name: Strimzi Bridge Produce Example
  slug: strimzi-bridge-produce-example
- key_count: 3
  name: Strimzi Kafka Cluster Example
  slug: strimzi-kafka-cluster-example
finops:
- has_sources: false
  method: generated
  name: Strimzi Finops
  primary_unit: request
  service_category: API
  slug: strimzi-finops
  template: true
image: https://strimzi.io/images/logo/strimzi-logo.png
json_schemas:
- name: Strimzi Kafka Custom Resource
  property_count: 4
  slug: strimzi-kafka
json_structures:
- name: Strimzi Kafka Structure
  property_count: 0
  slug: strimzi-kafka-structure
jsonld:
- class_count: 0
  name: Strimzi Context
  property_count: 4
  slug: strimzi-context
layout: provider
modified: '2026-05-19'
name: Strimzi
nav: Providers
network: true
overview: 'Strimzi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Consumer API, Producer API, Seek API, and 2 more. Tagged areas include Kafka, Kubernetes, Messaging, Operator, and Streaming.


  The Strimzi catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Strimzi''s developer surface includes documentation, GitHub presence, engineering blog, changelog, and 14 more developer resources.'
plans:
- name: Strimzi Plans Pricing
  plan_count: 3
  slug: strimzi-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Strimzi Rate Limits
  slug: strimzi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Strimzi — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: strimzi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Strimzi API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 3
    warn: 4
  slug: strimzi-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.9
    catalog_earned_first_party: 0.0
    catalog_gap: 62.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 22.6
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/strimzi/strimzi-2026-06-20T194621.png
security:
- kind: domain-security
  name: Strimzi Domain Security
  slug: strimzi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: strimzi
tags:
- Kafka
- Kubernetes
- Messaging
- Operator
- Streaming
website: https://strimzi.io
---
