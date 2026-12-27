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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Cloudflare Queues Agentic Access
  operation_count: 20
  slug: cloudflare-queues-agentic-access
  summary_line: 20 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: Operations for managing queue consumers (Worker push or HTTP pull)
  name: Cloudflare Queues Consumer API
  slug: cloudflare-queues-consumer-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: Operations for sending, receiving, and acknowledging messages
  name: Cloudflare Queues Messages API
  slug: cloudflare-queues-messages-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: Operations for retrieving queue metrics
  name: Cloudflare Queues Metrics API
  slug: cloudflare-queues-metrics-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: Operations for managing Cloudflare Queues and their configuration
  name: Cloudflare Queues Queue API
  slug: cloudflare-queues-queue-api
artifact_total: 28
collections:
- collection_type: postman
  name: Cloudflare Queues Consumer API
  slug: postman-cloudflare-queues-consumer-api
- collection_type: postman
  name: Cloudflare Queues Consumer Messages API
  slug: postman-cloudflare-queues-messages-api
- collection_type: postman
  name: Cloudflare Queues Consumer Metrics API
  slug: postman-cloudflare-queues-metrics-api
- collection_type: postman
  name: Cloudflare Queues Consumer Queue API
  slug: postman-cloudflare-queues-queue-api
- collection_type: open
  name: Cloudflare Queues Consumer API
  slug: open-cloudflare-queues-consumer-api
- collection_type: open
  name: Cloudflare Queues Consumer Messages API
  slug: open-cloudflare-queues-messages-api
- collection_type: open
  name: Cloudflare Queues Consumer Metrics API
  slug: open-cloudflare-queues-metrics-api
- collection_type: open
  name: Cloudflare Queues Consumer Queue API
  slug: open-cloudflare-queues-queue-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cloudflare/workers-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/cloudflare/workers-sdk/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/cloudflare/workers-sdk/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cloudflare/workers-sdk/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cloudflare/workers-sdk/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/cloudflare/workers-sdk/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cloudflare-queues/overview
- group: agent
  href: https://artifacts.apis.io/cloudflare-queues/agentic-access/cloudflare-queues-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudflare-queues-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-queues/security/cloudflare-queues-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudflare-queues-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-queues/security/cloudflare-queues-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudflare-queues-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-queues/authentication/cloudflare-queues-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudflare-queues-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudflare.com/developer-platform/queues/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudflare.com/queues/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cloudflare.com/queues/get-started/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cloudflare.com/api/resources/queues/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/cloudflare
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/cloudflare/workers-sdk
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/cloudflare/api-schemas/main/openapi.yaml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudflare
- group: company
  title: ''
  type: Blog
  url: https://blog.cloudflare.com/tag/cloudflare-queues/
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.cloudflare.com/queues/platform/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cloudflarestatus.com/
- group: other
  title: ''
  type: X
  url: https://x.com/Cloudflare
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.cloudflare.com/changelog/product/queues/
- group: commercial
  href: https://artifacts.apis.io/cloudflare-queues/plans/cloudflare-queues-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudflare-queues-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudflare-queues/rate-limits/cloudflare-queues-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudflare-queues-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudflare-queues/finops/cloudflare-queues-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudflare-queues-finops.yml
created: '2026-06-13'
description: Cloudflare Queues is a flexible, scalable message queue service built into the Cloudflare Workers ecosystem. It provides guaranteed message delivery with a REST API for creating and managing queues, sending individual or batched messages, configuring push-based Worker consumers and HTTP pull consumers, managing dead letter queues, and monitoring queue metrics. Queues supports delivery delays, message retention up to 14 days, throughput up to 5,000 messages per second per queue, and event subscriptions for reactive workflows.
examples:
- key_count: 3
  name: Cloudflare Queues Create Consumer
  slug: cloudflare-queues-create-consumer
- key_count: 4
  name: Cloudflare Queues Create Queue
  slug: cloudflare-queues-create-queue
- key_count: 4
  name: Cloudflare Queues Pull Messages
  slug: cloudflare-queues-pull-messages
- key_count: 4
  name: Cloudflare Queues Push Message
  slug: cloudflare-queues-push-message
finops:
- has_sources: true
  method: derived
  name: Cloudflare Queues Finops
  primary_unit: operations
  service_category: ''
  slug: cloudflare-queues-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudflare-queues.png
json_schemas:
- name: Cloudflare Queue Consumer
  property_count: 0
  slug: cloudflare-queues-consumer
- name: Cloudflare Queue Message
  property_count: 1
  slug: cloudflare-queues-message
- name: Cloudflare Queue
  property_count: 9
  slug: cloudflare-queues-queue
jsonld:
- class_count: 4
  name: Cloudflare Queues Context
  property_count: 50
  slug: cloudflare-queues-context
layout: provider
modified: '2026-06-13'
name: Cloudflare Queues
nav: Providers
network: true
overview: 'Cloudflare Queues publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Consumer API, Messages API, Metrics API, and 1 more. Tagged areas include Messaging, Message Queue, Serverless, Workers, and Cloudflare.


  The Cloudflare Queues catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cloudflare Queues'' developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, pricing, changelog, and 20 more developer resources.'
plans:
- name: Cloudflare Queues Plans Pricing
  plan_count: 2
  slug: cloudflare-queues-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 20
  name: Cloudflare Queues Rate Limits
  slug: cloudflare-queues-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cloudflare Queues — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cloudflare-queues-jsonschema-spectral-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: base
      contribution: 5.37
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 46.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.84
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.3
    catalog_earned_first_party: 8.0
    catalog_gap: 52.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 65.3
    developer_ergonomics: 43.0
    discoverability: 73.2
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 100.0
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cloudflare-queues/cloudflare-queues-2026-06-20T174559.png
security:
- kind: authentication
  name: Cloudflare Queues Authentication
  slug: cloudflare-queues-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Cloudflare Queues Domain Security
  slug: cloudflare-queues-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cloudflare Queues Vulnerability Disclosure
  slug: cloudflare-queues-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: cloudflare-queues
tags:
- Messaging
- Message Queue
- Serverless
- Workers
- Cloudflare
- Async
- Dead Letter Queue
- Event-Driven
website: https://www.cloudflare.com/developer-platform/queues/
---
