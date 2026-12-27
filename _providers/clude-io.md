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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://clude.io/api/cortex
  baseurl_source: declared
  description: 'Clude hosted-mode REST API (base https://clude.io/api/cortex, Authorization: Bearer <api_key> on every endpoint except /register) for storing, recalling, linking and exporting agent memories. No provi'
  name: Clude API
  slug: clude-io-api
artifact_total: 13
common:
- group: build
  href: https://artifacts.apis.io/clude-io/integrations/clude-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clude-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/clude-io/rate-limits/clude-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clude-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/clude-io/rules/clude-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clude-io-rules.yml
- group: design
  href: https://artifacts.apis.io/clude-io/json-ld/clude-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clude-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/clude-io/vocabulary/clude-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clude-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clude-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clude-io/data-model/clude-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clude-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/clude-io/cli/clude-io-cli.yml
  title: ''
  type: CLI
  url: cli/clude-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/clude-io/changelog/clude-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clude-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/clude-io/conventions/clude-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clude-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clude-io/authentication/clude-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clude-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/clude-io/lifecycle/clude-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clude-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clude-io/lifecycle/clude-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clude-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clude-io/errors/clude-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clude-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clude-io/conformance/clude-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clude-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/clude-io/overlays/clude-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clude-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clude-io/llms/clude-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clude-io-llms.txt
- group: build
  href: https://artifacts.apis.io/clude-io/mcp/clude-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/clude-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clude-io/mcp/clude-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clude-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clude-io/well-known/clude-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clude-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/clude-io/hosts/clude-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clude-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/clude-io/vendors/clude-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clude-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/clude-io/packages/clude-io-packages.yml
  title: ''
  type: SDKs
  url: packages/clude-io-packages.yml
- group: build
  href: https://artifacts.apis.io/clude-io/packages/clude-io-packages.yml
  title: ''
  type: Packages
  url: packages/clude-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/clude-io/security/clude-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clude-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clude.io/
- group: docs
  title: ''
  type: Documentation
  url: https://clude.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://clude.io/install
- group: agent
  title: ''
  type: LLMsTxt
  url: https://clude.io/llms.txt
- group: agent
  title: ''
  type: LLMsFullTxt
  url: https://clude.io/llms-full.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sebbsssss/clude
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clude.io/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/cludeproject
created: '2026-12-24'
description: Clude is a cognitive memory engine for AI agents. It gives any agent persistent, typed memory (episodic, semantic, procedural, self-model and introspective) with hybrid retrieval across vector, keyword, tag and importance signals, differential decay, a bond-typed memory graph with entities, and autonomous dream cycles for consolidation, reflection and contradiction resolution. Developers integrate through the @clude/sdk npm package, a hosted REST API under clude.io/api/cortex authenticated with a Bearer API key, or an MCP server (local stdio via npx, or a remote Streamable HTTP connector at clude.io/api/mcp), in hosted, self-hosted (Supabase + pgvector) or local offline modes.
image: https://clude.io/logo/Clude-Icon-Blue.svg
json_schemas:
- name: PostApiCortexRecallRequest
  property_count: 2
  slug: clude-io-post-api-cortex-recall-request
- name: PostApiCortexRegisterRequest
  property_count: 1
  slug: clude-io-post-api-cortex-register-request
- name: PostApiCortexRegisterResponse
  property_count: 8
  slug: clude-io-post-api-cortex-register-response
- name: PostApiCortexStoreRequest
  property_count: 5
  slug: clude-io-post-api-cortex-store-request
jsonld:
- class_count: 4
  name: Clude Io Context
  property_count: 11
  slug: clude-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at clude.io requiring an API key; 8 tools listed.
  name: Clude Memory MCP
  slug: clude-memory-mcp
modified: '2026-12-24'
name: Clude
nav: Providers
network: true
overview: 'Clude is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Memory, MCP, and Retrieval.


  The Clude catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clude''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, and 28 more developer resources.'
plans:
- name: Clude Plans Pricing
  plan_count: 0
  slug: clude-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Clude Rate Limits
  slug: clude-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Clude API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: clude-io-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 35.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clude Authentication
  slug: clude-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clude Domain Security
  slug: clude-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: clude-io-store-and-recall-agent-memory
  slug: clude-io-store-and-recall-agent-memory
  url: https://artifacts.apis.io/clude-io/skills/clude-io-store-and-recall-agent-memory.md
slug: clude-io
tags:
- Company
- AI Agents
- Agent Memory
- MCP
- Retrieval
- Knowledge Graph
- Open Source
website: https://clude.io/
---
