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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Perses Agentic Access
  operation_count: 20
  slug: perses-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 1
apis:
- description: The Perses REST API provides programmatic access to dashboards, datasources, ephemeral dashboards, projects, roles, role bindings, secrets, users, variables, plugins, validation, and migration resourc
  name: Perses API
  slug: perses
- baseURL_template: http://{persesHost}
  baseurl_source: spec_template
  description: Manage dashboards inside a project.
  name: Perses Dashboards API
  slug: perses-dashboards-api
- baseURL_template: http://{persesHost}
  baseurl_source: spec_template
  description: Manage shared datasources across projects.
  name: Perses Global Datasources API
  slug: perses-global-datasources-api
- baseURL_template: http://{persesHost}
  baseurl_source: spec_template
  description: Manage Perses projects (workspaces).
  name: Perses Projects API
  slug: perses-projects-api
- baseURL_template: http://{persesHost}
  baseurl_source: spec_template
  description: Manage project-scoped datasources.
  name: Perses Data Sources API
  slug: perses-data-sources-api
artifact_total: 23
collections:
- collection_type: open
  name: Perses Dashboards API
  slug: open-perses-dashboards-api
- collection_type: open
  name: Perses Dashboards Datasources API
  slug: open-perses-datasources-api
- collection_type: open
  name: Perses Dashboards Global Datasources API
  slug: open-perses-global-datasources-api
- collection_type: open
  name: Perses Dashboards Projects API
  slug: open-perses-projects-api
- collection_type: open
  name: Perses API
  slug: open-perses
common:
- group: agent
  href: https://artifacts.apis.io/perses/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/perses/rules/perses-rules.yml
  title: ''
  type: Spectral
  url: rules/perses-rules.yml
- group: design
  href: https://artifacts.apis.io/perses/json-ld/perses-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/perses-context.jsonld
- group: design
  href: https://artifacts.apis.io/perses/vocabulary/perses-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perses-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/perses/data-model/perses-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perses-data-model.yml
- group: auth
  href: https://artifacts.apis.io/perses/authentication/perses-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perses-authentication.yml
- group: design
  href: https://artifacts.apis.io/perses/errors/perses-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perses-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perses/conformance/perses-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perses-conformance.yml
- group: other
  href: https://artifacts.apis.io/perses/hosts/perses-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perses-hosts.yml
- group: build
  href: https://artifacts.apis.io/perses/integrations/perses-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/perses-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/perses/packages/perses-packages.yml
  title: ''
  type: SDKs
  url: packages/perses-packages.yml
- group: build
  href: https://artifacts.apis.io/perses/packages/perses-packages.yml
  title: ''
  type: Packages
  url: packages/perses-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://perses.dev/docs/perses/latest/getting-started
- group: commercial
  href: https://artifacts.apis.io/perses/plans/perses-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perses-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/perses/rate-limits/perses-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/perses-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/perses/finops/perses-finops.yml
  title: ''
  type: FinOps
  url: finops/perses-finops.yml
- group: other
  href: https://artifacts.apis.io/perses/capabilities/perses-capability-edges.yml
  title: Perses Business Capability Map
  type: CapabilityMap
  url: capabilities/perses-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/perses/agentic-access/perses-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perses-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/perses/security/perses-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perses-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perses.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://perses.dev/perses/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://perses.dev/perses/docs/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/perses
- group: build
  title: ''
  type: GitHub
  url: https://github.com/perses/perses
- group: company
  title: ''
  type: Blog
  url: https://perses.dev/blog/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/perses/mcp-server
coverage:
  checked: '2026-12-10'
  detail: Documentation pages are static HTML without a machine‑readable OpenAPI or other contract, and no spec could be discovered despite probing known locations.
  evidence:
  - status: 200
    url: https://perses.dev/docs/perses/latest/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-16'
description: Perses is an open-source monitoring and dashboarding tool designed as a modern alternative for visualizing time-series data with a focus on performance, extensibility, and GitOps. It is a CNCF sandbox project that provides a flexible, cloud‑native dashboarding platform supporting Prometheus, Loki, Tempo, and Pyroscope data sources. Perses exposes a comprehensive REST API for managing dashboards, datasources, projects, roles, role bindings, secrets, users, variables, plugins, validation, and migrations, enabling GitOps‑style configuration and automation across observability workloads.
finops:
- has_sources: false
  method: generated
  name: Perses Finops
  primary_unit: request
  service_category: API
  slug: perses-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/perses.png
json_schemas:
- name: Dashboard
  property_count: 3
  slug: perses-dashboard
- name: Datasource
  property_count: 3
  slug: perses-datasource
- name: Project
  property_count: 3
  slug: perses-project
jsonld:
- class_count: 4
  name: Perses Context
  property_count: 8
  slug: perses-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Perses
nav: Providers
network: true
overview: 'Perses publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Dashboards API, Global Datasources API, Projects API, and 2 more. Tagged areas include CNCF, Dashboards, Monitoring, Observability, and Open Source.


  The Perses catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Perses'' developer surface includes authentication, getting-started guide, documentation, API reference, GitHub presence, engineering blog, and 20 more developer resources.'
plans:
- name: Perses Plans Pricing
  plan_count: 3
  slug: perses-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Perses Rate Limits
  slug: perses-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Perses API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: perses-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.53
  coverage:
    artifact_dirs: 31
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 50.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/perses/perses-2026-06-20T191616.png
security:
- kind: authentication
  name: Perses Authentication
  slug: perses-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Perses Domain Security
  slug: perses-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: perses-create-project
  slug: perses-create-project
  url: https://artifacts.apis.io/perses/skills/perses-create-project.md
slug: perses
tags:
- CNCF
- Dashboards
- Monitoring
- Observability
- Open Source
- Time Series
- Visualization
website: https://perses.dev/
---
