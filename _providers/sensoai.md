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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 8.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Key-authenticated REST API to ingest content into a knowledge base, run semantic search with AI-generated answers, and generate verified content. Authenticated with an X-API-Key header (keys prefixed '
  name: Senso Org API
  slug: senso-org-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.senso.ai/blog
- group: company
  title: ''
  type: Website
  url: https://senso.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.senso.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.senso.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.senso.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.senso.ai/docs/hello-world
- group: company
  title: ''
  type: Blog
  url: https://blog.senso.ai/
- group: operate
  title: ''
  type: Support
  url: https://faqs.senso.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AI-Template-SDK
- group: agent
  href: https://artifacts.apis.io/sensoai/mcp/sensoai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sensoai-mcp.yml
- group: build
  href: https://artifacts.apis.io/sensoai/cli/sensoai-cli.yml
  title: ''
  type: CLI
  url: cli/sensoai-cli.yml
- group: build
  href: https://artifacts.apis.io/sensoai/packages/sensoai-packages.yml
  title: ''
  type: Packages
  url: packages/sensoai-packages.yml
- group: auth
  href: https://artifacts.apis.io/sensoai/authentication/sensoai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sensoai-authentication.yml
- group: design
  href: https://artifacts.apis.io/sensoai/conventions/sensoai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sensoai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sensoai/lifecycle/sensoai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sensoai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sensoai/conformance/sensoai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sensoai-conformance.yml
- group: design
  href: https://artifacts.apis.io/sensoai/data-model/sensoai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sensoai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sensoai/security/sensoai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensoai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sensoai/llms/sensoai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sensoai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sensoai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Senso.ai is a verified-context layer for the agentic web that keeps AI agents aligned with an organization's ground truth. Teams ingest raw sources into a knowledge base, run semantic search that returns an AI-generated answer plus the source chunks, and generate verified, on-brand content from that knowledge. Senso also tracks how AI assistants (OpenAI, Gemini, Amazon Nova) answer questions about a brand and remediates incorrect answers (generative engine optimization). The Senso Org API is a key-authenticated REST API at https://apiv2.senso.ai/api/v1, with an official CLI and a Model Context Protocol (MCP) server so agents like Claude can ingest, search, and generate against a knowledge base directly.
image: https://docs.senso.ai/senso-logo.png
layout: provider
mcp_servers:
- description: Official Model Context Protocol server for the Senso API, published by Senso (GitHub org AI-Template-SDK). Lets Claude Desktop (and other MCP clients) add raw content, search, and generate against a S
  name: Senso.ai MCP Server
  slug: senso
modified: '2026-10-06'
name: Senso.ai
nav: Providers
network: true
overview: 'Senso.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge Base, AI Agents, Content Generation, and Semantic Search.


  Senso.ai''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, CLI, authentication, and 13 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 19.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.52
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
    developer_ergonomics: 56.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 19.5
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/sensoai/sensoai-2026-09-02T154912.png
security:
- kind: authentication
  name: Senso.ai Authentication
  slug: sensoai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Senso.ai Domain Security
  slug: sensoai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Senso — generate verified content from your knowledge base
  slug: sensoai-generate-verified-content
  url: https://artifacts.apis.io/sensoai/skills/sensoai-generate-verified-content.md
- name: Senso — ingest sources and search your knowledge base
  slug: sensoai-ingest-and-search
  url: https://artifacts.apis.io/sensoai/skills/sensoai-ingest-and-search.md
slug: sensoai
tags:
- Company
- Knowledge Base
- AI Agents
- Content Generation
- Semantic Search
- Generative Engine Optimization
- Verified Context
- Agentic Web
- MCP
website: https://senso.ai/
---
