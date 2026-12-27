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
    agent_skills: verified
    agentic_access: false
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: DBOS Transact is a durable execution library that decorates application functions with workflow, step, transaction, scheduled, and Kafka consumer semantics, persisting all state to Postgres so workflo
  name: DBOS Transact
  slug: dbos
- description: DBOS Cloud is the managed, serverless hosting platform for DBOS workflows, queues, and scheduled jobs. The CLI deploys and manages DBOS applications and provides a graphical observability UI.
  name: DBOS Cloud
  slug: dbos-cloud
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/dbos/plans/dbos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dbos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dbos/rate-limits/dbos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dbos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dbos/finops/dbos-finops.yml
  title: ''
  type: FinOps
  url: finops/dbos-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dbos-inc/dbos-transact-py/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/dbos-inc/dbos-transact-py/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/dbos-inc/dbos-transact-py/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/dbos-inc/dbos-transact-py/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/dbos/security/dbos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dbos-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dbos-inc
- group: company
  title: ''
  type: Website
  url: https://www.dbos.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dbos.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dbos-inc
- group: start
  title: ''
  type: Console
  url: https://console.dbos.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dbos.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.dbos.dev/blog
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/dbos
- group: design
  href: https://artifacts.apis.io/dbos/json-ld/dbos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dbos-context.jsonld
- group: design
  href: https://artifacts.apis.io/dbos/vocabulary/dbos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dbos-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dbos/rules/dbos-rules.yml
  title: ''
  type: Rules
  url: rules/dbos-rules.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.dbos.dev/partners
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/dbos-inc/dbos-mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.dbos.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/dbos/data-license/dbos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dbos-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dbos-inc/agent-skills
created: '2026-03-27'
description: DBOS is a durable execution platform built on Postgres for running resilient workflows, scheduled jobs, durable queues, and Kafka consumers. The core library (DBOS Transact) is available for Python, TypeScript, Go, and Java, with a managed serverless runtime offered as DBOS Cloud.
finops:
- has_sources: false
  method: generated
  name: DBOS Finops
  primary_unit: request
  service_category: API
  slug: dbos-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dbos.png
json_schemas:
- name: DBOS Workflow
  property_count: 4
  slug: workflow
jsonld:
- class_count: 0
  name: Dbos Context
  property_count: 6
  slug: dbos-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: DBOS
nav: Providers
network: true
overview: 'DBOS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Composition, Durable Execution, PostgreSQL, Queues, and Scheduled Jobs.


  The DBOS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  DBOS''s developer surface includes documentation, developer console, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: DBOS Plans Pricing
  plan_count: 3
  slug: dbos-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: DBOS Rate Limits
  slug: dbos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: DBOS — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: dbos-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: DBOS API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: dbos-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: base
      contribution: 2.26
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 27.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.4
    catalog_earned_first_party: 0.0
    catalog_gap: 57.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 16.5
    developer_ergonomics: 34.2
    discoverability: 63.3
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 28.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dbos/dbos-2026-06-20T175736.png
security:
- kind: domain-security
  name: DBOS Domain Security
  slug: dbos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dbos
tags:
- API Composition
- Durable Execution
- PostgreSQL
- Queues
- Scheduled Jobs
- Workflows
website: https://www.dbos.dev/
---
