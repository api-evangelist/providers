---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 94
  human_in_the_loop: 0
  name: Nozomio Labs Agentic Access
  operation_count: 170
  slug: nozomio-agentic-access
  summary_line: 170 operations · 94 acting
api_count: 2
apis:
- baseURL: https://apigcp.trynia.ai/v2
  baseurl_source: declared
  description: The Oracle API from Nozomio Labs, for oracle.
  name: Nozomio Labs Oracle API
  slug: nozomio-oracle-api
- baseURL: https://apigcp.trynia.ai/v2
  baseurl_source: declared
  description: The v2-api API from Nozomio Labs, for v2-api.
  name: Nozomio Labs V2 API
  slug: nozomio-v2-api-api
artifact_total: 27
common:
- group: build
  href: https://artifacts.apis.io/nozomio/integrations/nozomio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nozomio-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/nozomio/agentic-access/nozomio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nozomio-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nozomio/rate-limits/nozomio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nozomio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nozomio/plans/nozomio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nozomio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nozomio/rules/nozomio-rules.yml
  title: ''
  type: Spectral
  url: rules/nozomio-rules.yml
- group: design
  href: https://artifacts.apis.io/nozomio/json-ld/nozomio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nozomio-context.jsonld
- group: design
  href: https://artifacts.apis.io/nozomio/vocabulary/nozomio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nozomio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nozomio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nozomio/data-model/nozomio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nozomio-data-model.yml
- group: build
  href: https://artifacts.apis.io/nozomio/cli/nozomio-cli.yml
  title: ''
  type: CLI
  url: cli/nozomio-cli.yml
- group: design
  href: https://artifacts.apis.io/nozomio/conventions/nozomio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nozomio-conventions.yml
- group: design
  href: https://artifacts.apis.io/nozomio/conventions/nozomio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nozomio-conventions.yml
- group: start
  href: https://artifacts.apis.io/nozomio/sandbox/nozomio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nozomio-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/nozomio/authentication/nozomio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nozomio-authentication.yml
- group: operate
  href: https://artifacts.apis.io/nozomio/lifecycle/nozomio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nozomio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nozomio/lifecycle/nozomio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nozomio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nozomio/errors/nozomio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nozomio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nozomio/conformance/nozomio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nozomio-conformance.yml
- group: other
  href: https://artifacts.apis.io/nozomio/overlays/nozomio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nozomio-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nozomio/a2a/nozomio-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nozomio-a2a.yml
- group: build
  href: https://artifacts.apis.io/nozomio/mcp/nozomio-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nozomio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nozomio/mcp/nozomio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nozomio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nozomio/well-known/nozomio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nozomio-well-known.yml
- group: other
  href: https://artifacts.apis.io/nozomio/hosts/nozomio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nozomio-hosts.yml
- group: other
  href: https://artifacts.apis.io/nozomio/vendors/nozomio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nozomio-vendors.yml
- group: build
  href: https://artifacts.apis.io/nozomio/packages/nozomio-packages.yml
  title: ''
  type: Packages
  url: packages/nozomio-packages.yml
- group: auth
  href: https://artifacts.apis.io/nozomio/security/nozomio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nozomio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nozomio.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nozomio-labs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trynia.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trynia.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trynia.ai/welcome
- group: build
  title: ''
  type: SDKs
  url: https://docs.trynia.ai/sdk/quickstart
- group: operate
  title: ''
  type: Changelog
  url: https://docs.trynia.ai/changelog/overview
- group: company
  title: ''
  type: Blog
  url: https://trynia.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://trynia.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.trynia.ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/nozomioai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trynia
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/BBSwUMrrfn
created: '2026-12-23'
description: Nozomio Labs is a Y Combinator-backed product lab building context infrastructure for AI agents. The company develops Nia, an agentic search and indexing layer that lets AI assistants retrieve, traverse, and cite external and internal data sources such as code repositories, documentation, PDFs, HuggingFace datasets, Slack, Google Drive, and the web through a single API, CLI, Skill, or MCP server. It also builds Folk, a consumer AI characters and stories app.
image: https://www.nozomio.com/nia.svg
json_schemas:
- name: ContextShareRequest
  property_count: 12
  slug: nozomio-context-share-request
