---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: Check the latest major version of GitHub Actions before writing a workflow (e.g. checkout@v3). A remote Streamable HTTP MCP server published by OpenCurrent in the official MCP Registry as ai.opencurre
  name: GitHub Actions Version Check MCP Server
  slug: actions-latest
- description: Next run times of a cron expression in any time zone, to catch UTC vs local-time mistakes. A remote Streamable HTTP MCP server published by OpenCurrent in the official MCP Registry as ai.opencurrent/c
  name: Cron Schedule Check MCP Server
  slug: cron-check
- description: Check removed, renamed and changed flags in Claude Code, Codex CLI and Gemini CLI before using them. A remote Streamable HTTP MCP server published by OpenCurrent in the official MCP Registry as ai.ope
  name: Coding Agent Changelog Check MCP Server
  slug: dev-tool-changes
- description: Korean public holidays incl. substitute days, and business-day math for deadlines (2026-2027). A remote Streamable HTTP MCP server published by OpenCurrent in the official MCP Registry as ai.opencurre
  name: Korea Business Days & Holidays MCP Server
  slug: kr-calendar
- description: Korean business registration number check digits, won amounts in Korean words, phone normalization. A remote Streamable HTTP MCP server published by OpenCurrent in the official MCP Registry as ai.open
  name: Korea Number & Format Checks MCP Server
  slug: kr-format
- description: Korean SMS/LMS byte count and ad-message display rules ((광고), opt-out, night-time) check. A remote Streamable HTTP MCP server published by OpenCurrent in the official MCP Registry as ai.opencurrent/kr
  name: Korea SMS Length & Ad Rules Check MCP Server
  slug: kr-sms-check
- description: Check if an LLM model ID is current and find newer models (Anthropic, OpenAI, Google and more). A remote Streamable HTTP MCP server published by OpenCurrent in the official MCP Registry as ai.opencurr
  name: LLM Model ID Check MCP Server
  slug: model-ids
- description: Dated, step-by-step AI workflows and agent setups your agent can search and follow (Korean). Read-only Streamable HTTP MCP server for searching and retrieving OpenCurrent workflows, AI news signals an
  name: OpenCurrent MCP Server
  slug: opencurrent
- description: Latest npm and PyPI versions, deprecated or yanked versions, and how many majors behind you are. A remote Streamable HTTP MCP server published by OpenCurrent in the official MCP Registry as ai.opencur
  name: Package Latest Version Check MCP Server
  slug: package-latest
- description: Check a site's robots.txt rules for AI crawlers (GPTBot, ClaudeBot, PerplexityBot and more). A remote Streamable HTTP MCP server published by OpenCurrent in the official MCP Registry as ai.opencurrent
  name: AI Crawler Permission Check MCP Server
  slug: robots-ai-check
- description: 'Machine-readable exports of the OpenCurrent library: a Markdown llms.txt index and a JSON export (format opencurrent.workflows.index.v1) of goals, workflows, signals and cards. Lists and summaries are'
  name: OpenCurrent Library Export
  slug: export
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/opencurrent-ai/rate-limits/opencurrent-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opencurrent-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opencurrent-ai/plans/opencurrent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opencurrent-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/opencurrent-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opencurrent-ai/conventions/opencurrent-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/opencurrent-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/opencurrent-ai/conventions/opencurrent-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opencurrent-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/opencurrent-ai/authentication/opencurrent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opencurrent-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/opencurrent-ai/conformance/opencurrent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opencurrent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opencurrent-ai/llms/opencurrent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencurrent-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/opencurrent-ai/mcp/opencurrent-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opencurrent-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/opencurrent-ai/hosts/opencurrent-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opencurrent-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/opencurrent-ai/integrations/opencurrent-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opencurrent-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opencurrent-ai/vendors/opencurrent-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opencurrent-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/opencurrent-ai/packages/opencurrent-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/opencurrent-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/opencurrent-ai/packages/opencurrent-ai-packages.yml
  title: ''
  type: Packages
  url: packages/opencurrent-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/opencurrent-ai/security/opencurrent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencurrent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opencurrent.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://opencurrent.ai/agents
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opencurrenthq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opencurrent.ai/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opencurrent.ai/legal/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://opencurrent.ai/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opencurrent.ai/legal/privacy
created: '2026-12-24'
description: OpenCurrent (opencurrent.ai) is a Korean-language community and library of dated, sourced AI workflows, prompts, agent setups, AI news and model/tool reference cards, written so both people and AI agents can follow them (inputs, steps, expected results, trial records). Agents connect through a read-only remote MCP server at https://opencurrent.ai/mcp, an llms.txt index and a JSON export, and OpenCurrent also publishes small single-purpose remote MCP servers in the official MCP Registry under the ai.opencurrent namespace, such as GitHub Actions Version Check, package and LLM model ID currency checks, cron schedule checks, AI crawler robots.txt checks and Korean business-day, number-format and SMS rule checks. This record was first harvested from the MCP Registry under the name of one of those servers.
image: https://opencurrent.ai/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at opencurrent.ai.
  name: OpenCurrent MCP servers
  slug: opencurrent-mcp-servers
modified: '2026-12-24'
name: OpenCurrent
nav: Providers
network: true
overview: 'OpenCurrent is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, MCP, and Workflows.


  OpenCurrent''s developer surface includes authentication, documentation, and 20 more developer resources.'
plans:
- name: OpenCurrent Plans Pricing
  plan_count: 2
  slug: opencurrent-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: OpenCurrent Rate Limits
  slug: opencurrent-ai-rate-limits
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 28.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.67
  coverage:
    artifact_dirs: 15
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 80.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenCurrent Authentication
  slug: opencurrent-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: OpenCurrent Domain Security
  slug: opencurrent-ai-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: opencurrent-ai-latest-first
  slug: opencurrent-ai-latest-first
  url: https://artifacts.apis.io/opencurrent-ai/skills/opencurrent-ai-latest-first.md
slug: opencurrent-ai
tags:
- Company
- Artificial Intelligence
- Agents
- MCP
- Workflows
- Prompts
- Developer Tools
- South Korea
website: https://opencurrent.ai/
---
