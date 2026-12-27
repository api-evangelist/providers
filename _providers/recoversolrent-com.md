---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Solana Cleanup Agentic Access
  operation_count: 4
  slug: recoversolrent-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Read‑only API for scanning Solana wallets and retrieving pricing and health information.
  name: Recover SOL Rent API
  slug: recover-sol-rent-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/recoversolrent-com/agentic-access/recoversolrent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recoversolrent-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/recoversolrent-com/plans/recoversolrent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recoversolrent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recoversolrent-com/rules/recoversolrent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/recoversolrent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/recoversolrent-com/vocabulary/recoversolrent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recoversolrent-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/recoversolrent-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recoversolrent-com/errors/recoversolrent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recoversolrent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recoversolrent-com/conformance/recoversolrent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recoversolrent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recoversolrent-com/llms/recoversolrent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recoversolrent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/recoversolrent-com/mcp/recoversolrent-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recoversolrent-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/recoversolrent-com/hosts/recoversolrent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recoversolrent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/recoversolrent-com/vendors/recoversolrent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recoversolrent-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://recoversolrent.com/status
- group: company
  title: ''
  type: Blog
  url: https://recoversolrent.com/blog
- group: auth
  href: https://artifacts.apis.io/recoversolrent-com/security/recoversolrent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recoversolrent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recoversolrent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://recoversolrent.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://recoversolrent.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://recoversolrent.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recoversolrent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recoversolrent.com/privacy
created: '2026-11-22'
description: 'Solana Cleanup provides a non-custodial service that scans Solana wallets to identify empty token accounts and reclaim the rent (lamports) locked in them. The platform operates as a read‑only tool: it never requests seed phrases or private keys, and all transactions require explicit wallet approval. Users can connect their wallet to view recoverable rent, see detailed fee breakdowns, and earn referral rewards. The service charges a 10% success fee on recovered SOL, with a 50/50 split for referrals. Documentation, pricing, and API details are publicly available, and the product emphasizes transparency and security.'
image: https://recoversolrent.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at recoversolrent.com.
  name: Solana Cleanup MCP Server
  slug: recoversolrent-com-mcp-yml
modified: '2026-11-22'
name: Solana Cleanup
nav: Providers
network: true
overview: 'Solana Cleanup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Solana, Cleanup, Rent Recovery, Blockchain, and Cryptocurrency.


  The Solana Cleanup catalog on APIs.io includes 1 Spectral governance ruleset.


  Solana Cleanup''s developer surface includes engineering blog, documentation, API reference, pricing, and 16 more developer resources.'
plans:
- name: Solana Cleanup Plans Pricing
  plan_count: 1
  slug: recoversolrent-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Solana Cleanup API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: recoversolrent-com-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 24.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.46
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 24.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Solana Cleanup Domain Security
  slug: recoversolrent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: discovery-skill
  slug: recoversolrent-com-discovery-skill
  url: https://artifacts.apis.io/recoversolrent-com/skills/recoversolrent-com-discovery-skill.md
slug: recoversolrent-com
tags:
- Solana
- Cleanup
- Rent Recovery
- Blockchain
- Cryptocurrency
website: https://recoversolrent.com/
---
