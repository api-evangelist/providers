---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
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
    oss_license_coverage: most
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: IBM MQ Agentic Access
  operation_count: 28
  slug: ibm-mq-agentic-access
  summary_line: 28 operations · 16 acting
api_count: 2
apis:
- description: Java Message Service API for IBM MQ.
  name: IBM MQ JMS API
  slug: ibm-mq-jms-api
- description: Native procedural API for IBM MQ (MQI).
  name: IBM MQ Native API
  slug: ibm-mq-native-api
- baseURL: https://{host}:{port}/ibmmq/rest/v2
  baseurl_source: declared
  description: Manage and query channel objects and status
  name: IBM MQ Channels API
  slug: ibm-mq-channels-api
- baseURL: https://{host}:{port}/ibmmq/rest/v2
  baseurl_source: declared
  description: Query MQ installation information
  name: IBM MQ Installations API
  slug: ibm-mq-installations-api
- baseURL: https://{host}:{port}/ibmmq/rest/v2
  baseurl_source: declared
  description: Authentication token management
  name: IBM MQ Login API
  slug: ibm-mq-login-api
- baseURL: https://{host}:{port}/ibmmq/rest/v2
  baseurl_source: declared
  description: Manage and query queue manager objects and status
  name: IBM MQ Queue Managers API
  slug: ibm-mq-queue-managers-api
- baseURL: https://{host}:{port}/ibmmq/rest/v2
  baseurl_source: declared
  description: Send and receive messages on queues
  name: IBM MQ Queue Messaging API
  slug: ibm-mq-queue-messaging-api
- baseURL: https://{host}:{port}/ibmmq/rest/v2
  baseurl_source: declared
  description: Manage and query queue objects and status
  name: IBM MQ Queues API
  slug: ibm-mq-queues-api
- baseURL: https://{host}:{port}/ibmmq/rest/v2
  baseurl_source: declared
  description: Manage and query subscription objects
  name: IBM MQ Subscriptions API
  slug: ibm-mq-subscriptions-api
- baseURL: https://{host}:{port}/ibmmq/rest/v2
  baseurl_source: declared
  description: Publish messages to topics
  name: IBM MQ Topic Messaging API
  slug: ibm-mq-topic-messaging-api
- baseURL: https://{host}:{port}/ibmmq/rest/v2
  baseurl_source: declared
  description: Manage and query topic objects
  name: IBM MQ Topics API
  slug: ibm-mq-topics-api
artifact_total: 36
asyncapis:
- description: Asynchronous messaging interface for IBM MQ, supporting point-to-point queue-based messaging and publish/subscribe topic-based messaging. Defines the channels, operations, and message formats for appl
  name: IBM MQ Messaging
  slug: ibm-mq-messaging-asyncapi
collections:
- collection_type: open
  name: IBM MQ Administration REST API
  slug: open-ibm-mq-admin-rest
- collection_type: open
  name: IBM MQ Administration REST Channels API
  slug: open-ibm-mq-channels-api
- collection_type: open
  name: IBM MQ Administration REST Channels Installations API
  slug: open-ibm-mq-installations-api
- collection_type: open
  name: IBM MQ Administration REST Channels Login API
  slug: open-ibm-mq-login-api
- collection_type: open
  name: IBM MQ Messaging REST API
  slug: open-ibm-mq-messaging-rest
- collection_type: open
  name: IBM MQ Administration REST Channels Queue Managers API
  slug: open-ibm-mq-queue-managers-api
- collection_type: open
  name: IBM MQ Administration REST Channels Queue Messaging API
  slug: open-ibm-mq-queue-messaging-api
- collection_type: open
  name: IBM MQ Administration REST Channels Queues API
  slug: open-ibm-mq-queues-api
- collection_type: open
  name: IBM MQ Administration REST Channels Subscriptions API
  slug: open-ibm-mq-subscriptions-api
- collection_type: open
  name: IBM MQ Administration REST Channels Topic Messaging API
  slug: open-ibm-mq-topic-messaging-api
