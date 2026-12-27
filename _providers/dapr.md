---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: verified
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: Dapr Agentic Access
  operation_count: 49
  slug: dapr-agentic-access
  summary_line: 49 operations · 31 acting · 1 human-in-the-loop
api_count: 13
apis:
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Virtual actor operations including state, timers, and reminders.
  name: Dapr Actors API
  slug: dapr-actors-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Input and output binding operations.
  name: Dapr Bindings API
  slug: dapr-bindings-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Configuration management operations.
  name: Dapr Configuration API
  slug: dapr-configuration-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Cryptographic operations.
  name: Dapr Cryptography API
  slug: dapr-cryptography-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Distributed locking operations.
  name: Dapr DistributedLock API
  slug: dapr-distributedlock-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Health check operations.
  name: Dapr Health API
  slug: dapr-health-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Job scheduling operations.
  name: Dapr Jobs API
  slug: dapr-jobs-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Sidecar metadata operations.
  name: Dapr Metadata API
  slug: dapr-metadata-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Publish and subscribe messaging operations.
  name: Dapr PubSub API
  slug: dapr-pubsub-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Secret management operations.
  name: Dapr Secrets API
  slug: dapr-secrets-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: State management operations.
  name: Dapr State API
  slug: dapr-state-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Workflow orchestration operations.
  name: Dapr Workflow API
  slug: dapr-workflow-api
- baseURL: http://localhost:3500
  baseurl_source: spec
  description: Service-to-service invocation operations.
  name: Dapr Service Invocation API
  slug: dapr-service-invocation-api
artifact_total: 58
asyncapis:
- description: The Dapr Pub/Sub AsyncAPI defines the event-driven messaging interfaces for Dapr publish and subscribe operations. Applications publish events to topics and subscribe to receive events using the Cloud
  name: Dapr Pub/Sub Messaging API
  slug: dapr-pubsub-asyncapi
collections:
- collection_type: open
  name: Dapr Actors API
  slug: open-dapr-actors-api
- collection_type: open
  name: Dapr Actors API
  slug: open-dapr-actors
- collection_type: open
  name: Dapr Actors Bindings API
  slug: open-dapr-bindings-api
- collection_type: open
  name: Dapr Bindings API
  slug: open-dapr-bindings
- collection_type: open
  name: Dapr Actors Configuration API
  slug: open-dapr-configuration-api
- collection_type: open
  name: Dapr Configuration API
  slug: open-dapr-configuration
- collection_type: open
  name: Dapr Actors Cryptography API
  slug: open-dapr-cryptography-api
- collection_type: open
  name: Dapr Cryptography API
  slug: open-dapr-cryptography
- collection_type: open
  name: Dapr Distributed Lock API
  slug: open-dapr-distributed-lock
- collection_type: open
  name: Dapr Actors DistributedLock API
  slug: open-dapr-distributedlock-api
- collection_type: open
  name: Dapr Actors Health API
  slug: open-dapr-health-api
- collection_type: open
  name: Dapr Health API
  slug: open-dapr-health
- collection_type: open
  name: Dapr Actors Jobs API
  slug: open-dapr-jobs-api
- collection_type: open
  name: Dapr Jobs API
  slug: open-dapr-jobs
- collection_type: open
  name: Dapr Actors Metadata API
  slug: open-dapr-metadata-api
- collection_type: open
  name: Dapr Metadata API
  slug: open-dapr-metadata
- collection_type: open
  name: Dapr Actors PubSub API
  slug: open-dapr-pubsub-api
- collection_type: open
  name: Dapr Pub/Sub API
  slug: open-dapr-pubsub
- collection_type: open
  name: Dapr Actors Secrets API
  slug: open-dapr-secrets-api
- collection_type: open
  name: Dapr Secrets API
  slug: open-dapr-secrets
- collection_type: open
  name: Dapr Service Invocation API
  slug: open-dapr-service-invocation
- collection_type: open
  name: Dapr Actors ServiceInvocation API
  slug: open-dapr-serviceinvocation-api
- collection_type: open
  name: Dapr Actors State API
  slug: open-dapr-state-api
- collection_type: open
  name: Dapr State Management API
  slug: open-dapr-state-management
- collection_type: open
  name: Dapr Actors Workflow API
  slug: open-dapr-workflow-api
