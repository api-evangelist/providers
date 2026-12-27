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
    markdown_negotiation: true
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
  score: 4.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for VibeHacker platform providing access to product listings, guides, and community features.
  name: VibeHacker API
  slug: vibehacker-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/vibehacker-com/llms/vibehacker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibehacker-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vibehacker-com/mcp/vibehacker-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vibehacker-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/vibehacker-com/hosts/vibehacker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibehacker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibehacker-com/vendors/vibehacker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibehacker-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibehacker.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibehacker.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://vibehacker.com/news
- group: start
  title: ''
  type: Login
  url: https://vibehacker.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://vibehacker.com/guides
- group: auth
  href: https://artifacts.apis.io/vibehacker-com/security/vibehacker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibehacker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibehacker.com/
coverage:
  checked: '2026-11-28'
  detail: Documentation is public but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://vibehacker.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: VibeHacker is an AI product discovery platform where builders can find, review, and launch AI products. It hosts community discussions, rankings, and a marketplace for AI tools, offering news, guides, and support for developers and enthusiasts.
image: https://vibehacker.com/opengraph-image?e2f239fd0e20130f
layout: provider
mcp_servers:
- description: Remote MCP server at vibehacker.com.
  name: VibeHacker MCP Server
  slug: vibehacker-com-mcp-yml
modified: '2026-11-28'
name: VibeHacker
nav: Providers
network: true
overview: 'VibeHacker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketplace, Community, and Reviews.


  VibeHacker''s developer surface includes documentation and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VibeHacker Domain Security
  slug: vibehacker-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vibehacker-com
tags:
- Company
- Artificial Intelligence
- Marketplace
- Community
- Reviews
- Product
website: https://vibehacker.com/
---
