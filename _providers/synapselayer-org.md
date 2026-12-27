---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Synapse Layer Agentic Access
  operation_count: 18
  slug: synapselayer-org-agentic-access
  summary_line: 18 operations · 9 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: ''
  name: Synapse Layer API
  slug: synapse-layer-api
- baseURL: https://forge.synapselayer.org
  baseurl_source: declared
  description: Agent discovery and metadata endpoints (served from marketing site)
  name: Synapse Layer Discovery API
  slug: synapselayer-org-discovery-api
- baseURL: https://forge.synapselayer.org
  baseurl_source: declared
  description: Store and recall memories
  name: Synapse Layer Memory API
  slug: synapselayer-org-memory-api
- baseURL: https://forge.synapselayer.org
  baseurl_source: declared
  description: Anonymous agentic trial onboarding
  name: Synapse Layer Onboarding API
  slug: synapselayer-org-onboarding-api
- baseURL: https://forge.synapselayer.org
  baseurl_source: declared
  description: Operational REST + MCP endpoints served by the Forge runtime
  name: Synapse Layer Operational API
  slug: synapselayer-org-operational-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/synapselayer-org/capabilities/synapselayer-org-capability-edges.yml
  title: Synapse Layer Business Capability Map
  type: CapabilityMap
  url: capabilities/synapselayer-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/synapselayer-org/agentic-access/synapselayer-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synapselayer-org-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/synapselayer-org/plans/synapselayer-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synapselayer-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/synapselayer-org/rules/synapselayer-org-rules.yml
  title: ''
  type: Spectral
  url: rules/synapselayer-org-rules.yml
- group: design
  href: https://artifacts.apis.io/synapselayer-org/json-ld/synapselayer-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/synapselayer-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/synapselayer-org/vocabulary/synapselayer-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synapselayer-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/synapselayer-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/synapselayer-org/data-model/synapselayer-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synapselayer-org-data-model.yml
- group: auth
  href: https://artifacts.apis.io/synapselayer-org/security/synapselayer-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/synapselayer-org-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/synapselayer-org/errors/synapselayer-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/synapselayer-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/synapselayer-org/conformance/synapselayer-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synapselayer-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/synapselayer-org/llms/synapselayer-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synapselayer-org-llms.txt
- group: other
  href: https://artifacts.apis.io/synapselayer-org/a2a/synapselayer-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/synapselayer-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/synapselayer-org/mcp/synapselayer-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/synapselayer-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/synapselayer-org/well-known/synapselayer-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/synapselayer-org-security.txt
- group: auth
  href: https://artifacts.apis.io/synapselayer-org/well-known/synapselayer-org-forge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/synapselayer-org-forge-security.txt
- group: agent
  href: https://artifacts.apis.io/synapselayer-org/well-known/synapselayer-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synapselayer-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/synapselayer-org/hosts/synapselayer-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/synapselayer-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/synapselayer-org/vendors/synapselayer-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/synapselayer-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/synapselayer-org/packages/synapselayer-org-packages.yml
  title: ''
  type: SDKs
  url: packages/synapselayer-org-packages.yml
- group: build
  href: https://artifacts.apis.io/synapselayer-org/packages/synapselayer-org-packages.yml
  title: ''
  type: Packages
  url: packages/synapselayer-org-packages.yml
- group: start
  title: ''
  type: Login
  url: https://forge.synapselayer.org/login
- group: auth
  href: https://artifacts.apis.io/synapselayer-org/authentication/synapselayer-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synapselayer-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/synapselayer-org/security/synapselayer-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/synapselayer-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/synapselayer-org/security/synapselayer-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synapselayer-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synapselayer.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://synapselayer.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://synapselayer.org/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://synapselayer.org/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://synapselayer.org/connect
- group: operate
  title: ''
  type: Support
  url: https://synapselayer.org/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SynapseLayer
- group: commercial
  title: ''
  type: Pricing
  url: https://synapselayer.org/.well-known/pricing.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synapselayer.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synapselayer.org/terms
created: '2026-11-26'
description: Synapse Layer provides trust infrastructure for AI agents, offering a shared memory layer that stores decisions, preferences, and project rules across applications, models, and sessions. It enables AI agents to retain knowledge, avoid redundant problem solving, and securely share information, targeting solo developers, startups, product teams, fintechs, agencies, and autonomous agents worldwide.
image: https://synapselayer.org/synapse-share-memoria-v1.webp
jsonld:
- class_count: 1
  name: Synapselayer Org Context
  property_count: 2
  slug: synapselayer-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at forge.synapselayer.org.
  name: Synapse Layer MCP Server
  slug: synapselayer-org-mcp-yml
modified: '2026-11-26'
name: Synapse Layer
nav: Providers
network: true
overview: 'Synapse Layer publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, Memory API, Onboarding API, and 2 more. Tagged areas include Company, Artificial Intelligence, Trust, Infrastructure, and Agents.


  The Synapse Layer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Synapse Layer''s developer surface includes authentication, API reference, documentation, getting-started guide, support, pricing, and 29 more developer resources.'
plans:
- name: Synapse Layer Plans Pricing
  plan_count: 1
  slug: synapselayer-org-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Synapse Layer API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: synapselayer-org-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 59.9
    developer_ergonomics: 62.2
    discoverability: 68.3
    operational_transparency: 14.3
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Synapse Layer Authentication
  slug: synapselayer-org-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Synapse Layer Domain Security
  slug: synapselayer-org-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Synapse Layer Vulnerability Disclosure
  slug: synapselayer-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: synapselayer-org-auth-check
  slug: synapselayer-org-auth-check
  url: https://artifacts.apis.io/synapselayer-org/skills/synapselayer-org-auth-check.md
- name: synapselayer-org-capture-encrypted-memory
  slug: synapselayer-org-capture-encrypted-memory
  url: https://artifacts.apis.io/synapselayer-org/skills/synapselayer-org-capture-encrypted-memory.md
slug: synapselayer-org
tags:
- Company
- Artificial Intelligence
- Trust
- Infrastructure
- Agents
website: https://synapselayer.org/
---
