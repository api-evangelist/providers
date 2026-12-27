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
    error_semantics: verified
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
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CloudEvents Agentic Access
  operation_count: 5
  slug: cloudevents-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- description: The CloudEvents specification defines a set of metadata attributes that must be present in every event, including source, type, id, and specversion. It provides a vendor-neutral way to describe events
  name: CloudEvents Specification
  slug: cloudevents-spec
- description: The HTTP protocol binding defines how CloudEvents are transported using HTTP, including structured content mode where the entire event is in the HTTP body, and binary content mode where event attribut
  name: CloudEvents HTTP Protocol Binding
  slug: cloudevents-http-binding
- description: The Kafka protocol binding for CloudEvents defines how events are mapped to Apache Kafka messages. It specifies how CloudEvents attributes are encoded as Kafka message headers and how the event payloa
  name: CloudEvents Kafka Protocol Binding
  slug: cloudevents-kafka-binding
- description: The AMQP protocol binding for CloudEvents defines how events are mapped to OASIS AMQP 1.0 messages. In structured content mode, event attributes and data are placed in the AMQP message application dat
  name: CloudEvents AMQP Protocol Binding
  slug: cloudevents-amqp-binding
- description: The MQTT protocol binding for CloudEvents defines how events are mapped to MQTT 3.1.1 and MQTT 5.0 messages. It supports both structured and binary content modes for IoT and constrained device environ
  name: CloudEvents MQTT Protocol Binding
  slug: cloudevents-mqtt-binding
- description: The NATS protocol binding for CloudEvents defines how events are mapped to NATS messages. It enables CloudEvents to be produced and consumed over the NATS messaging system, supporting both publish/sub
  name: CloudEvents NATS Protocol Binding
  slug: cloudevents-nats-binding
- description: CloudEvents SQL (CESQL) is a v1.0 specification that defines a standardized query language for filtering and routing CloudEvents based on their attributes. It provides a SQL-like syntax for writing ev
  name: CloudEvents SQL (CESQL)
  slug: cloudevents-cesql
- description: 'The official Go SDK for CloudEvents provides libraries for producing and consuming CloudEvents in Go applications. It supports all CloudEvents protocol bindings and content modes, and includes client '
  name: CloudEvents Go SDK
  slug: cloudevents-sdk-go
- description: The official JavaScript SDK for CloudEvents provides libraries for producing and consuming CloudEvents in Node.js and browser environments. It supports structured and binary content modes over HTTP an
  name: CloudEvents JavaScript SDK
  slug: cloudevents-sdk-javascript
- description: The official Java SDK for CloudEvents provides libraries for producing and consuming CloudEvents in Java applications. It includes support for HTTP, Kafka, and other transports, and integrates with po
  name: CloudEvents Java SDK
  slug: cloudevents-sdk-java
- description: The official Python SDK for CloudEvents provides libraries for producing and consuming CloudEvents in Python applications. It supports HTTP transport bindings and both structured and binary content mo
  name: CloudEvents Python SDK
  slug: cloudevents-sdk-python
- baseURL_template: https://{broker-host}/subscriptions
  baseurl_source: spec_template
  description: Operations for creating and managing event delivery subscriptions. Each subscription specifies a source of events, optional filter criteria, and a sink where matched events are delivered.
  name: CloudEvents Subscriptions API
  slug: cloudevents-subscriptions-api
artifact_total: 31
asyncapis:
- description: 'AsyncAPI definition for CloudEvents delivery over HTTP. This document describes the event-driven interface by which a CloudEvents-compatible broker pushes events to a subscriber''s HTTP sink endpoint. '
  name: CloudEvents HTTP Delivery
  slug: cloudevents-http-asyncapi
collections:
- collection_type: open
  name: CloudEvents Subscriptions API
  slug: open-cloudevents-subscriptions-api
- collection_type: open
  name: CloudEvents Subscriptions API
  slug: open-cloudevents-subscriptions
