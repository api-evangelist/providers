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
    agent_skills: partial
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Audioknihy.cz provides a price-comparison API for Czech audiobooks.
  name: Audioknihy API
  slug: audioknihy-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/audioknihy-cz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/audioknihy-cz/llms/audioknihy-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audioknihy-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/audioknihy-cz/mcp/audioknihy-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/audioknihy-cz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/audioknihy-cz/well-known/audioknihy-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audioknihy-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/audioknihy-cz/hosts/audioknihy-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audioknihy-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/audioknihy-cz/vendors/audioknihy-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audioknihy-cz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/audioknihy-cz/security/audioknihy-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audioknihy-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audioknihy.cz/
- group: company
  title: ''
  type: Blog
  url: https://audioknihy.cz/blog
- group: operate
  title: ''
  type: Support
  url: https://audioknihy.cz/kontakt
- group: commercial
  title: ''
  type: Pricing
  url: https://audioknihy.cz/ceny
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audioknihy.cz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audioknihy.cz/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://audioknihy.cz/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://audioknihy.cz/prihlasit
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://audioknihy.cz/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-02'
  detail: MCP endpoint https://audioknihy.cz/api/mcp requires POST JSON-RPC which returns 406 Not Acceptable without authentication.
  evidence:
  - status: 406
    url: https://audioknihy.cz/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-02'
description: 'audioknihy-cz is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://audioknihy.cz/logo-icon-transparent.png
layout: provider
mcp_servers:
- description: Remote MCP server at audioknihy.cz.
  name: Audioknihy.cz MCP Server
  slug: audioknihy-cz-mcp-yml
modified: '2026-11-02'
name: Audioknihy.cz
nav: Providers
network: true
overview: 'Audioknihy.cz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Books, Comparison, Czech, and Marketplace.


  Audioknihy.cz''s developer surface includes engineering blog, support, pricing, signup flow, and 12 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 10.9
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/audioknihy-cz/audioknihy-cz-2026-12-08T193243.png
security:
- kind: domain-security
  name: Audioknihy.cz Domain Security
  slug: audioknihy-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 13
skills:
- name: browse-genres
  slug: audioknihy-cz-browse-genres
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-browse-genres.md
- name: compare-all-offers
  slug: audioknihy-cz-compare-all-offers
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-compare-all-offers.md
- name: find-cheapest-offer
  slug: audioknihy-cz-find-cheapest-offer
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-find-cheapest-offer.md
- name: get-audiobook-rankings
  slug: audioknihy-cz-get-audiobook-rankings
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-get-audiobook-rankings.md
- name: get-audiobook
  slug: audioknihy-cz-get-audiobook
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-get-audiobook.md
- name: get-author
  slug: audioknihy-cz-get-author
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-get-author.md
- name: get-narrator
  slug: audioknihy-cz-get-narrator
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-get-narrator.md
- name: get-price-index
  slug: audioknihy-cz-get-price-index
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-get-price-index.md
- name: get-price-trend
  slug: audioknihy-cz-get-price-trend
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-get-price-trend.md
- name: get-publisher
  slug: audioknihy-cz-get-publisher
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-get-publisher.md
- name: list-partners
  slug: audioknihy-cz-list-partners
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-list-partners.md
- name: search-audiobooks
  slug: audioknihy-cz-search-audiobooks
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-search-audiobooks.md
- name: search-by-filters
  slug: audioknihy-cz-search-by-filters
  url: https://artifacts.apis.io/audioknihy-cz/skills/audioknihy-cz-search-by-filters.md
slug: audioknihy-cz
tags:
- Audio
- Books
- Comparison
- Czech
- Marketplace
website: https://audioknihy.cz/
---
