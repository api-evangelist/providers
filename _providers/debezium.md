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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 17.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Debezium Agentic Access
  operation_count: 19
  slug: debezium-agentic-access
  summary_line: 19 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: http://localhost:8083
  baseurl_source: declared
  description: The Cluster API from Debezium — 1 operation(s) for cluster.
  name: Debezium Cluster API
  slug: debezium-cluster-api
- baseURL: http://localhost:8083
  baseurl_source: declared
  description: The Connectors API from Debezium — 7 operation(s) for connectors.
  name: Debezium Connectors API
  slug: debezium-connectors-api
- baseURL: http://localhost:8083
  baseurl_source: declared
  description: The Offsets API from Debezium — 1 operation(s) for offsets.
  name: Debezium Offsets API
  slug: debezium-offsets-api
- baseURL: http://localhost:8083
  baseurl_source: declared
  description: The Plugins API from Debezium — 2 operation(s) for plugins.
  name: Debezium Plugins API
  slug: debezium-plugins-api
- baseURL: http://localhost:8083
  baseurl_source: declared
  description: The Tasks API from Debezium — 3 operation(s) for tasks.
  name: Debezium Tasks API
  slug: debezium-tasks-api
artifact_total: 20
collections:
- collection_type: open
  name: Debezium Kafka Connect REST Cluster API
  slug: open-debezium-cluster-api
- collection_type: open
  name: Debezium Kafka Connect REST API
  slug: open-debezium-connect
- collection_type: open
  name: Debezium Kafka Connect REST Cluster Connectors API
  slug: open-debezium-connectors-api
- collection_type: open
  name: Debezium Kafka Connect REST Cluster Offsets API
  slug: open-debezium-offsets-api
- collection_type: open
  name: Debezium Kafka Connect REST Cluster Plugins API
  slug: open-debezium-plugins-api
- collection_type: open
  name: Debezium Kafka Connect REST Cluster Tasks API
  slug: open-debezium-tasks-api
common:
- group: commercial
  href: https://artifacts.apis.io/debezium/plans/debezium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/debezium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/debezium/rate-limits/debezium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/debezium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/debezium/finops/debezium-finops.yml
  title: ''
  type: FinOps
  url: finops/debezium-finops.yml
- group: agent
  href: https://artifacts.apis.io/debezium/agentic-access/debezium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/debezium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/debezium/security/debezium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/debezium-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/debezium
- group: company
  title: ''
  type: Website
  url: https://debezium.io/
- group: docs
  title: ''
  type: Documentation
  url: https://debezium.io/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://debezium.io/documentation/reference/stable/tutorial.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/debezium/debezium
- group: company
  title: ''
  type: Blog
  url: https://debezium.io/blog/
- group: operate
  title: ''
  type: Community
  url: https://debezium.io/community/
- group: commercial
  title: ''
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: design
  href: https://artifacts.apis.io/debezium/json-ld/debezium-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/debezium-context.jsonld
- group: design
  href: https://artifacts.apis.io/debezium/vocabulary/debezium-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/debezium-vocabulary.yml
created: '2026-03-26'
description: Debezium is an open source distributed platform for change data capture (CDC) that converts changes in existing databases into event streams, enabling applications to detect and respond to row-level changes in databases in real time.
finops:
- has_sources: false
  method: generated
  name: Debezium Finops
  primary_unit: request
  service_category: API
  slug: debezium-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/debezium.png
json_schemas:
- name: Debezium Change Event
  property_count: 2
  slug: debezium-change-event
jsonld:
- class_count: 4
  name: Debezium Context
  property_count: 9
  slug: debezium-context
layout: provider
modified: '2026-05-19'
name: Debezium
nav: Providers
network: true
overview: 'Debezium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cluster API, Connectors API, Offsets API, and 2 more. Tagged areas include Apache Kafka, Change Data Capture, Database, Event Streaming, and Open Source.


  The Debezium catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Debezium''s developer surface includes documentation, getting-started guide, GitHub presence, engineering blog, and 11 more developer resources.'
plans:
- name: Debezium Plans Pricing
  plan_count: 3
  slug: debezium-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Debezium Rate Limits
  slug: debezium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Debezium — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: debezium-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Debezium — kafka connect api rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: debezium-kafka-connect-api-rules
score:
  band: thin
  composite: 27.5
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
    base: 29.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.53
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.4
    catalog_earned_first_party: 0.0
    catalog_gap: 57.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 49.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/debezium/debezium-2026-06-20T175745.png
security:
- kind: domain-security
  name: Debezium Domain Security
  slug: debezium-domain-security
  summary_line: TLSv1.3
slug: debezium
tags:
- Apache Kafka
- Change Data Capture
- Database
- Event Streaming
- Open Source
website: https://debezium.io/
---