common:
- group: commercial
  href: https://artifacts.apis.io/cloudevents/plans/cloudevents-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudevents-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudevents/rate-limits/cloudevents-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudevents-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudevents/finops/cloudevents-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudevents-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cloudevents/spec/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cloudevents/spec/blob/main/docs/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/cloudevents/spec/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/cloudevents/agentic-access/cloudevents-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudevents-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudevents/security/cloudevents-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudevents-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudevents.io
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/cloudevents/spec
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/cloudevents/spec/blob/main/cloudevents/primer.md
- group: company
  title: ''
  type: Blog
  url: https://cloudevents.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudevents
- group: build
  title: ''
  type: SDKs
  url: https://github.com/cloudevents/spec/blob/main/cloudevents/SDK.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/cloudevents/spec/releases
- group: docs
  href: https://artifacts.apis.io/cloudevents/json-schema/cloudevents-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloudevents-event-schema.json
- group: docs
  href: https://artifacts.apis.io/cloudevents/openapi/_original/cloudevents-subscriptions-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/cloudevents-subscriptions-openapi.yml
- group: docs
  href: https://artifacts.apis.io/cloudevents/asyncapi/cloudevents-http-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/cloudevents-http-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/cloudevents/json-ld/cloudevents-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudevents-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudevents/rules/cloudevents-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudevents-rules.yml
- group: commercial
  href: https://artifacts.apis.io/cloudevents/terms/cloudevents-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudevents-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/cloudevents/data-license/cloudevents-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudevents-data-license.yml
created: '2026-03-16'
description: CloudEvents is a CNCF graduated specification for describing event data in a common way. It provides a consistent format for event metadata across services, platforms, and systems, enabling interoperability between event producers and consumers. The specification includes protocol bindings for HTTP, AMQP, Kafka, MQTT, and NATS, along with SDKs in multiple languages.
finops:
- has_sources: true
  method: generated
  name: CloudEvents Finops
  primary_unit: ''
  service_category: Open Source Specification
  slug: cloudevents-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudevents.png
json_schemas:
- name: Error
  property_count: 2
  slug: cloudevents-error
- name: CloudEvent
  property_count: 10
  slug: cloudevents-event
- name: Filter
  property_count: 3
  slug: cloudevents-filter
- name: ProtocolSettings
  property_count: 3
  slug: cloudevents-protocolsettings
- name: Subscription
  property_count: 8
  slug: cloudevents-subscription
- name: SubscriptionRequest
  property_count: 7
  slug: cloudevents-subscriptionrequest
json_structures:
- name: CloudEvents Structure
  property_count: 0
  slug: cloudevents-structure
jsonld:
- class_count: 4
  name: Cloudevents Context
  property_count: 27
  slug: cloudevents-context
layout: provider
modified: '2026-05-19'
name: CloudEvents
nav: Providers
network: true
overview: 'CloudEvents publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Specification, Subscriptions API, and 10 more. Tagged areas include CloudEvents, Cloud-Native, Event, Graduated, and Interoperability.


  The CloudEvents catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  CloudEvents'' developer surface includes documentation, getting-started guide, engineering blog, changelog, and 18 more developer resources.'
plans:
- name: CloudEvents Plans Pricing
  plan_count: 1
  slug: cloudevents-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: CloudEvents Rate Limits
  slug: cloudevents-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: CloudEvents — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: cloudevents-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: CloudEvents — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: cloudevents-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: CloudEvents API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 6
  slug: cloudevents-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 1.33
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.96
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.9
    catalog_earned_first_party: 0.0
    catalog_gap: 61.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 67.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 50.0
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/cloudevents/cloudevents-2026-06-20T174548.png
security:
- kind: domain-security
  name: CloudEvents Domain Security
  slug: cloudevents-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cloudevents
tags:
- CloudEvents
- Cloud-Native
- Event
- Graduated
- Interoperability
- Messaging
- Specification
website: https://cloudevents.io
---