- collection_type: open
  name: Dapr Workflow API
  slug: open-dapr-workflow
common:
- group: commercial
  href: https://artifacts.apis.io/dapr/plans/dapr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dapr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dapr/rate-limits/dapr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dapr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dapr/finops/dapr-finops.yml
  title: ''
  type: FinOps
  url: finops/dapr-finops.yml
- group: agent
  href: https://artifacts.apis.io/dapr/agentic-access/dapr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dapr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dapr/security/dapr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dapr-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/daprdev
- group: company
  title: Website
  type: Website
  url: https://dapr.io/
- group: docs
  title: Documentation
  type: Documentation
  url: https://docs.dapr.io/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://docs.dapr.io/getting-started/
- group: company
  title: Blog
  type: Blog
  url: https://blog.dapr.io/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/dapr
- group: build
  title: GitHub Repository
  type: GitHubRepository
  url: https://github.com/dapr/dapr
- group: build
  title: SDKs
  type: SDKs
  url: https://docs.dapr.io/sdks/
- group: operate
  title: Discord
  type: Community
  url: https://discord.gg/ptHhX6jc34
- group: operate
  title: Change Log
  type: ChangeLog
  url: https://github.com/dapr/dapr/blob/master/CHANGELOG.md
- group: auth
  title: Security
  type: Security
  url: https://github.com/dapr/dapr/security/policy
- group: operate
  title: Stack Overflow
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/dapr
- group: design
  href: https://artifacts.apis.io/dapr/json-ld/dapr-context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/dapr-context.jsonld
- group: design
  href: https://artifacts.apis.io/dapr/vocabulary/dapr-vocabulary.yml
  title: Vocabulary
  type: Vocabulary
  url: vocabulary/dapr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dapr/rules/dapr-rules.yml
  title: Rules
  type: Rules
  url: rules/dapr-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://dapr.io/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dapr/docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dapr/website
created: '2025-01-08'
description: Dapr (Distributed Application Runtime) is a portable, event-driven runtime that makes it easy for developers to build resilient, stateless, and stateful applications that run on the cloud and edge. It provides building block APIs for state management, pub/sub messaging, service invocation, bindings, actors, workflows, secrets, configuration, distributed locks, cryptography, jobs scheduling, health checks, and metadata.
finops:
- has_sources: true
  method: generated
  name: Dapr Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: dapr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dapr.png
json_schemas:
- name: Dapr Actor
  property_count: 4
  slug: actor
- name: Dapr Binding
  property_count: 3
  slug: binding
- name: Dapr CloudEvent
  property_count: 13
  slug: cloud-event
- name: Dapr ConfigurationItem
  property_count: 4
  slug: configuration-item
- name: Dapr Job
  property_count: 6
  slug: job
- name: Dapr Metadata
  property_count: 9
  slug: metadata
- name: Dapr Secret
  property_count: 4
  slug: secret
- name: Dapr StateItem
  property_count: 5
  slug: state-item
- name: Dapr Workflow
  property_count: 6
  slug: workflow
jsonld:
- class_count: 0
  name: Dapr Context
  property_count: 9
  slug: dapr-context
layout: provider
modified: '2026-05-19'
name: Dapr
nav: Providers
network: true
overview: 'Dapr publishes 13 API contracts indexed on the [APIs.io](https://apis.io/) network, including Actors API, Bindings API, Configuration API, and 10 more. Tagged areas include Dapr, Distributed Systems, Microservices, Platform, and Pub/Sub.


  The Dapr catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Dapr''s developer surface includes documentation, getting-started guide, engineering blog, changelog, Stack Overflow tag, and 18 more developer resources.'
plans:
- name: Dapr Plans Pricing
  plan_count: 1
  slug: dapr-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Dapr Rate Limits
  slug: dapr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 31
  extends:
  - spectral:asyncapi
  name: Dapr — asyncapi rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: dapr-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dapr — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: dapr-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Dapr API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: dapr-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.14
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 60.4
    developer_ergonomics: 48.1
    discoverability: 69.6
    operational_transparency: 33.3
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/dapr/dapr-2026-06-20T175454.png
security:
- kind: domain-security
  name: Dapr Domain Security
  slug: dapr-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dapr
tags:
- Dapr
- Distributed Systems
- Microservices
- Platform
- Pub/Sub
- State Management
- Workflows
website: https://dapr.io/
---
