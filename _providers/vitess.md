---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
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
    agentic_access: false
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
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: VTGate is the stateless proxy that routes queries to the appropriate VTTablet instances. It exposes a MySQL-compatible interface and a gRPC API that clients use to interact with the Vitess cluster, ha
  name: Vitess VTGate API
  slug: vtgate-api
- description: VTAdmin is the administrative web application and REST API for managing Vitess clusters. It provides endpoints for inspecting cluster topology, tablets, keyspaces, shards, schemas, and VReplication wo
  name: Vitess VTAdmin API
  slug: vtadmin-api
- description: VTCtld is the Vitess topology management daemon that exposes a gRPC and HTTP API for administrative operations on the cluster topology including creating and managing keyspaces, shards, tablets, and e
  name: Vitess VTCtld API
  slug: vtctld-api
- description: VReplication is the Vitess framework for replicating and transforming data streams within and across Vitess clusters. It powers features such as MoveTables, Reshard, Materialize, and CreateLookupVinde
  name: Vitess VReplication API
  slug: vreplication-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/vitess/plans/vitess-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vitess-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vitess/rate-limits/vitess-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vitess-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vitess/finops/vitess-finops.yml
  title: ''
  type: FinOps
  url: finops/vitess-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/vitessio/vitess/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/vitessio/vitess/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/vitessio/vitess/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/vitessio/vitess/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/vitessio/vitess/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/vitess/security/vitess-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitess-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/vitess/json-schema/vitess-topology-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/vitess-topology-schema.json
- group: design
  href: https://artifacts.apis.io/vitess/json-ld/vitess-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vitess-context.jsonld
- group: design
  href: https://artifacts.apis.io/vitess/json-structure/vitess-tablet-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/vitess-tablet-structure.json
- group: docs
  href: https://artifacts.apis.io/vitess/openapi/vitess-vtadmin-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/vitess-vtadmin-openapi.yml
- group: design
  href: https://artifacts.apis.io/vitess/rules/vitess-rules.yml
  title: ''
  type: SpectralRules
  url: rules/vitess-rules.yml
- group: design
  href: https://artifacts.apis.io/vitess/vocabulary/vitess-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vitess-vocabulary.yml
- group: company
  title: ''
  type: Website
  url: https://vitess.io
- group: docs
  title: ''
  type: Documentation
  url: https://vitess.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://vitess.io/docs/get-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vitessio
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/vitessio/vitess
- group: company
  title: ''
  type: Blog
  url: https://vitess.io/blog/
- group: operate
  title: ''
  type: Community
  url: https://vitess.io/community/
- group: operate
  title: ''
  type: Slack
  url: https://vitess.io/slack
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/vitessio/vitess/blob/main/changelog/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/vitess
- group: auth
  title: ''
  type: Security
  url: https://github.com/vitessio/vitess/blob/main/SECURITY.md
created: '2025'
description: Vitess is a CNCF graduated database clustering system for horizontal scaling of MySQL through generalized sharding. It provides MySQL protocol compatibility, automated resharding, query routing, and connection pooling, making it suitable for running large-scale MySQL deployments on Kubernetes or other container orchestration platforms.
examples:
- key_count: 2
  name: Vitess Vtadmin Gettablets Example
  slug: vitess-vtadmin-getTablets-example
- key_count: 2
  name: Vitess Vtadmin Getworkflows Example
  slug: vitess-vtadmin-getWorkflows-example
finops:
- has_sources: true
  method: generated
  name: Vitess Finops
  primary_unit: ''
  service_category: Open Source Database
  slug: vitess-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vitess.png
json_schemas:
- name: Vitess Topology
  property_count: 0
  slug: vitess-topology
json_structures:
- name: Vitess Tablet Structure
  property_count: 0
  slug: vitess-tablet-structure
jsonld:
- class_count: 0
  name: Vitess Context
  property_count: 9
  slug: vitess-context
layout: provider
modified: '2026-05-03'
name: Vitess
nav: Providers
network: true
overview: 'Vitess is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including VTAdmin API, and 3 more. Tagged areas include Cloud-Native, CNCF, Database, Distributed Systems, and Graduated.


  The Vitess catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vitess'' developer surface includes documentation, getting-started guide, engineering blog, changelog, Stack Overflow tag, and 21 more developer resources.'
plans:
- name: Vitess Plans Pricing
  plan_count: 1
  slug: vitess-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Vitess Rate Limits
  slug: vitess-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Vitess — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: vitess-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Vitess API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 5
  slug: vitess-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: 6.92
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 30.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 36.5
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 37.5
  provenance:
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
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vitess/vitess-2026-06-20T201108.png
security:
- kind: domain-security
  name: Vitess Domain Security
  slug: vitess-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vitess
tags:
- Cloud-Native
- CNCF
- Database
- Distributed Systems
- Graduated
- MySQL
- Sharding
website: https://vitess.io
---
