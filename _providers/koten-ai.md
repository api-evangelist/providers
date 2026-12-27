---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 3
  name: Kōten Agentic Access
  operation_count: 69
  slug: koten-ai-agentic-access
  summary_line: 69 operations · 37 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: 'Stdio MCP server (PyPI zeus-dev-helper-mcp, run with uvx) that coaches humans and coding agents to a first green Zeus Client app: environment checks, readiness gates against a Zeus server, sample and '
  name: Zeus Dev Helper MCP
  slug: zeus-dev-helper-mcp
- baseURL: http://{zeus-host}:8080
  baseurl_source: declared
  description: Operator admin surface (port 9091 in dev) — buckets, scopes, named queries, audit, config. Backs the admin GUI; not intended for AI agents.
  name: Kōten Admin API
  slug: koten-ai-admin-api
- baseURL: http://{zeus-host}:8080
  baseurl_source: declared
  description: The contracts API from Kōten, for contracts.
  name: Kōten Contracts API
  slug: koten-ai-contracts-api
- baseURL: http://{zeus-host}:8080
  baseurl_source: declared
  description: Public API surface (port 8080 in dev) — what AI clients, agents, and end-user apps call. Auth, tools, ingest, and liveness probes live here.
  name: Kōten Public API
  slug: koten-ai-public-api
- baseURL: http://{zeus-host}:8080
  baseurl_source: declared
  description: The tools API from Kōten, for tools.
  name: Kōten Tools API
  slug: koten-ai-tools-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/koten-ai/agentic-access/koten-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/koten-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/koten-ai/rate-limits/koten-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/koten-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/koten-ai/rules/koten-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/koten-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/koten-ai/json-ld/koten-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/koten-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/koten-ai/vocabulary/koten-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/koten-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/koten-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/koten-ai/data-model/koten-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/koten-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/koten-ai/changelog/koten-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/koten-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/koten-ai/conventions/koten-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/koten-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/koten-ai/conventions/koten-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/koten-ai-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.koten.ai/zeus/developers/api/overview/
- group: design
  href: https://artifacts.apis.io/koten-ai/lifecycle/koten-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/koten-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/koten-ai/errors/koten-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/koten-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/koten-ai/errors/koten-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/koten-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/koten-ai/conformance/koten-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koten-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/koten-ai/overlays/koten-ai-zeus-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/koten-ai-zeus-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/koten-ai/mcp/koten-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/koten-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/koten-ai/mcp/koten-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/koten-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/koten-ai/hosts/koten-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/koten-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/koten-ai/integrations/koten-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/koten-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/koten-ai/vendors/koten-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/koten-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/koten-ai/packages/koten-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/koten-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/koten-ai/packages/koten-ai-packages.yml
  title: ''
  type: Packages
  url: packages/koten-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/koten-ai/authentication/koten-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/koten-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/koten-ai/security/koten-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koten-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koten.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.koten.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.koten.ai/zeus/developers/api/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.koten.ai/zeus-client/start/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/koten-ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Koten-ai-org
created: '2026-12-24'
description: Kōten (Kōten.ai) builds tooling that lets a company's own developers answer natural-language customer and internal questions on their own live, permissioned data. Its products are Zeus, a self-hosted knowledge graph and hybrid search engine for Couchbase Server that exposes a V2 verb API for AI agents and an admin API for operators; Zeus Client, Python and Go SDKs that orchestrate LLM agents against Zeus tools with contracts and hooks; Helios for analysts; and the Zeus Dev Helper, a stdio MCP server that coaches coding agents to a first working Zeus Client app.
image: https://koten.ai/assets/img/favicon.svg
json_schemas:
- name: AdminAuditEntry
  property_count: 14
  slug: koten-ai-admin-audit-entry
- name: NamedQuerySaveResponse
  property_count: 19
  slug: koten-ai-named-query-save-response
- name: NamedQuery
  property_count: 18
  slug: koten-ai-named-query
- name: Principal
  property_count: 9
  slug: koten-ai-principal
- name: ScopeZeusConfig
  property_count: 22
  slug: koten-ai-scope-zeus-config
- name: ToolEnvelope
  property_count: 7
  slug: koten-ai-tool-envelope
jsonld:
- class_count: 10
  name: Koten Ai Context
  property_count: 71
  slug: koten-ai-context
layout: provider
mcp_servers:
- description: Coach first Zeus Client app to green (stdio MCP).
  name: Zeus Dev Helper MCP
  slug: io-github-koten-ai-org-zeus-dev-helper
modified: '2026-12-24'
name: Kōten
nav: Providers
network: true
overview: 'Kōten publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Admin API, Contracts API, Public API, and 2 more. Tagged areas include Company, Artificial Intelligence, Knowledge Graph, Search, and Couchbase.


  The Kōten catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kōten''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, and 26 more developer resources.'
plans:
- name: Kōten Plans Pricing
  plan_count: 0
  slug: koten-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Kōten Rate Limits
  slug: koten-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Kōten API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 11
  slug: koten-ai-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 42.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.18
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 48.3
    discoverability: 65.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Kōten Authentication
  slug: koten-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Kōten Domain Security
  slug: koten-ai-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: manage-named-queries
  slug: koten-ai-manage-named-queries
  url: https://artifacts.apis.io/koten-ai/skills/koten-ai-manage-named-queries.md
- name: query-zeus-scope
  slug: koten-ai-query-zeus-scope
  url: https://artifacts.apis.io/koten-ai/skills/koten-ai-query-zeus-scope.md
slug: koten-ai
tags:
- Company
- Artificial Intelligence
- Knowledge Graph
- Search
- Couchbase
- MCP
- SDK
- Self-Hosted
website: https://koten.ai/
---
