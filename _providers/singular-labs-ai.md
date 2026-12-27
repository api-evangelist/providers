---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server (streamable HTTP, OAuth 2.0 with dynamic client registration or an RFC 8628 device-code link sign-in) that lets an AI agent make a 3D house from an architect''s plans and then choose '
  name: Singular House MCP Server
  slug: singular-house-mcp
- description: Remote MCP server (streamable HTTP, OAuth, Pro plan) that lets Claude, ChatGPT or any MCP client build and backtest long-only trading rules for US stocks and ETFs on one-minute history and compare the
  name: Singular Signal MCP Server
  slug: singular-signal-mcp
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/singular-labs-ai/llms/singular-labs-ai-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singular-labs-ai-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/singular-labs-ai/integrations/singular-labs-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/singular-labs-ai-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/singular-labs-ai/plans/singular-labs-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/singular-labs-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/singular-labs-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/singular-labs-ai/cli/singular-labs-ai-cli.yml
  title: ''
  type: CLI
  url: cli/singular-labs-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/singular-labs-ai/conventions/singular-labs-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/singular-labs-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/singular-labs-ai/authentication/singular-labs-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/singular-labs-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/singular-labs-ai/lifecycle/singular-labs-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/singular-labs-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/singular-labs-ai/lifecycle/singular-labs-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/singular-labs-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/singular-labs-ai/llms/singular-labs-ai-signal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singular-labs-ai-signal-llms.txt
- group: agent
  href: https://artifacts.apis.io/singular-labs-ai/llms/singular-labs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singular-labs-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/singular-labs-ai/mcp/singular-labs-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/singular-labs-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/singular-labs-ai/well-known/singular-labs-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/singular-labs-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/singular-labs-ai/hosts/singular-labs-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/singular-labs-ai-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://singular-labs.ai/
- group: auth
  href: https://artifacts.apis.io/singular-labs-ai/security/singular-labs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singular-labs-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://house.singular-labs.ai/ai
- group: commercial
  title: ''
  type: Pricing
  url: https://signal.singular-labs.ai/app/faq
- group: operate
  title: ''
  type: Support
  url: https://house.singular-labs.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://house.singular-labs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://house.singular-labs.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://signal.singular-labs.ai/auth/signup
- group: start
  title: ''
  type: Login
  url: https://signal.singular-labs.ai/auth/login
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://house.singular-labs.ai/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://house.singular-labs.ai/takedown
created: '2026-12-24'
description: Singular Labs is an Israeli software lab that builds tools for running AI agents with people in charge and uses them to ship consumer products. Its products include Singular House, which turns an architect's plans into a walkable 3D house that can be furnished with real, priced products and is operated by AI agents through a remote OAuth-protected MCP server; Singular Signal, for building and backtesting long-only trading rules on US stocks and ETFs on one-minute history, with its own MCP server on the Pro plan; Singular Games, ad-free games for kids; and the agent tools Singular Plan, Singular Vault and Singular Control. The record was first surfaced from the MCP Registry entry for Singular House.
image: https://singular-labs.ai/assets/linkedin-banner.png
layout: provider
mcp_servers:
- description: Remote MCP server at house.singular-labs.ai over streamable HTTP requiring OAuth; 20 tools listed.
  name: Singular Labs MCP servers
  slug: singular-house
modified: '2026-12-24'
name: Singular Labs
nav: Providers
network: true
overview: 'Singular Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, 3D Modeling, and Home Design.


  Singular Labs'' developer surface includes CLI, authentication, documentation, pricing, support, signup flow, and 19 more developer resources.'
plans:
- name: Singular Labs Plans Pricing
  plan_count: 3
  slug: singular-labs-ai-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.06
      facet: regulatory
      mean: 20.6
      score: 27.7
      weight: 0.15
    base: 29.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.21
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 7.1
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Singular Labs Authentication
  slug: singular-labs-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Singular Labs Domain Security
  slug: singular-labs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: agents
  slug: singular-labs-ai-singular-house-provider-skill
  url: https://artifacts.apis.io/singular-labs-ai/skills/singular-labs-ai-singular-house-provider-skill.md
slug: singular-labs-ai
tags:
- Company
- MCP
- AI Agents
- 3D Modeling
- Home Design
- Trading
- Backtesting
- OAuth
- Israel
website: https://singular-labs.ai/
---
