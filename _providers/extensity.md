---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ExtensityAI/symbolicai/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ExtensityAI/symbolicai/releases
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/ExtensityAI/symbolicai/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/extensity/security/extensity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extensity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://extensity.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ExtensityAI
- group: docs
  title: ''
  type: Documentation
  url: https://extensityai.gitbook.io/symbolicai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ExtensityAI/symbolicai
- group: operate
  title: Discord Community
  type: Support
  url: https://discord.gg/QYMNnh9ra8
- group: build
  href: https://artifacts.apis.io/extensity/packages/extensity-packages.yml
  title: ''
  type: Packages
  url: packages/extensity-packages.yml
- group: build
  href: https://artifacts.apis.io/extensity/packages/extensity-packages.yml
  title: ''
  type: SDKs
  url: packages/extensity-packages.yml
- group: agent
  href: https://artifacts.apis.io/extensity/mcp/extensity-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/extensity-mcp.yml
- group: agent
  href: https://artifacts.apis.io/extensity/llms/extensity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extensity-llms.txt
- group: commercial
  href: https://artifacts.apis.io/extensity/terms/extensity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/extensity-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/extensity/data-license/extensity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/extensity-data-license.yml
created: '2026-07-17'
description: ExtensityAI is an AI research company building trustworthy, verifiable AI for enterprise environments through a neurosymbolic architecture that combines large language models with symbolic validation and knowledge-graph reasoning. Its flagship open-source framework, SymbolicAI, treats LLMs as programmable, differentiable primitives (Symbol objects) governed by Design-by-Contract validation, giving developers source-traceable, contract-enforced AI they can run on-premise with sovereign data control. The company also ships developer tooling including the ontoloom MCP server for building and exploring OWL 2 ontologies with AI agents. Backed by Lightspeed Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/extensity.png
layout: provider
mcp_servers:
- description: MCP server that lets AI agents build and explore OWL 2 EL ontologies stored in SQLite databases.
  name: Extensity MCP Server
  slug: ontoloom
modified: '2026-07-19'
name: Extensity
nav: Providers
network: true
overview: 'Extensity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Neuro-Symbolic AI, LLM, and Knowledge Graph.


  Extensity''s developer surface includes documentation, support, and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    - against: base
      contribution: 1.16
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 13.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.0
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 12.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/extensity/extensity-2026-07-25T213949.png
security:
- kind: domain-security
  name: Extensity Domain Security
  slug: extensity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: extensity
tags:
- Company
- Artificial Intelligence
- Neuro-Symbolic AI
- LLM
- Knowledge Graph
- Developer Tools
- Open Source
- Python
- MCP
website: https://extensity.ai
---
