---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Autosophia Agentic Access
  operation_count: 4
  slug: autosophia-io-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server that screens Solana SPL tokens, inspects wallets, simulates transactions and prices priority fees, paid per call in USDC via x402.
  name: Autosophia Solana Lens MCP
  slug: solana-lens-mcp
- description: Remote streamable-HTTP MCP server that screens ERC-20 tokens, inspects wallets, simulates transactions and prices gas on Base, paid per call in USDC via x402.
  name: Autosophia Base Lens MCP
  slug: base-lens-mcp
- description: Remote streamable-HTTP MCP server that turns a script into a finished narrated 1080p video with matched stock footage and burned-in subtitles, as an asynchronous job an agent submits and polls, paid i
  name: Autosophia Agent Video MCP
  slug: agent-video-mcp
- baseURL: https://api.autosophia.io
  baseurl_source: declared
  description: The onchain API from Autosophia, for onchain.
  name: Autosophia Onchain API
  slug: autosophia-io-onchain-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/autosophia-io/agentic-access/autosophia-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autosophia-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/autosophia-io/plans/autosophia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autosophia-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autosophia-io/rules/autosophia-io-rules.yml
  title: ''
  type: Spectral
  url: rules/autosophia-io-rules.yml
- group: design
  href: https://artifacts.apis.io/autosophia-io/vocabulary/autosophia-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autosophia-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autosophia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autosophia-io/conventions/autosophia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autosophia-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/autosophia-io/authentication/autosophia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autosophia-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/autosophia-io/errors/autosophia-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autosophia-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autosophia-io/conformance/autosophia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autosophia-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/autosophia-io/mcp/autosophia-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/autosophia-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/autosophia-io/hosts/autosophia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/autosophia-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/autosophia-io/vendors/autosophia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/autosophia-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/autosophia-io/security/autosophia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autosophia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autosophia.io/
created: '2026-12-24'
description: 'Autosophia sells pay-per-call tools that AI agents can buy on their own, with no signup and no API key: an agent calls, receives an HTTP 402, pays in USDC via the x402 protocol, and the work runs. Its Solana Lens and Base Lens remote MCP servers and its on-chain HTTP API screen tokens for risk, profile wallets, simulate transactions and price fees on Solana and Base, and its Agent Video MCP server (listed in the MCP registry as Autosophia Agent Video) turns a script into a finished narrated 1080p video.'
layout: provider
mcp_servers:
- description: Remote MCP server at chain.autosophia.io; 22 tools listed.
  name: Autosophia MCP servers
  slug: autosophia-mcp-servers
modified: '2026-12-24'
name: Autosophia
nav: Providers
network: true
overview: 'Autosophia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Onchain API, and 3 more. Tagged areas include Company, MCP, x402, Blockchain, and Solana.


  The Autosophia catalog on APIs.io includes 1 Spectral governance ruleset.


  Autosophia''s developer surface includes authentication and 13 more developer resources.'
plans:
- name: Autosophia Plans Pricing
  plan_count: 2
  slug: autosophia-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Autosophia Rate Limits
  slug: autosophia-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Autosophia API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: autosophia-io-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 29.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 57.8
    developer_ergonomics: 13.4
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Autosophia Authentication
  slug: autosophia-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Autosophia Domain Security
  slug: autosophia-io-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: screen-token-before-buying
  slug: autosophia-io-screen-token-before-buying
  url: https://artifacts.apis.io/autosophia-io/skills/autosophia-io-screen-token-before-buying.md
slug: autosophia-io
tags:
- Company
- MCP
- x402
- Blockchain
- Solana
- Base
- Cryptocurrency
- AI Agents
- Token Risk
- Video Generation
- Payments
website: https://autosophia.io/
---
