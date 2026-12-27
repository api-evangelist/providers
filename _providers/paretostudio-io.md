---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 8.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The ParetoStudio REST API behind the MCP server and Chrome extension, authenticated with a psk_ API key sent as a Bearer token. It lets a key holder list, fetch, search, create, update, delete and exp
  name: ParetoStudio API
  slug: paretostudio-api
- description: 'A local stdio Model Context Protocol server published on npm as paretostudio-mcp that exposes a ParetoStudio library to Codex, Claude Desktop, Cursor, Claude Code and other MCP clients, with tools to '
  name: ParetoStudio MCP Server
  slug: paretostudio-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/paretostudio-io/rate-limits/paretostudio-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paretostudio-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paretostudio-io/plans/paretostudio-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paretostudio-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paretostudio-io/conventions/paretostudio-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paretostudio-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/paretostudio-io/security/paretostudio-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/paretostudio-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paretostudio-io/authentication/paretostudio-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paretostudio-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/paretostudio-io/llms/paretostudio-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paretostudio-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/paretostudio-io/mcp/paretostudio-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paretostudio-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/paretostudio-io/well-known/paretostudio-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/paretostudio-io-security.txt
- group: agent
  href: https://artifacts.apis.io/paretostudio-io/well-known/paretostudio-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paretostudio-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/paretostudio-io/hosts/paretostudio-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paretostudio-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/paretostudio-io/vendors/paretostudio-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paretostudio-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/paretostudio-io/packages/paretostudio-io-packages.yml
  title: ''
  type: SDKs
  url: packages/paretostudio-io-packages.yml
- group: build
  href: https://artifacts.apis.io/paretostudio-io/packages/paretostudio-io-packages.yml
  title: ''
  type: Packages
  url: packages/paretostudio-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/paretostudio-io/security/paretostudio-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paretostudio-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paretostudio-io/security/paretostudio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paretostudio-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paretostudio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://paretostudio.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://paretostudio.io/pricing
- group: start
  title: ''
  type: Login
  url: https://paretostudio.io/signin
- group: start
  title: ''
  type: SignUp
  url: https://paretostudio.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paretostudio.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paretostudio.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://paretostudio.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://paretostudio.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://paretostudio.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://paretostudio.io/privacy
created: '2026-12-25'
description: ParetoStudio is a structured builder and versioned library for AI prompts, agents and skills. Guided wizards capture role, context, task, thinking pattern, format and final instructions; the results are saved in a library with drafts and version history and deployed through a Chrome extension that injects prompts into ChatGPT, Claude, Gemini, Grok, DeepSeek and Perplexity, and through a local MCP server (npm paretostudio-mcp) that connects the library to Codex, Claude Code, Cursor and other MCP clients using psk_ API keys.
image: https://paretostudio.io/opengraph-image
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 21 tools listed.
  name: ParetoStudio MCP Server
  slug: paretostudio-mcp
modified: '2026-12-25'
name: ParetoStudio
nav: Providers
network: true
overview: 'ParetoStudio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Prompt Engineering, AI Agents, and Agent Skills.


  ParetoStudio''s developer surface includes authentication, documentation, pricing, signup flow, and 22 more developer resources.'
plans:
- name: ParetoStudio Plans Pricing
  plan_count: 3
  slug: paretostudio-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: ParetoStudio Rate Limits
  slug: paretostudio-io-rate-limits
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 15.1
      score: 38.3
      weight: 0.15
    base: 30.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 81.7
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ParetoStudio Authentication
  slug: paretostudio-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ParetoStudio Domain Security
  slug: paretostudio-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ParetoStudio Vulnerability Disclosure
  slug: paretostudio-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: paretostudio-io
tags:
- Company
- Artificial Intelligence
- Prompt Engineering
- AI Agents
- Agent Skills
- MCP
- Developer Tools
website: https://paretostudio.io/
---