- collection_type: open
  name: IBM MQ Administration REST Channels Topics API
  slug: open-ibm-mq-topics-api
common:
- group: commercial
  href: https://artifacts.apis.io/ibm-mq/plans/ibm-mq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ibm-mq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ibm-mq/rate-limits/ibm-mq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ibm-mq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ibm-mq/finops/ibm-mq-finops.yml
  title: ''
  type: FinOps
  url: finops/ibm-mq-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/
- group: agent
  href: https://artifacts.apis.io/ibm-mq/agentic-access/ibm-mq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ibm-mq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ibm-mq/security/ibm-mq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ibm-mq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ibm-mq/security/ibm-mq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ibm-mq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ibm-mq/authentication/ibm-mq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ibm-mq-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ibm-messaging
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ibm.com/docs/en/ibm-mq/latest?topic=mq-getting-started
- group: learn
  title: ''
  type: tutorials
  url: https://developer.ibm.com/tutorials/?s=mq
- group: other
  title: ''
  type: downloads
  url: https://www.ibm.com/support/pages/downloading-ibm-mq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/products/mq/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.ibm.com/mysupport
- group: company
  title: ''
  type: Blog
  url: https://community.ibm.com/community/user/integration/communities/community-home?CommunityKey=183ec850-4947-49c8-9a2e-8e7c7fc46c64
- group: design
  href: https://artifacts.apis.io/ibm-mq/json-ld/ibm-mq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ibm-mq-context.jsonld
- group: docs
  href: https://artifacts.apis.io/ibm-mq/json-schema/ibm-mq-queue-manager-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ibm-mq-queue-manager-schema.json
- group: docs
  href: https://artifacts.apis.io/ibm-mq/json-schema/ibm-mq-queue-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ibm-mq-queue-schema.json
- group: design
  href: https://artifacts.apis.io/ibm-mq/rules/ibm-mq-rules.yml
  title: ''
  type: Rules
  url: rules/ibm-mq-rules.yml
created: '2024-01-20'
description: APIs for IBM MQ messaging middleware for enterprise integration.
finops:
- has_sources: true
  method: generated
  name: IBM MQ Finops
  primary_unit: deployment-month
  service_category: Messaging + Integration
  slug: ibm-mq-finops
  template: false
image: https://www.ibm.com/brand/experience-guides/developer/8f4e3cc842d31b9a55e57cb2b0e49605/02_8-bar-positive.svg
json_schemas:
- name: IBM MQ Queue Manager
  property_count: 14
  slug: ibm-mq-queue-manager
- name: IBM MQ Queue
  property_count: 23
  slug: ibm-mq-queue
jsonld:
- class_count: 0
  name: Ibm Mq Context
  property_count: 7
  slug: ibm-mq-context
layout: provider
modified: '2026-05-19'
name: IBM MQ
nav: Providers
network: true
overview: 'IBM MQ publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including JMS API, Channels API, Installations API, and 8 more. Tagged areas include Async, Enterprise, Integration, Messaging, and Middleware.


  The IBM MQ catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  IBM MQ''s developer surface includes authentication, getting-started guide, pricing, support, engineering blog, and 14 more developer resources.'
plans:
- name: IBM MQ Plans Pricing
  plan_count: 3
  slug: ibm-mq-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: IBM MQ Rate Limits
  slug: ibm-mq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: IBM MQ — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: ibm-mq-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: IBM MQ — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: ibm-mq-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: IBM MQ API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: ibm-mq-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 63.0
    developer_ergonomics: 46.5
    discoverability: 48.2
    operational_transparency: 21.4
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ibm-mq/ibm-mq-2026-06-20T183135.png
security:
- kind: authentication
  name: IBM MQ Authentication
  slug: ibm-mq-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: IBM MQ Domain Security
  slug: ibm-mq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IBM MQ Vulnerability Disclosure
  slug: ibm-mq-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: ibm-mq
tags:
- Async
- Enterprise
- Integration
- Messaging
- Middleware
- Queues
- Real-Time
website: https://www.ibm.com/
---
