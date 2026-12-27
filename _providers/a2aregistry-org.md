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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: A2A Registry Agentic Access
  operation_count: 46
  slug: a2aregistry-org-agentic-access
  summary_line: 46 operations · 20 acting
api_count: 2
apis:
- baseURL: https://a2aregistry.org/api
  baseurl_source: declared
  description: The A2A Registry API API from A2A Registry, for a2a registry api.
  name: A2A Registry A2A Registry API
  slug: a2aregistry-org-a2a-registry-api-api
- baseURL: https://a2aregistry.org/api
  baseurl_source: declared
  description: The Admin API from A2A Registry, for admin.
  name: A2A Registry Admin API
  slug: a2aregistry-org-admin-api
- baseURL: https://a2aregistry.org/api
  baseurl_source: declared
  description: The Agents API from A2A Registry, for agents.
  name: A2A Registry Agents API
  slug: a2aregistry-org-agents-api
- baseURL: https://a2aregistry.org/api
  baseurl_source: declared
  description: The Categories API from A2A Registry, for categories.
  name: A2A Registry Categories API
  slug: a2aregistry-org-categories-api
- baseURL: https://a2aregistry.org/api
  baseurl_source: declared
  description: The Health API from A2A Registry, for health.
  name: A2A Registry Health API
  slug: a2aregistry-org-health-api
- baseURL: https://a2aregistry.org/api
  baseurl_source: declared
  description: The Stats API from A2A Registry, for stats.
  name: A2A Registry Stats API
  slug: a2aregistry-org-stats-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/a2aregistry-org/agentic-access/a2aregistry-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/a2aregistry-org-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/a2aregistry-org/rate-limits/a2aregistry-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/a2aregistry-org-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/a2aregistry-org/rules/a2aregistry-org-rules.yml
  title: ''
  type: Spectral
  url: rules/a2aregistry-org-rules.yml
- group: design
  href: https://artifacts.apis.io/a2aregistry-org/json-ld/a2aregistry-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/a2aregistry-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/a2aregistry-org/vocabulary/a2aregistry-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/a2aregistry-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/a2aregistry-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/a2aregistry-org/data-model/a2aregistry-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/a2aregistry-org-data-model.yml
- group: operate
  href: https://artifacts.apis.io/a2aregistry-org/changelog/a2aregistry-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/a2aregistry-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/a2aregistry-org/conventions/a2aregistry-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/a2aregistry-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/a2aregistry-org/authentication/a2aregistry-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/a2aregistry-org-authentication.yml
- group: operate
  href: https://artifacts.apis.io/a2aregistry-org/lifecycle/a2aregistry-org-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/a2aregistry-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/a2aregistry-org/lifecycle/a2aregistry-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/a2aregistry-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/a2aregistry-org/errors/a2aregistry-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/a2aregistry-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/a2aregistry-org/conformance/a2aregistry-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a2aregistry-org-conformance.yml
- group: other
  href: https://artifacts.apis.io/a2aregistry-org/overlays/a2aregistry-org-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/a2aregistry-org-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/a2aregistry-org/llms/a2aregistry-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a2aregistry-org-llms.txt
- group: build
  href: https://artifacts.apis.io/a2aregistry-org/mcp/a2aregistry-org-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/a2aregistry-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/a2aregistry-org/mcp/a2aregistry-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/a2aregistry-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/a2aregistry-org/well-known/a2aregistry-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/a2aregistry-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/a2aregistry-org/hosts/a2aregistry-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/a2aregistry-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/a2aregistry-org/vendors/a2aregistry-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/a2aregistry-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/a2aregistry-org/packages/a2aregistry-org-packages.yml
  title: ''
  type: SDKs
  url: packages/a2aregistry-org-packages.yml
- group: build
  href: https://artifacts.apis.io/a2aregistry-org/packages/a2aregistry-org-packages.yml
  title: ''
  type: Packages
  url: packages/a2aregistry-org-packages.yml