- name: ContextShareResponse
  property_count: 17
  slug: nozomio-context-share-response
- name: QuerySearchRequest
  property_count: 22
  slug: nozomio-query-search-request
- name: SourceCreateRequest
  property_count: 35
  slug: nozomio-source-create-request
- name: Source
  property_count: 13
  slug: nozomio-source
- name: UniversalSearchRequestWithMode
  property_count: 19
  slug: nozomio-universal-search-request-with-mode
jsonld:
- class_count: 120
  name: Nozomio Context
  property_count: 332
  slug: nozomio-context
layout: provider
mcp_servers:
- description: Nia's Model Context Protocol server exposes the Nia agentic search and indexing platform (repositories, documentation, research papers, HuggingFace datasets, local folders, Slack, Google Drive, packag
  name: Nia MCP Server
  slug: nia-mcp-server
modified: '2026-12-25'
name: Nozomio Labs
nav: Providers
network: true
overview: 'Nozomio Labs publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Oracle API and V2 API. Tagged areas include Company, Artificial Intelligence, AI Agents, Developer Tools, and Agentic Search.


  The Nozomio Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nozomio Labs'' developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, changelog, and 33 more developer resources.'
plans:
- name: Nozomio Labs Plans Pricing
  plan_count: 5
  slug: nozomio-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 27
  name: Nozomio Labs Rate Limits
  slug: nozomio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Nozomio Labs API Rules
  rule_count: 41
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 10
  slug: nozomio-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.05
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 66.1
    developer_ergonomics: 71.5
    discoverability: 68.3
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nozomio Labs Authentication
  slug: nozomio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nozomio Labs Domain Security
  slug: nozomio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 11
skills:
- name: nozomio-context-sharing
  slug: nozomio-context-sharing
  url: https://artifacts.apis.io/nozomio/skills/nozomio-context-sharing.md
- name: nozomio-data-extraction
  slug: nozomio-data-extraction
  url: https://artifacts.apis.io/nozomio/skills/nozomio-data-extraction.md
- name: nozomio-document-agent
  slug: nozomio-document-agent
  url: https://artifacts.apis.io/nozomio/skills/nozomio-document-agent.md
- name: nozomio-index-source
  slug: nozomio-index-source
  url: https://artifacts.apis.io/nozomio/skills/nozomio-index-source.md
- name: nozomio-live-github
  slug: nozomio-live-github
  url: https://artifacts.apis.io/nozomio/skills/nozomio-live-github.md
- name: nozomio-nia-skill
  slug: nozomio-nia-skill
  url: https://artifacts.apis.io/nozomio/skills/nozomio-nia-skill.md
- name: nozomio-oracle-research
  slug: nozomio-oracle-research
  url: https://artifacts.apis.io/nozomio/skills/nozomio-oracle-research.md
- name: nozomio-package-search
  slug: nozomio-package-search
  url: https://artifacts.apis.io/nozomio/skills/nozomio-package-search.md
- name: nozomio-tracer-github
  slug: nozomio-tracer-github
  url: https://artifacts.apis.io/nozomio/skills/nozomio-tracer-github.md
- name: nozomio-unified-search
  slug: nozomio-unified-search
  url: https://artifacts.apis.io/nozomio/skills/nozomio-unified-search.md
- name: nozomio-vault-workflow
  slug: nozomio-vault-workflow
  url: https://artifacts.apis.io/nozomio/skills/nozomio-vault-workflow.md
slug: nozomio
tags:
- Company
- Artificial Intelligence
- AI Agents
- Developer Tools
- Agentic Search
- Context
- MCP
- Y Combinator
website: https://www.nozomio.com/
---
