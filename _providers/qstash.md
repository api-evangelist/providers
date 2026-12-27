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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 5
  name: QStash Agentic Access
  operation_count: 31
  slug: qstash-agentic-access
  summary_line: 31 operations · 21 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://qstash.upstash.io/v2
  baseurl_source: declared
  description: Manage dead letter queue messages
  name: QStash Dead Letter Queue API
  slug: qstash-dead-letter-queue-api
- baseURL: https://qstash.upstash.io/v2
  baseurl_source: declared
  description: Manage flow control keys for rate and parallelism limiting
  name: QStash Flow Control API
  slug: qstash-flow-control-api
- baseURL: https://qstash.upstash.io/v2
  baseurl_source: declared
  description: Retrieve message delivery logs
  name: QStash Logs API
  slug: qstash-logs-api
- baseURL: https://qstash.upstash.io/v2
  baseurl_source: declared
  description: Publish and manage messages
  name: QStash Messages API
  slug: qstash-messages-api
- baseURL: https://qstash.upstash.io/v2
  baseurl_source: declared
  description: Manage FIFO queues
  name: QStash Queues API
  slug: qstash-queues-api
- baseURL: https://qstash.upstash.io/v2
  baseurl_source: declared
  description: Create and manage CRON-based scheduled messages
  name: QStash Schedules API
  slug: qstash-schedules-api
- baseURL: https://qstash.upstash.io/v2
  baseurl_source: declared
  description: Manage URL groups for fan-out delivery
  name: QStash URL Groups API
  slug: qstash-url-groups-api
artifact_total: 29
collections:
- collection_type: open
  name: QStash Dead Letter Queue API
  slug: open-qstash-dead-letter-queue-api
- collection_type: open
  name: QStash Dead Letter Queue Flow Control API
  slug: open-qstash-flow-control-api
- collection_type: open
  name: QStash Dead Letter Queue Logs API
  slug: open-qstash-logs-api
- collection_type: open
  name: QStash Dead Letter Queue Messages API
  slug: open-qstash-messages-api
- collection_type: open
  name: QStash Dead Letter Queue Queues API
  slug: open-qstash-queues-api
- collection_type: open
  name: QStash Dead Letter Queue Schedules API
  slug: open-qstash-schedules-api
- collection_type: open
  name: QStash Dead Letter Queue URL Groups API
  slug: open-qstash-url-groups-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/qstash/overview
- group: agent
  href: https://artifacts.apis.io/qstash/agentic-access/qstash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qstash-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qstash/security/qstash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qstash-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qstash/authentication/qstash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qstash-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://upstash.com/qstash
- group: docs
  title: ''
  type: Documentation
  url: https://upstash.com/docs/qstash/overall/getstarted
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/upstash
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upstash
- group: company
  title: ''
  type: Blog
  url: https://upstash.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://upstash.com/pricing/qstash
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upstash.com/
- group: other
  title: ''
  type: X
  url: https://x.com/upstash
- group: commercial
  href: https://artifacts.apis.io/qstash/plans/qstash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qstash-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qstash/rate-limits/qstash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qstash-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qstash/finops/qstash-finops.yml
  title: ''
  type: FinOps
  url: finops/qstash-finops.yml
- group: design
  href: https://artifacts.apis.io/qstash/vocabulary/qstash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qstash-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qstash/json-ld/qstash-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/qstash-context.jsonld
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://mcp.upstash.com/mcp
- group: agent
  title: MCP Server Source
  type: MCPServer
  url: https://github.com/upstash/mcp-server
created: '2026-06-12'
description: QStash is a serverless message queue and task scheduling REST API from Upstash that delivers HTTP messages to endpoints reliably without requiring any long-lived connections or infrastructure management. Built entirely on stateless HTTP requests, it is designed for serverless and edge runtimes where traditional message brokers are impractical. QStash supports automatic retries, CRON-based scheduling up to one year in advance, URL group broadcasting for fan-out delivery, FIFO queuing, dead-letter queues, and message deduplication. Developers simply POST a message with a destination URL and QStash handles guaranteed delivery with configurable retry logic and flow control.
examples:
- key_count: 4
  name: Batch Publish
  slug: batch-publish
- key_count: 4
  name: Create Schedule
  slug: create-schedule
- key_count: 4
  name: Publish Message
  slug: publish-message
finops:
- has_sources: false
  method: generated
  name: QStash Finops
  primary_unit: ''
  service_category: ''
  slug: qstash-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qstash.png
json_schemas:
- name: QStash Message
  property_count: 17
  slug: qstash-message
- name: QStash Schedule
  property_count: 8
  slug: qstash-schedule
jsonld:
- class_count: 10
  name: Qstash Context
  property_count: 31
  slug: qstash-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: ''
  name: MCP Server Source
  slug: mcp-server-source
modified: '2026-09-13'
name: QStash
nav: Providers
network: true
overview: 'QStash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Dead Letter Queue API, Flow Control API, Logs API, and 4 more. Tagged areas include Message Queue, Task Scheduling, Serverless, HTTP Messaging, and Background Jobs.


  The QStash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QStash''s developer surface includes authentication, documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: QStash Plans Pricing
  plan_count: 5
  slug: qstash-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 10
  name: QStash Rate Limits
  slug: qstash-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: QStash — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: qstash-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 37.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.17
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 63.2
    developer_ergonomics: 24.4
    discoverability: 71.7
    operational_transparency: 26.2
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    score: 22.2
screenshot: https://apis.io/screenshots/qstash/qstash-2026-06-20T192402.png
security:
- kind: authentication
  name: QStash Authentication
  slug: qstash-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: QStash Domain Security
  slug: qstash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qstash
tags:
- Message Queue
- Task Scheduling
- Serverless
- HTTP Messaging
- Background Jobs
- Webhook
- Dead Letter Queue
- Cron
- Upstash
website: https://upstash.com/qstash
---