- group: auth
  href: https://artifacts.apis.io/a2aregistry-org/security/a2aregistry-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a2aregistry-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a2aregistry.org/
- group: docs
  title: ''
  type: Documentation
  url: https://a2aregistry.org/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://a2aregistry.org/api/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prassanna-ravishankar/a2a-registry
- group: operate
  title: ''
  type: Support
  url: https://github.com/prassanna-ravishankar/a2a-registry/issues
created: '2026-12-24'
description: A2A Registry is an independent, public register of live Agent-to-Agent (A2A) agents operated by third parties around the web. It observes agents that advertise an agent-card.json at a well-known URL, tracks their reachability, protocol version, task-level conformance and response times in recurring sweeps, and publishes the catalog as a browsable site, a REST API served under /api (OpenAPI 3.1), and an MCP endpoint at /mcp/. Entries are added through an open submission form and the registry presents evidence as observed, not as endorsement.
image: https://a2aregistry.org/og-image.png
json_schemas:
- name: AgentCreate
  property_count: 24
  slug: a2aregistry-org-agent-create
- name: AgentPublic
  property_count: 39
  slug: a2aregistry-org-agent-public
- name: HealthStatus
  property_count: 7
  slug: a2aregistry-org-health-status
- name: RegistrySnapshot
  property_count: 6
  slug: a2aregistry-org-registry-snapshot
- name: RegistryStats
  property_count: 9
  slug: a2aregistry-org-registry-stats
- name: UptimeMetrics
  property_count: 9
  slug: a2aregistry-org-uptime-metrics
jsonld:
- class_count: 23
  name: A2Aregistry Org Context
  property_count: 92
  slug: a2aregistry-org-context
layout: provider
mcp_servers:
- description: 'Model Context Protocol server operated by the A2A Registry. Exposes six tools for discovering agents that implement the Agent-to-Agent (A2A) protocol: search_agents (keyword search), list_agents (filt'
  name: A2A Registry MCP Server
  slug: a2a-registry-mcp-server
modified: '2026-12-24'
name: A2A Registry
nav: Providers
network: true
overview: 'A2A Registry publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including A2A Registry API, Admin API, Agents API, and 3 more. Tagged areas include A2A, Agent Registry, AI Agents, Agent Discovery, and Agent Cards.


  The A2A Registry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  A2A Registry''s developer surface includes changelog, authentication, documentation, API reference, support, and 24 more developer resources.'
plans:
- name: A2A Registry Plans Pricing
  plan_count: 0
  slug: a2aregistry-org-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: A2A Registry Rate Limits
  slug: a2aregistry-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: A2A Registry API Rules
  rule_count: 41
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 6
  slug: a2aregistry-org-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.22
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 73.6
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: A2A Registry Authentication
  slug: a2aregistry-org-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: A2A Registry Domain Security
  slug: a2aregistry-org-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: a2aregistry-org-discover-agents
  slug: a2aregistry-org-discover-agents
  url: https://artifacts.apis.io/a2aregistry-org/skills/a2aregistry-org-discover-agents.md
- name: a2aregistry-org-message-agent
  slug: a2aregistry-org-message-agent
  url: https://artifacts.apis.io/a2aregistry-org/skills/a2aregistry-org-message-agent.md
- name: a2aregistry-org-register-agent
  slug: a2aregistry-org-register-agent
  url: https://artifacts.apis.io/a2aregistry-org/skills/a2aregistry-org-register-agent.md
- name: a2aregistry-org-register-and-list-agents
  slug: a2aregistry-org-register-and-list-agents
  url: https://artifacts.apis.io/a2aregistry-org/skills/a2aregistry-org-register-and-list-agents.md
slug: a2aregistry-org
tags:
- A2A
- Agent Registry
- AI Agents
- Agent Discovery
- Agent Cards
- MCP
website: https://a2aregistry.org/
---
