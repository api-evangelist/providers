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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SkillAgent Agentic Access
  operation_count: 5
  slug: skillagent-dev-agentic-access
  summary_line: 5 operations
api_count: 6
apis:
- description: 'No-auth Streamable HTTP (JSON-RPC) MCP server over the same SkillAgent catalogue, documented in the provider''s OpenAPI description as exposing the tools search_skills, get_skill, recommend_skills and '
  name: SkillAgent MCP Server
  slug: skillagent-mcp-server
- description: The Ai API from SkillAgent, for ai.
  name: SkillAgent AI API
  slug: skillagent-dev-ai-api
- description: The Badge API from SkillAgent, for badge.
  name: SkillAgent Badge API
  slug: skillagent-dev-badge-api
- description: The Health API from SkillAgent, for health.
  name: SkillAgent Health API
  slug: skillagent-dev-health-api
- description: The Skills API from SkillAgent, for skills.
  name: SkillAgent Skills API
  slug: skillagent-dev-skills-api
- description: The Trending API from SkillAgent, for trending.
  name: SkillAgent Trending API
  slug: skillagent-dev-trending-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/skillagent-dev/agentic-access/skillagent-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skillagent-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skillagent-dev/rate-limits/skillagent-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skillagent-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/skillagent-dev/rules/skillagent-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/skillagent-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/skillagent-dev/json-ld/skillagent-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skillagent-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/skillagent-dev/vocabulary/skillagent-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skillagent-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skillagent-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skillagent-dev/data-model/skillagent-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skillagent-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/skillagent-dev/conventions/skillagent-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillagent-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skillagent-dev/authentication/skillagent-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillagent-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/skillagent-dev/lifecycle/skillagent-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/skillagent-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillagent-dev/lifecycle/skillagent-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skillagent-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillagent-dev/errors/skillagent-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skillagent-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skillagent-dev/conformance/skillagent-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillagent-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/skillagent-dev/overlays/skillagent-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skillagent-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skillagent-dev/llms/skillagent-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillagent-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/skillagent-dev/mcp/skillagent-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skillagent-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skillagent-dev/mcp/skillagent-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skillagent-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skillagent-dev/well-known/skillagent-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skillagent-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/skillagent-dev/hosts/skillagent-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillagent-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/skillagent-dev/vendors/skillagent-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skillagent-dev-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://skillagent.dev/skill/olafkfreund/media
- group: start
  title: ''
  type: GettingStarted
  url: https://skillagent.dev/skill/sickn33/api-onboarding
- group: auth
  href: https://artifacts.apis.io/skillagent-dev/security/skillagent-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillagent-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillagent.dev/
- group: company
  title: ''
  type: About
  url: https://skillagent.dev/about
- group: docs
  title: ''
  type: Documentation
  url: https://skillagent.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://skillagent.dev/contact
- group: agent
  title: ''
  type: LLMsTxt
  url: https://skillagent.dev/llms.txt
- group: other
  title: ''
  type: RSSFeed
  url: https://skillagent.dev/feed.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skillagent.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skillagent.dev/privacy
created: '2026-11-30'
description: SkillAgent (skillagent.dev) is a searchable directory of AI agent skills, rules files and MCP servers discovered from public GitHub repositories, covering Claude Code (SKILL.md, CLAUDE.md), Cursor, GitHub Copilot, Windsurf, Gemini CLI, OpenAI Codex (AGENTS.md) and other coding agents. The index refreshes hourly and ranks skills by quality (substance, structure and freshness) rather than stars alone. It exposes machine-readable endpoints for skill search, single-skill lookup, semantic search and trending skills, an RSS feed, an llms.txt index, and a no-auth Streamable HTTP MCP server. Built and operated by the SkillAgent team (Skopaq AI).
image: https://skillagent.dev/api/og?title=SkillAgent%20%E2%80%94%20Discover%20AI%20Agent%20Skills%20%26%20Tools
json_schemas:
- name: Health
  property_count: 5
  slug: skillagent-dev-health
- name: Skill
  property_count: 19
  slug: skillagent-dev-skill
jsonld:
- class_count: 2
  name: Skillagent Dev Context
  property_count: 24
  slug: skillagent-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at skillagent.dev; 4 tools listed.
  name: SkillAgent MCP Server
  slug: dev-skillagent-skills
modified: '2026-11-30'
name: SkillAgent
nav: Providers
network: true
overview: 'SkillAgent is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including AI API, Badge API, Health API, and 3 more. Tagged areas include Company, AI Agents, Agent Skills, MCP, and Developer Tools.


  The SkillAgent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SkillAgent''s developer surface includes authentication, getting-started guide, documentation, support, and 27 more developer resources.'
plans:
- name: SkillAgent Plans Pricing
  plan_count: 0
  slug: skillagent-dev-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: SkillAgent Rate Limits
  slug: skillagent-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: SkillAgent API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: skillagent-dev-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 40.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.04
  coverage:
    artifact_dirs: 25
    catalog_earned: 67.2
    catalog_earned_first_party: 8.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 49.8
    developer_ergonomics: 39.0
    discoverability: 91.7
    operational_transparency: 26.2
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SkillAgent Authentication
  slug: skillagent-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SkillAgent Domain Security
  slug: skillagent-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: find-an-agent-skill
  slug: skillagent-dev-find-an-agent-skill
  url: https://artifacts.apis.io/skillagent-dev/skills/skillagent-dev-find-an-agent-skill.md
- name: track-trending-skills
  slug: skillagent-dev-track-trending-skills
  url: https://artifacts.apis.io/skillagent-dev/skills/skillagent-dev-track-trending-skills.md
slug: skillagent-dev
tags:
- Company
- AI Agents
- Agent Skills
- MCP
- Developer Tools
- Directory
- Search
website: https://skillagent.dev/
---
