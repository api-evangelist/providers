---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API for Max Eats Out catalogue, anonymous read‑only access.
  name: Max Eats Out Public API
  slug: max-eats-out-public-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/maxeatsout-club/rate-limits/maxeatsout-club-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maxeatsout-club-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/maxeatsout-club/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/maxeatsout-club/llms/maxeatsout-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maxeatsout-club-llms.txt
- group: agent
  href: https://artifacts.apis.io/maxeatsout-club/mcp/maxeatsout-club-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maxeatsout-club-mcp.yml
- group: other
  href: https://artifacts.apis.io/maxeatsout-club/hosts/maxeatsout-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maxeatsout-club-hosts.yml
- group: other
  href: https://artifacts.apis.io/maxeatsout-club/vendors/maxeatsout-club-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maxeatsout-club-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maxeatsout.club/terms
- group: operate
  title: ''
  type: Support
  url: https://www.maxeatsout.club/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maxeatsout.club/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.maxeatsout.club/developers
- group: auth
  href: https://artifacts.apis.io/maxeatsout-club/security/maxeatsout-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxeatsout-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maxeatsout.club/
created: '2026-11-18'
description: Max Eats Out is a community-driven guide platform that helps users discover and share the best places to eat in cities around the world. The site offers city-specific guides, user‑generated recommendations, and interactive maps, allowing visitors to explore dining options, read reviews, and add their own favorite spots. It operates as a public resource without requiring authentication for browsing, focusing on crowdsourced content to assist travelers and locals alike.
image: https://www.maxeatsout.club/opengraph-image?4d5cb823e30f3201
layout: provider
mcp_servers:
- description: Remote MCP server at www.maxeatsout.club.
  name: Max Eats Out MCP Server
  slug: maxeatsout-club-mcp-yml
modified: '2026-11-18'
name: Max Eats Out
nav: Providers
network: true
overview: 'Max Eats Out is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Community, Travel, Food, Guides, and Crowdsourced.


  Max Eats Out''s developer surface includes support and 11 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 2
  name: Max Eats Out Rate Limits
  slug: maxeatsout-club-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maxeatsout-club/maxeatsout-club-2026-12-08T230347.png
security:
- kind: domain-security
  name: Max Eats Out Domain Security
  slug: maxeatsout-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maxeatsout-club
tags:
- Community
- Travel
- Food
- Guides
- Crowdsourced
website: https://maxeatsout.club/
---
