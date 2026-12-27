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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Solana meme-coin trust scores, rug-risk flags, trending tokens, and wallet activity.
  name: SolRadar API
  slug: solradar-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/sol-radar-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sol-radar-com/conformance/sol-radar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sol-radar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sol-radar-com/mcp/sol-radar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sol-radar-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/sol-radar-com/hosts/sol-radar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sol-radar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sol-radar-com/vendors/sol-radar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sol-radar-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sol-radar-com/security/sol-radar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sol-radar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sol-radar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sol-radar.com/api-docs.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sol-radar.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sol-radar.com/
created: '2026-11-24'
description: SolRadar provides a Solana token scanner and rug risk intelligence platform. It offers free public API access to token data, risk scores, and market insights, helping users assess token safety and market trends. The service aggregates on‑chain data, provides token listings, whale wallet tracking, and alerts via Telegram, aiming to deliver transparent, evidence‑first research for the Solana ecosystem.
image: https://sol-radar.com/assets/solradar-share-purple-v1.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at sol-radar.com.
  name: SolRadar MCP Server
  slug: sol-radar-com-mcp-yml
modified: '2026-11-24'
name: SolRadar
nav: Providers
network: true
overview: 'SolRadar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solana, Tokens, Scanner, and Rug Risk.


  SolRadar''s developer surface includes documentation and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 13.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SolRadar Domain Security
  slug: sol-radar-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: query-solradar
  slug: sol-radar-com-query-skill
  url: https://artifacts.apis.io/sol-radar-com/skills/sol-radar-com-query-skill.md
slug: sol-radar-com
tags:
- Company
- Solana
- Tokens
- Scanner
- Rug Risk
website: https://sol-radar.com/
---
