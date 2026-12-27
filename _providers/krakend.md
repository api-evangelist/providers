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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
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
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: KrakenD Agentic Access
  operation_count: 5
  slug: krakend-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: KrakenD Community Edition is an ultra-high performance API gateway that aggregates multiple service calls into a single endpoint, transforming and filtering responses with a declarative JSON configura
  name: KrakenD
  slug: krakend
- description: 'The KrakenD Async Agent enables event-driven API consumption by connecting KrakenD to message brokers and event queues such as AMQP, Kafka, and NATS. It allows KrakenD to consume messages from topics '
  name: KrakenD Async Agent
  slug: krakend-async-agent
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: The Debug API from KrakenD — 2 operation(s) for debug.
  name: KrakenD Debug API
  slug: krakend-debug-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: The Health API from KrakenD — 1 operation(s) for health.
  name: KrakenD Health API
  slug: krakend-health-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: The Metrics API from KrakenD — 1 operation(s) for metrics.
  name: KrakenD Metrics API
  slug: krakend-metrics-api
artifact_total: 23
collections:
- collection_type: open
  name: KrakenD Service Debug API
  slug: open-krakend-debug-api
- collection_type: open
  name: KrakenD Service Debug Health API
  slug: open-krakend-health-api
- collection_type: open
  name: KrakenD Service Debug Metrics API
  slug: open-krakend-metrics-api
- collection_type: open
  name: KrakenD Service API
  slug: open-krakend-service-api
common:
- group: commercial
  href: https://artifacts.apis.io/krakend/plans/krakend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/krakend-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/krakend/rate-limits/krakend-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/krakend-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/krakend/finops/krakend-finops.yml
  title: ''
  type: FinOps
  url: finops/krakend-finops.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/krakend/krakend-ce/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/krakend/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/krakend/.github/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/krakend/krakend-ce/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/krakend/agentic-access/krakend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/krakend-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/krakend/security/krakend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krakend-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/krakend
- group: company
  title: ''
  type: Website
  url: https://www.krakend.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.krakend.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.krakend.io/docs/overview/introduction/
- group: company
  title: ''
  type: Blog
  url: https://www.krakend.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/krakend/krakend-ce/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/krakend
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/krakend/krakend-ce
- group: operate
  title: ''
  type: Community
  url: https://community.krakend.io/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/krakend
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/krakend/krakend-ce/issues
- group: build
  title: ''
  type: Developer Tools
  url: https://designer.krakend.io/
- group: docs
  href: https://artifacts.apis.io/krakend/json-schema/service-config.json
  title: ''
  type: JSONSchema
  url: json-schema/service-config.json
- group: design
  href: https://artifacts.apis.io/krakend/json-ld/krakend-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/krakend-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://www.krakend.io/partners/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/krakend/mcp-server
- group: commercial
  href: https://artifacts.apis.io/krakend/terms/krakend-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/krakend-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/krakend/data-license/krakend-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/krakend-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/krakend/claude-code-plugin
created: '2026-03-18'
description: KrakenD is a stateless, distributed, high-performance open-source API gateway written in Go, focused on API aggregation, transformation, and security with a declarative configuration approach.
finops:
- has_sources: true
  method: generated
  name: KrakenD Finops
  primary_unit: ''
  service_category: API Management
  slug: krakend-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/krakend.png
json_schemas:
- name: KrakenD Async Agent
  property_count: 6
  slug: async-agent
- name: KrakenD Backend
  property_count: 12
  slug: backend
- name: KrakenD Endpoint
  property_count: 12
  slug: endpoint
- name: KrakenD Plugin Configuration
  property_count: 2
  slug: plugin
- name: KrakenD Service Configuration
  property_count: 17
  slug: service-config
- name: KrakenD TLS Configuration
  property_count: 10
  slug: tls
jsonld:
- class_count: 0
  name: Krakend Context
  property_count: 6
  slug: krakend-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: KrakenD
nav: Providers
network: true
overview: 'KrakenD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Debug API, Health API, Metrics API, and 2 more. Tagged areas include Aggregation, API Gateway, Go, and Open Source.


  The KrakenD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KrakenD''s developer surface includes documentation, getting-started guide, engineering blog, changelog, Stack Overflow tag, and 23 more developer resources.'
plans:
- name: KrakenD Plans Pricing
  plan_count: 2
  slug: krakend-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: KrakenD Rate Limits
  slug: krakend-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: KrakenD — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: krakend-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: 6.13
      facet: open_source
      score: 95.6
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.5
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.7
    catalog_earned_first_party: 0.0
    catalog_gap: 74.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 53.9
    developer_ergonomics: 41.2
    discoverability: 46.7
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 95.6
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/krakend/krakend-2026-06-20T184150.png
security:
- kind: domain-security
  name: KrakenD Domain Security
  slug: krakend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: krakend
tags:
- Aggregation
- API Gateway
- Go
- Open Source
website: https://www.krakend.io/
---
