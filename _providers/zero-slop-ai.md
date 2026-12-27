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
  band: agent-ready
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
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Zero Slop AI Agentic Access
  operation_count: 1
  slug: zero-slop-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.zero-slop.ai
  baseurl_source: declared
  description: One draft, the same checked result as MCP.
  name: Zero Slop AI Writing API
  slug: zero-slop-ai-writing-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/zero-slop-ai/capabilities/zero-slop-ai-capability-edges.yml
  title: Zero Slop AI Business Capability Map
  type: CapabilityMap
  url: capabilities/zero-slop-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zero-slop-ai/agentic-access/zero-slop-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zero-slop-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zero-slop-ai/rules/zero-slop-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zero-slop-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zero-slop-ai/json-ld/zero-slop-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zero-slop-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zero-slop-ai/vocabulary/zero-slop-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zero-slop-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zero-slop-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zero-slop-ai/data-model/zero-slop-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zero-slop-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/zero-slop-ai/errors/zero-slop-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zero-slop-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zero-slop-ai/conformance/zero-slop-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zero-slop-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zero-slop-ai/llms/zero-slop-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zero-slop-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/zero-slop-ai/mcp/zero-slop-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zero-slop-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zero-slop-ai/well-known/zero-slop-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zero-slop-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zero-slop-ai/hosts/zero-slop-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zero-slop-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/zero-slop-ai/vendors/zero-slop-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zero-slop-ai-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://zero-slop.ai/sandbox/
- group: company
  title: ''
  type: Newsroom
  url: https://zero-slop.ai/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/manavmishra/ZeroSlop/releases/latest
- group: auth
  href: https://artifacts.apis.io/zero-slop-ai/security/zero-slop-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zero-slop-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zero-slop.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://zero-slop.ai/llms-full.txt
- group: company
  title: ''
  type: Blog
  url: https://zero-slop.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zero-slop.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zero-slop.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/manavmishra/ZeroSlop
created: '2026-11-29'
description: Zero Slop AI provides an open‑source anti‑slop skill for large language models such as Claude, Cursor and Codex. It helps users detect and remove generic AI phrasing, filler, and “slop” from drafts, emails, posts and documents. The project is maintained by creator Manav Mishra and offers a free CLI, MCP plugin, and web editor. It is MIT‑licensed, has over 15k npm downloads, and integrates with AI agents to improve writing clarity and compliance.
image: https://zero-slop.ai/og/share-current-1280x640.png?v=8af0ebdf84ba
json_schemas:
- name: DeslopInput
  property_count: 4
  slug: zero-slop-ai-deslop-input
- name: DeslopResult
  property_count: 15
  slug: zero-slop-ai-deslop-result
jsonld:
- class_count: 3
  name: Zero Slop Ai Context
  property_count: 24
  slug: zero-slop-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.zero-slop.ai.
  name: Zero Slop AI MCP Server
  slug: zero-slop-ai-mcp-yml
modified: '2026-11-29'
name: Zero Slop AI
nav: Providers
network: true
overview: 'Zero Slop AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Writing API. Tagged areas include AI Writing Tools, Open Source, and Text Editing.


  The Zero Slop AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zero Slop AI''s developer surface includes sandbox, changelog, documentation, engineering blog, and 20 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Zero Slop AI API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: zero-slop-ai-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 20.3
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Zero Slop AI Domain Security
  slug: zero-slop-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: deslop
  slug: zero-slop-ai-deslop-skill
  url: https://artifacts.apis.io/zero-slop-ai/skills/zero-slop-ai-deslop-skill.md
slug: zero-slop-ai
tags:
- AI Writing Tools
- Open Source
- Text Editing
website: https://zero-slop.ai/
---
