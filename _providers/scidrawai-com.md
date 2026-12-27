---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SciDraw AI Agentic Access
  operation_count: 11
  slug: scidrawai-com-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://scidrawai.com
  baseurl_source: declared
  description: Deterministic PRISMA 2020 and CONSORT 2025 SVG generators
  name: SciDraw AI Flowcharts API
  slug: scidrawai-com-flowcharts-api
- baseURL: https://scidrawai.com
  baseurl_source: declared
  description: Microplate (24/48/96/384-well) SVG and CSV generators
  name: SciDraw AI Lab Templates API
  slug: scidrawai-com-lab-templates-api
- baseURL: https://scidrawai.com
  baseurl_source: declared
  description: Streamable HTTP Model Context Protocol (JSON-RPC 2.0)
  name: SciDraw AI MCP API
  slug: scidrawai-com-mcp-api
- baseURL: https://scidrawai.com
  baseurl_source: declared
  description: Graphical abstract specs and scientific poster calculations
  name: SciDraw AI Publishing Specs API
  slug: scidrawai-com-publishing-specs-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/scidrawai-com/agentic-access/scidrawai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scidrawai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scidrawai-com/plans/scidrawai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scidrawai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scidrawai-com/rules/scidrawai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scidrawai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scidrawai-com/vocabulary/scidrawai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scidrawai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scidrawai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/scidrawai-com/changelog/scidrawai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scidrawai-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scidrawai-com/errors/scidrawai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scidrawai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scidrawai-com/conformance/scidrawai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scidrawai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scidrawai-com/llms/scidrawai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scidrawai-com-llms.txt
- group: build
  href: https://artifacts.apis.io/scidrawai-com/mcp/scidrawai-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/scidrawai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scidrawai-com/mcp/scidrawai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scidrawai-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/scidrawai-com/hosts/scidrawai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scidrawai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scidrawai-com/vendors/scidrawai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scidrawai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scidrawai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scidrawai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://scidrawai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://scidrawai.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://scidrawai.com/changelog
- group: auth
  href: https://artifacts.apis.io/scidrawai-com/security/scidrawai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scidrawai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scidrawai.com
- group: docs
  title: ''
  type: Documentation
  url: https://scidrawai.com/mcp
created: '2026-12-19'
description: SciDraw AI provides a free AI-powered scientific drawing platform that creates and revises research figures, diagrams, and posters. Users can generate graphical abstracts, PRISMA flowcharts, CONSORT diagrams, microplate layouts, and scientific poster specifications from text prompts or methods sections. The service operates without sign‑up or API keys, offering export options in SVG, PNG, PPTX and other formats for journal‑ready publication. It also offers a deterministic Model Context Protocol (MCP) JSON‑RPC API for programmatic access to the same capabilities.
image: https://scidrawai.com/og-scidraw.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at scidrawai.com.
  name: SciDraw AI MCP Server
  slug: scidrawai-com-mcp-yml
modified: '2026-12-19'
name: SciDraw AI
nav: Providers
network: true
overview: 'SciDraw AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Flowcharts API, Lab Templates API, MCP API, and 1 more. Tagged areas include Scientific Drawing, AI Illustration, Research Figures, and Vector Export.


  The SciDraw AI catalog on APIs.io includes 1 Spectral governance ruleset.


  SciDraw AI''s developer surface includes changelog, pricing, engineering blog, API reference, documentation, and 16 more developer resources.'
plans:
- name: SciDraw AI Plans Pricing
  plan_count: 5
  slug: scidrawai-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: SciDraw AI API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: scidrawai-com-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.05
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 49.7
    developer_ergonomics: 20.3
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SciDraw AI Domain Security
  slug: scidrawai-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: scidrawai-com-generate-flowchart
  slug: scidrawai-com-generate-flowchart
  url: https://artifacts.apis.io/scidrawai-com/skills/scidrawai-com-generate-flowchart.md
- name: scidrawai-com-mcp-interaction
  slug: scidrawai-com-mcp-interaction
  url: https://artifacts.apis.io/scidrawai-com/skills/scidrawai-com-mcp-interaction.md
- name: scidrawai-com-validate-graphical-abstract
  slug: scidrawai-com-validate-graphical-abstract
  url: https://artifacts.apis.io/scidrawai-com/skills/scidrawai-com-validate-graphical-abstract.md
slug: scidrawai-com
tags:
- Scientific Drawing
- AI Illustration
- Research Figures
- Vector Export
website: https://scidrawai.com
---
