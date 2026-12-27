---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    auth_clarity: false
    cli: full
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ReSynapse.dev Agentic Access
  operation_count: 1
  slug: resynapse-dev-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server, listed in the MCP Registry as io.github.JoviDeCroock/pracht-docs, exposing read-only docs_search, docs_read and docs_list tools over the pracht framework documentati
  name: pracht Docs MCP Server
  slug: pracht-docs-mcp
- description: 'Local stdio MCP server shipped in the @pracht/cli npm package (MCP Registry io.github.JoviDeCroock/pracht) that gives coding agents a pracht app graph: route, API and capability inspection, diagnostic'
  name: pracht dev-mcp
  slug: pracht-dev-mcp
- baseURL: https://resynapse-email.decroockjovi.workers.dev
  baseurl_source: declared
  description: The ReSynapse Contact API API from ReSynapse.dev, for resynapse contact api.
  name: ReSynapse.dev ReSynapse Contact API
  slug: resynapse-dev-resynapse-contact-api-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/resynapse-dev/agentic-access/resynapse-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/resynapse-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/resynapse-dev/rate-limits/resynapse-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resynapse-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/resynapse-dev/rules/resynapse-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/resynapse-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/resynapse-dev/json-ld/resynapse-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/resynapse-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/resynapse-dev/vocabulary/resynapse-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/resynapse-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/resynapse-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/resynapse-dev/data-model/resynapse-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/resynapse-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/resynapse-dev/cli/resynapse-dev-cli.yml
  title: ''
  type: CLI
  url: cli/resynapse-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/resynapse-dev/changelog/resynapse-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/resynapse-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/resynapse-dev/conventions/resynapse-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/resynapse-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/resynapse-dev/errors/resynapse-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/resynapse-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/resynapse-dev/conformance/resynapse-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resynapse-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resynapse-dev/llms/resynapse-dev-pracht-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resynapse-dev-pracht-llms.txt
- group: agent
  href: https://artifacts.apis.io/resynapse-dev/llms/resynapse-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resynapse-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/resynapse-dev/mcp/resynapse-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/resynapse-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/resynapse-dev/mcp/resynapse-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/resynapse-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/resynapse-dev/well-known/resynapse-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resynapse-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/resynapse-dev/hosts/resynapse-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/resynapse-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/resynapse-dev/integrations/resynapse-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/resynapse-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/resynapse-dev/vendors/resynapse-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/resynapse-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/resynapse-dev/packages/resynapse-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/resynapse-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/resynapse-dev/packages/resynapse-dev-packages.yml
  title: ''
  type: Packages
  url: packages/resynapse-dev-packages.yml
- group: company
  title: ''
  type: Website
  url: https://resynapse.dev/
- group: auth
  href: https://artifacts.apis.io/resynapse-dev/security/resynapse-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resynapse-dev-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://resynapse.dev/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://pracht.resynapse.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://pracht.resynapse.dev/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JoviDeCroock
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resynapse.dev/privacy/
- group: company
  title: ''
  type: Blog
  url: https://jovidecroock.com/blog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://resynapse.dev/privacy/
created: '2026-12-24'
description: ReSynapse.dev (ReSynapse Engineering CommV, Aalst, Belgium) is the founder-led software consultancy of Jovi De Croock, a Preact core maintainer and urql / GQL.tada core team member, covering technical architecture, React and Preact, GraphQL, web performance, product engineering and practical AI features. It publishes a small public contact API described by an OpenAPI 3.1 document and an RFC 9727 API catalog, and builds pracht, an open-source full-stack Preact framework whose documentation is served as a remote MCP server and whose CLI ships a local stdio MCP server (pracht dev-mcp) for coding agents.
image: https://resynapse.dev/og-image.png
json_schemas:
- name: ContactInquiry
  property_count: 4
  slug: resynapse-dev-contact-inquiry
jsonld:
- class_count: 2
  name: Resynapse Dev Context
  property_count: 5
  slug: resynapse-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at pracht.resynapse.dev; 23 tools listed.
  name: pracht MCP servers (ReSynapse)
  slug: pracht-docs
modified: '2026-12-24'
name: ReSynapse.dev
nav: Providers
network: true
overview: 'ReSynapse.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including ReSynapse Contact API, and 2 more. Tagged areas include Company, Consulting, Preact, Framework, and MCP.


  The ReSynapse.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReSynapse.dev''s developer surface includes CLI, changelog, API reference, documentation, getting-started guide, engineering blog, and 25 more developer resources.'
plans:
- name: ReSynapse.dev Plans Pricing
  plan_count: 0
  slug: resynapse-dev-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: ReSynapse.dev Rate Limits
  slug: resynapse-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: ReSynapse.dev API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: resynapse-dev-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.63
  coverage:
    artifact_dirs: 25
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 64.0
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ReSynapse.dev Domain Security
  slug: resynapse-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resynapse-dev
tags:
- Company
- Consulting
- Preact
- Framework
- MCP
- GraphQL
- Web Performance
- Agent Skills
website: https://resynapse.dev/
---
