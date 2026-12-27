---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ADEXTO Agentic Access
  operation_count: 1
  slug: adexto-xyz-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://x402.adexto.xyz
  baseurl_source: declared
  description: The X402 API from ADEXTO — 1 operation(s) for x402.
  name: ADEXTO X402 API
  slug: adexto-xyz-x402-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/adexto-xyz/agentic-access/adexto-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adexto-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adexto-xyz/rules/adexto-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/adexto-xyz-rules.yml
- group: agent
  href: https://artifacts.apis.io/adexto-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adexto-xyz/errors/adexto-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adexto-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adexto-xyz/conformance/adexto-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adexto-xyz-conformance.yml
- group: other
  href: https://artifacts.apis.io/adexto-xyz/a2a/adexto-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adexto-xyz-a2a.yml
- group: build
  href: https://artifacts.apis.io/adexto-xyz/mcp/adexto-xyz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/adexto-xyz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/adexto-xyz/mcp/adexto-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adexto-xyz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adexto-xyz/well-known/adexto-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adexto-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/adexto-xyz/hosts/adexto-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adexto-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/adexto-xyz/vendors/adexto-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adexto-xyz-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://adexto.xyz/security
- group: start
  title: ''
  type: GettingStarted
  url: https://adexto.xyz/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/adexto-xyz/security/adexto-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adexto-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adexto.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://adexto.xyz/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adexto.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adexto.xyz/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0xcuy
- group: commercial
  href: https://artifacts.apis.io/adexto-xyz/terms/adexto-xyz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adexto-xyz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adexto-xyz/privacy/adexto-xyz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adexto-xyz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adexto-xyz/eligibility/adexto-xyz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adexto-xyz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adexto-xyz/ai-preferences/adexto-xyz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adexto-xyz-ai-preferences.yml
created: '2026-10-31'
description: ADEXTO is a blockchain platform that lets creators launch AI-agent-bound tokens on a sovereign bonding curve without needing any liquidity deposit. 100 % of the token supply enters the curve, the creator holds none and earns a 0.70 % fee on every swap. Launches are gas‑only on multiple chains (Monad, Arbitrum, Robinhood Chain, Base, Arc, 0G) and support ERC‑8004 agent identities.
image: https://adexto.xyz/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at adexto.xyz.
  name: ADEXTO MCP Server
  slug: adexto-xyz-mcp-yml
modified: '2026-10-31'
name: ADEXTO
nav: Providers
network: true
overview: 'ADEXTO publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: X402 API. Tagged areas include DeFi, Token Launch, Bonding Curve, AI Agents, and Blockchain.


  The ADEXTO catalog on APIs.io includes 1 Spectral governance ruleset.


  ADEXTO''s developer surface includes getting-started guide, documentation, and 21 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: ADEXTO API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: adexto-xyz-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 42.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.03
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 27.2
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/adexto-xyz/adexto-xyz-2026-12-08T091121.png
security:
- kind: authentication
  name: ADEXTO Authentication
  slug: adexto-xyz-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ADEXTO Domain Security
  slug: adexto-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: buy-market
  slug: adexto-xyz-buy-market
  url: https://artifacts.apis.io/adexto-xyz/skills/adexto-xyz-buy-market.md
slug: adexto-xyz
tags:
- DeFi
- Token Launch
- Bonding Curve
- AI Agents
- Blockchain
website: https://adexto.xyz/
---
