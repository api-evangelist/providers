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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tokenized Block Space API
  name: tokenizedblock-space
  slug: tokenizedblock-space
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/tokenizedblock-space/llms/tokenizedblock-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokenizedblock-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/tokenizedblock-space/mcp/tokenizedblock-space-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tokenizedblock-space-mcp.yml
- group: other
  href: https://artifacts.apis.io/tokenizedblock-space/hosts/tokenizedblock-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tokenizedblock-space-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tokenizedblock-space/security/tokenizedblock-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokenizedblock-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokenizedblock.space/
coverage:
  checked: '2026-11-26'
  detail: MCP endpoint only accepts POST, which is disallowed for probing
  evidence:
  - status: 405
    url: https://tokenizedblock.space/mcp
  reason: auth-required
  state: gated
created: '2026-11-26'
description: TokenizedBlock is a blockchain‑based platform that lets users create, own, and trade digital “blocks” on the Base network. It offers a gamified experience where participants can spin, earn TBLOCK tokens, and join contests, while providing wallet‑integrated functionality for swaps, passes, and community engagement. The service operates without custodial holdings, emphasizing user‑controlled assets and on‑chain interactions.
image: https://tokenizedblock.space/embed.png
layout: provider
mcp_servers:
- description: Remote MCP server at tokenizedblock.space.
  name: TokenizedBlock MCP Server
  slug: tokenizedblock-space-mcp-yml
modified: '2026-11-26'
name: TokenizedBlock
nav: Providers
network: true
overview: TokenizedBlock is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Gaming, Tokenization, Decentralized Finance, and Community.
random_paper: 25
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TokenizedBlock Domain Security
  slug: tokenizedblock-space-domain-security
  summary_line: TLSv1.3
slug: tokenizedblock-space
tags:
- Blockchain
- Gaming
- Tokenization
- Decentralized Finance
- Community
website: https://tokenizedblock.space/
---
