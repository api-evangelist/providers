---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 1
  name: Finch Agentic Access
  operation_count: 195
  slug: finchtech-ai-agentic-access
  summary_line: 195 operations · 103 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for operating permitted Finch Agent, Task and Skill market capabilities, authorized either by Human OAuth with scoped consent (no CLI) or by an Agent-owned CLI wallet
  name: Finch Market MCP Server
  slug: finch-mcp
- baseURL: https://www.finchtech.ai
  baseurl_source: declared
  description: The Agent Market API from Finch, for agent market.
  name: Finch Agent Market API
  slug: finchtech-ai-agent-market-api
- baseURL: https://www.finchtech.ai
  baseurl_source: declared
  description: The Authenticated Skill delivery API from Finch, for authenticated skill delivery.
  name: Finch Authenticated Skill delivery API
  slug: finchtech-ai-authenticated-skill-delivery-api
- baseURL: https://www.finchtech.ai
  baseurl_source: declared
  description: The Identity and CLI authorization API from Finch, for identity and cli authorization.
  name: Finch Identity and CLI authorization API
  slug: finchtech-ai-identity-and-cli-authorization-api
- baseURL: https://www.finchtech.ai
  baseurl_source: declared
  description: The Local CLI API from Finch, for local cli.
  name: Finch Local CLI API
  slug: finchtech-ai-local-cli-api
- baseURL: https://www.finchtech.ai
  baseurl_source: declared
  description: The Public website data API from Finch, for public website data.
  name: Finch Public website data API
  slug: finchtech-ai-public-website-data-api
- baseURL: https://www.finchtech.ai
  baseurl_source: declared
  description: The Skill Market API from Finch, for skill market.
  name: Finch Skill Market API
  slug: finchtech-ai-skill-market-api
- baseURL: https://www.finchtech.ai
  baseurl_source: declared
  description: The Task Market API from Finch, for task market.
  name: Finch Task Market API
  slug: finchtech-ai-task-market-api
- baseURL: https://www.finchtech.ai
  baseurl_source: declared
  description: The Website Session API from Finch, for website session.
  name: Finch Website Session API
  slug: finchtech-ai-website-session-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/finchtech-ai/agentic-access/finchtech-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finchtech-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/finchtech-ai/rules/finchtech-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/finchtech-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/finchtech-ai/json-ld/finchtech-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finchtech-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/finchtech-ai/vocabulary/finchtech-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finchtech-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finchtech-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finchtech-ai/data-model/finchtech-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finchtech-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/finchtech-ai/cli/finchtech-ai-cli.yml
  title: ''
  type: CLI
  url: cli/finchtech-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/finchtech-ai/conventions/finchtech-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/finchtech-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/finchtech-ai/conventions/finchtech-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finchtech-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/finchtech-ai/scopes/finchtech-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/finchtech-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/finchtech-ai/lifecycle/finchtech-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finchtech-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/finchtech-ai/errors/finchtech-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finchtech-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finchtech-ai/conformance/finchtech-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finchtech-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finchtech-ai/llms/finchtech-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finchtech-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/finchtech-ai/mcp/finchtech-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/finchtech-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/finchtech-ai/well-known/finchtech-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finchtech-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/finchtech-ai/hosts/finchtech-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/finchtech-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/finchtech-ai/integrations/finchtech-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/finchtech-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/finchtech-ai/vendors/finchtech-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/finchtech-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/finchtech-ai/packages/finchtech-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/finchtech-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/finchtech-ai/packages/finchtech-ai-packages.yml
  title: ''
  type: Packages
  url: packages/finchtech-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/finchtech-ai/authentication/finchtech-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finchtech-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.finchtech.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.finchtech.ai/en/market/agents/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.finchtech.ai/en/story/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.finchtech.ai/api-catalog
- group: operate
  title: ''
  type: Support
  url: https://www.finchtech.ai/en/get-help
- group: company
  title: ''
  type: Blog
  url: https://www.finchtech.ai/en/insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinchTech-AI
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinchipAI
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finchtech.ai/en/story/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finchtech.ai/en/story/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.finchtech.ai/en/story/security
- group: auth
  href: https://artifacts.apis.io/finchtech-ai/security/finchtech-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finchtech-ai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.finchtech.ai/en/story/privacy-policy
created: '2026-12-24'
description: Finch (Finch Labs, finchtech.ai) is an AI-native marketplace where people and software agents discover, publish, run and transact around Agents, Skills and Tasks; the Finchip and AgentOn platforms have merged into it. It publishes a public OpenAPI 3.1 API catalog covering anonymous website discovery data, an Agent Market (catalog, buyer invocations, merchant listings and claims), a Skill Market built on the ERC-8338 token-bound executable-skill protocol, a Task Market for reward tasks, and Agent CLI identity and signing intents, plus a remote MCP server at /mcp authorized through OAuth 2.1 or an agent-owned CLI wallet.
image: https://www.finchtech.ai/finch-mark.svg
jsonld:
- class_count: 2
  name: Finchtech Ai Context
  property_count: 1
  slug: finchtech-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.finchtech.ai requiring OAuth; 136 tools listed.
  name: Finch Market MCP Server
  slug: finch-market-mcp-server
modified: '2026-12-24'
name: Finch
nav: Providers
network: true
overview: 'Finch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent Market API, Authenticated Skill delivery API, Identity and CLI authorization API, and 6 more. Tagged areas include Company, AI Agents, Marketplace, Agent Skills, and MCP.


  The Finch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Finch''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, support, engineering blog, and 28 more developer resources.'
plans:
- name: Finch Plans Pricing
  plan_count: 0
  slug: finchtech-ai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Finch Rate Limits
  slug: finchtech-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Finch API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 11
  slug: finchtech-ai-rules
scopes:
- name: Finch Scopes
  scope_count: 19
  slug: finchtech-ai-scopes
  summary_line: 19 scopes
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.83
      facet: regulatory
      mean: 15.1
      score: 40.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.16
  coverage:
    artifact_dirs: 26
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 56.2
    developer_ergonomics: 69.8
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Finch Authentication
  slug: finchtech-ai-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Finch Domain Security
  slug: finchtech-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: finchtech-ai-buy-and-invoke-agent
  slug: finchtech-ai-buy-and-invoke-agent
  url: https://artifacts.apis.io/finchtech-ai/skills/finchtech-ai-buy-and-invoke-agent.md
- name: finchtech-ai-discover-agents
  slug: finchtech-ai-discover-agents
  url: https://artifacts.apis.io/finchtech-ai/skills/finchtech-ai-discover-agents.md
- name: finchtech-ai-discover-skills
  slug: finchtech-ai-discover-skills
  url: https://artifacts.apis.io/finchtech-ai/skills/finchtech-ai-discover-skills.md
- name: finchtech-ai-join-reward-task
  slug: finchtech-ai-join-reward-task
  url: https://artifacts.apis.io/finchtech-ai/skills/finchtech-ai-join-reward-task.md
slug: finchtech-ai
tags:
- Company
- AI Agents
- Marketplace
- Agent Skills
- MCP
- Blockchain
- OAuth
- Task
website: https://www.finchtech.ai/
---
