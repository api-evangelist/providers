---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: RisingWave Agentic Access
  operation_count: 3
  slug: risingwave-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 6
apis:
- description: PostgreSQL-compatible SQL interface for ingesting streaming data, defining materialized views, running analytical queries, and managing streaming jobs. Accessible via psql, JDBC, and any PostgreSQL-co
  name: RisingWave SQL API
  slug: sql-api
- description: Model Context Protocol server that connects AI agents to running RisingWave instances, exposing over 100 tools for querying, schema inspection, DDL operations, streaming job monitoring, and cluster ma
  name: RisingWave MCP Server
  slug: mcp-server
- description: 'The RisingWave Cloud CLI (rwc) provides infrastructure management for RisingWave Cloud, including cluster provisioning, authentication, snapshots, and agent skill installation. Supports install of AI '
  name: RisingWave Cloud CLI
  slug: cloud-api
- baseURL: https://docs.risingwave.com
  baseurl_source: declared
  description: The Events API from RisingWave — 1 operation(s) for events.
  name: RisingWave Events API
  slug: risingwave-events-api
- baseURL: https://docs.risingwave.com
  baseurl_source: declared
  description: The Healthz API from RisingWave — 1 operation(s) for healthz.
  name: RisingWave Healthz API
  slug: risingwave-healthz-api
- baseURL: https://docs.risingwave.com
  baseurl_source: declared
  description: The Sql API from RisingWave — 1 operation(s) for sql.
  name: RisingWave Sql API
  slug: risingwave-sql-api
artifact_total: 21
collections:
- collection_type: open
  name: RisingWave Events API
  slug: open-risingwave-events-api
- collection_type: open
  name: RisingWave Events Healthz API
  slug: open-risingwave-healthz-api
- collection_type: open
  name: RisingWave Events Sql API
  slug: open-risingwave-sql-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/risingwavelabs/risingwave-mcp/issues
- group: agent
  href: https://artifacts.apis.io/risingwave/agentic-access/risingwave-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/risingwave-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/risingwave/security/risingwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/risingwave-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/risingwavelabs/agent-skills
- group: company
  title: ''
  type: Website
  url: https://risingwave.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.risingwave.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/risingwavelabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/risingwave
- group: other
  title: ''
  type: X
  url: https://x.com/RisingWaveLabs
- group: company
  title: ''
  type: Blog
  url: https://risingwave.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://risingwave.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.risingwave.com/changelog/release-notes
- group: operate
  title: ''
  type: Slack
  url: https://go.risingwave.com/slack
- group: commercial
  href: https://artifacts.apis.io/risingwave/plans/risingwave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/risingwave-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/risingwave/rate-limits/risingwave-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/risingwave-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/risingwave/finops/risingwave-finops.yml
  title: ''
  type: FinOps
  url: finops/risingwave-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/risingwavelabs/box0
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/risingwavelabs/wavelet
created: '2026-06-12'
description: RisingWave is a distributed SQL streaming platform that continuously ingests event streams from Kafka, Kinesis, and other sources, transforms them using PostgreSQL-compatible SQL, and serves low-latency results through incrementally maintained materialized views. It delivers sub-100ms freshness for operational workloads and supports streaming analytics via Apache Iceberg integration with exactly-once semantics. The platform offers a decoupled compute and storage architecture for cost efficiency, with transparent dynamic scaling and instant failure recovery. RisingWave is available as open-source (Apache 2.0), as a managed cloud service (RisingWave Cloud) on AWS, GCP, and Azure, and as a self-managed deployment on Kubernetes.
examples:
- key_count: 3
  name: RisingWave Execute Sql Example
  slug: risingwave-execute-sql-example
- key_count: 3
  name: RisingWave Ingest Event Example
  slug: risingwave-ingest-event-example
finops:
- has_sources: true
  method: generated
  name: RisingWave Finops
  primary_unit: ''
  service_category: Database
  slug: risingwave-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/risingwave.png
json_schemas:
- name: QueryResponse
  property_count: 4
  slug: risingwave-query-response
jsonld:
- class_count: 19
  name: Risingwave Context
  property_count: 5
  slug: risingwave-context
layout: provider
modified: '2026-06-12'
name: RisingWave
nav: Providers
network: true
overview: 'RisingWave is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Events API, Healthz API, Sql API, and 3 more. Tagged areas include Streaming, SQL, Database, Real-Time, and Kafka.


  The RisingWave catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RisingWave''s developer surface includes documentation, engineering blog, pricing, changelog, and 14 more developer resources.'
plans:
- name: RisingWave Plans Pricing
  plan_count: 4
  slug: risingwave-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: RisingWave Rate Limits
  slug: risingwave-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RisingWave — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: risingwave-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.9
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
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.85
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 60.1
    developer_ergonomics: 22.6
    discoverability: 78.6
    operational_transparency: 26.2
  previous_composite: 32.9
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
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/risingwave/risingwave-2026-06-20T193128.png
security:
- kind: domain-security
  name: RisingWave Domain Security
  slug: risingwave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: risingwave-best-practices
  slug: risingwave-best-practices
- name: risingwave
  slug: risingwave
slug: risingwave
tags:
- Streaming
- SQL
- Database
- Real-Time
- Kafka
- Materialized Views
- PostgreSQL
- Apache Iceberg
website: https://risingwave.com/
---
