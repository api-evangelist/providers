---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The direct HTTP API behind the Atlas CLI — the research graph, Library, runs, evidence, compute, and research surfaces. Bearer (thk_*) auth; JSON responses; Idempotency-Key on writes. Base https://app
  name: Atlas REST API
  slug: atlas-rest-api
artifact_total: 7
common:
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/synthetic-sciences/openscience
- group: company
  title: ''
  type: Website
  url: https://syntheticsciences.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.syntheticsciences.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.syntheticsciences.ai/atlas
- group: docs
  title: ''
  type: APIReference
  url: https://docs.syntheticsciences.ai/atlas/commands
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.syntheticsciences.ai/atlas/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.syntheticsciences.ai/atlas/billing
- group: start
  title: ''
  type: SignUp
  url: https://app.syntheticsciences.ai
- group: operate
  title: ''
  type: Support
  url: mailto:team@syntheticsciences.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synthetic-sciences
- group: other
  title: ''
  type: ProductSite
  url: https://tryatlas.sh
- group: agent
  href: https://artifacts.apis.io/synthetic-sciences/llms/synthetic-sciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synthetic-sciences-llms.txt
- group: build
  href: https://artifacts.apis.io/synthetic-sciences/packages/synthetic-sciences-packages.yml
  title: ''
  type: Packages
  url: packages/synthetic-sciences-packages.yml
- group: build
  href: https://artifacts.apis.io/synthetic-sciences/packages/synthetic-sciences-packages.yml
  title: ''
  type: SDKs
  url: packages/synthetic-sciences-packages.yml
- group: build
  href: https://artifacts.apis.io/synthetic-sciences/cli/synthetic-sciences-cli.yml
  title: ''
  type: CLI
  url: cli/synthetic-sciences-cli.yml
- group: agent
  href: https://artifacts.apis.io/synthetic-sciences/mcp/synthetic-sciences-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/synthetic-sciences-mcp.yml
- group: auth
  href: https://artifacts.apis.io/synthetic-sciences/authentication/synthetic-sciences-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synthetic-sciences-authentication.yml
- group: design
  href: https://artifacts.apis.io/synthetic-sciences/conventions/synthetic-sciences-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synthetic-sciences-conventions.yml
- group: design
  href: https://artifacts.apis.io/synthetic-sciences/conventions/synthetic-sciences-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/synthetic-sciences-conventions.yml
- group: design
  href: https://artifacts.apis.io/synthetic-sciences/errors/synthetic-sciences-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/synthetic-sciences-problem-types.yml
- group: design
  href: https://artifacts.apis.io/synthetic-sciences/lifecycle/synthetic-sciences-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synthetic-sciences-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/synthetic-sciences/data-model/synthetic-sciences-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synthetic-sciences-data-model.yml
- group: design
  href: https://artifacts.apis.io/synthetic-sciences/conformance/synthetic-sciences-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synthetic-sciences-conformance.yml
- group: agent
  href: https://artifacts.apis.io/synthetic-sciences/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/synthetic-sciences/security/synthetic-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synthetic-sciences-domain-security.yml
created: '2026-07-17'
description: 'Synthetic Sciences is a Y Combinator-backed AI research lab building foundation models for scientific discovery. Its flagship product, Atlas, is an agent-first research graph and infrastructure layer for autonomous science: durable typed nodes (hypotheses, experiment plans, recorded runs, evidence, decisions) linked into a shared, forkable map that humans and AI agents read and write directly over a REST API and the @synsci/atlas CLI. Atlas bundles a Library for indexing and grounded search over repos, docs, papers, and datasets, a cross-provider GPU compute marketplace, GEPA-based optimization and refereed autoresearch, and nine agent Skills. The lab also ships two open-source (Apache 2.0) projects: OpenScience, a model-agnostic AI workbench that runs the full research loop, and Delphi, a self-hosted MCP server that gives coding agents semantic context over code, papers, and HuggingFace datasets.'
image: https://app.syntheticsciences.ai/synsc-logo.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 29 tools listed.
  name: Synthetic Sciences MCP Server
  slug: synsci-delphi
modified: '2026-07-21'
name: Synthetic Sciences
nav: Providers
network: true
overview: 'Synthetic Sciences is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Scientific Research, and Developer Tools.


  Synthetic Sciences'' developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, CLI, and 18 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 17.9
      score: 11.6
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 16.3
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synthetic-sciences/synthetic-sciences-2026-09-02T161636.png
security:
- kind: authentication
  name: Synthetic Sciences Authentication
  slug: synthetic-sciences-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Synthetic Sciences Domain Security
  slug: synthetic-sciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: atlas
  slug: synthetic-sciences-atlas
  url: https://artifacts.apis.io/synthetic-sciences/skills/synthetic-sciences-atlas.md
- name: atlas-research-loop
  slug: synthetic-sciences-research-loop
  url: https://artifacts.apis.io/synthetic-sciences/skills/synthetic-sciences-research-loop.md
- name: atlas-source-to-map
  slug: synthetic-sciences-source-to-map
  url: https://artifacts.apis.io/synthetic-sciences/skills/synthetic-sciences-source-to-map.md
slug: synthetic-sciences
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Scientific Research
- Developer Tools
- Agents
- Foundation Models
- Knowledge Graph
- MCP
- CLI
- Research Infrastructure
website: https://syntheticsciences.ai
---
