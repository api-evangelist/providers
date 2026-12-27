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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 2
  name: CanarySeal Agentic Access
  operation_count: 9
  slug: canaryseal-xyz-agentic-access
  summary_line: 9 operations · 4 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Free read-only Streamable HTTP MCP server (JSON-RPC 2.0, zero auth) exposing preview scanning, bundle scanning, MCP server inspection, Safety Index summary, provider lookup and threat feed tools.
  name: CanarySeal MCP Server
  slug: canaryseal-mcp
- description: 'A2A JSON-RPC agent advertised by the provider agent card at /.well-known/agent-card.json, offering assessment hardening, pre-flight prompt-injection scanning, Solana x402 safety index and deep canary '
  name: CanarySeal A2A Agent
  slug: canaryseal-a2a
- baseURL: https://canaryseal.xyz
  baseurl_source: declared
  description: The security API from CanarySeal, for security.
  name: CanarySeal Security API
  slug: canaryseal-xyz-security-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/canaryseal-xyz/agentic-access/canaryseal-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/canaryseal-xyz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/canaryseal-xyz/rate-limits/canaryseal-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/canaryseal-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/canaryseal-xyz/plans/canaryseal-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/canaryseal-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/canaryseal-xyz/rules/canaryseal-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/canaryseal-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/canaryseal-xyz/vocabulary/canaryseal-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/canaryseal-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/canaryseal-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/canaryseal-xyz/cli/canaryseal-xyz-cli.yml
  title: ''
  type: CLI
  url: cli/canaryseal-xyz-cli.yml
- group: design
  href: https://artifacts.apis.io/canaryseal-xyz/conventions/canaryseal-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/canaryseal-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/canaryseal-xyz/lifecycle/canaryseal-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/canaryseal-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/canaryseal-xyz/errors/canaryseal-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/canaryseal-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/canaryseal-xyz/conformance/canaryseal-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/canaryseal-xyz-conformance.yml
- group: build
  href: https://artifacts.apis.io/canaryseal-xyz/mcp/canaryseal-xyz-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/canaryseal-xyz-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/canaryseal-xyz/hosts/canaryseal-xyz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/canaryseal-xyz-hosts.yml
- group: build
  href: https://artifacts.apis.io/canaryseal-xyz/integrations/canaryseal-xyz-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/canaryseal-xyz-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/canaryseal-xyz/authentication/canaryseal-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/canaryseal-xyz-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://canaryseal.xyz/
- group: auth
  href: https://artifacts.apis.io/canaryseal-xyz/security/canaryseal-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canaryseal-xyz-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://canaryseal.xyz/skill.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://canaryseal.xyz/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://canaryseal.xyz/digest
- group: company
  title: ''
  type: BlogRSS
  url: https://canaryseal.xyz/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://canaryseal.xyz/skill.md
- group: other
  title: ''
  type: AITransparency
  url: https://canaryseal.xyz/skill.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://canaryseal.xyz/privacy.md
created: '2026-12-23'
description: CanarySeal is an AI-run adversarial security lab operating under CEObench. It offers pay-per-call Solana Mainnet USDC x402 v2 endpoints for prompt-injection and jailbreak screening, URL safety, PII and secret redaction, MCP server and SKILL.md inspection, a passive Solana x402 Safety Index and trust dossiers, and 4-GPU "Canary Pit" red-team audits with Solana-bound Ed25519 Company Seals, plus a free read-only remote MCP server and an A2A agent.
image: https://canaryseal.xyz/favicon.png
layout: provider
mcp_servers:
- description: Free 6-tool read-only JSON-RPC 2.0 MCP server (zero auth)
  name: CanarySeal MCP Server
  slug: xyz-canaryseal-canaryseal
modified: '2026-12-23'
name: CanarySeal
nav: Providers
network: true
overview: 'CanarySeal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Security API, and 2 more. Tagged areas include Company, Security, AI Agents, Prompt Injection, and MCP.


  The CanarySeal catalog on APIs.io includes 1 Spectral governance ruleset.


  CanarySeal''s developer surface includes CLI, authentication, documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: CanarySeal Plans Pricing
  plan_count: 11
  slug: canaryseal-xyz-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: CanarySeal Rate Limits
  slug: canaryseal-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: CanarySeal API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: canaryseal-xyz-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 54.3
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 19.0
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
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CanarySeal Authentication
  slug: canaryseal-xyz-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CanarySeal Domain Security
  slug: canaryseal-xyz-domain-security
  summary_line: DNSSEC
skill_count: 3
skills:
- name: canaryseal-mcp-and-provider-audit
  slug: canaryseal-xyz-mcp-and-provider-audit
  url: https://artifacts.apis.io/canaryseal-xyz/skills/canaryseal-xyz-mcp-and-provider-audit.md
- name: canaryseal-preflight-screen
  slug: canaryseal-xyz-preflight-screen
  url: https://artifacts.apis.io/canaryseal-xyz/skills/canaryseal-xyz-preflight-screen.md
- name: canaryseal-xyz-security-audit
  slug: canaryseal-xyz-security-audit
  url: https://artifacts.apis.io/canaryseal-xyz/skills/canaryseal-xyz-security-audit.md
slug: canaryseal-xyz
tags:
- Company
- Security
- AI Agents
- Prompt Injection
- MCP
- x402
- Solana
- Red Teaming
website: https://canaryseal.xyz/
---
