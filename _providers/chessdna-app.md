---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: 'Free, keyless remote MCP server (streamable HTTP) listed in the official MCP registry as app.chessdna/chess-dna. Three read-only tools: rating_meaning (what a chess rating means), elo_change (Elo win/'
  name: Chess DNA MCP Server
  slug: chess-dna-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/chessdna-app/plans/chessdna-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chessdna-app-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://chessdna.app/privacy.html
- group: agent
  href: https://artifacts.apis.io/chessdna-app/llms/chessdna-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chessdna-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/chessdna-app/well-known/chessdna-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chessdna-app-security.txt
- group: agent
  href: https://artifacts.apis.io/chessdna-app/well-known/chessdna-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chessdna-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/chessdna-app/hosts/chessdna-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chessdna-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/chessdna-app/vendors/chessdna-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chessdna-app-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://chessdna.app/blog/index.html
- group: auth
  href: https://artifacts.apis.io/chessdna-app/security/chessdna-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chessdna-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chessdna-app/security/chessdna-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chessdna-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chessdna.app
- group: commercial
  title: ''
  type: Pricing
  url: https://chessdna.app/pricing.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chessdna.app/privacy.html
created: '2026-11-18'
description: Chess DNA provides AI‑powered tools that analyze chess games from Chess.com and Lichess, identifying recurring mistakes and offering personalized improvement plans. Users can import their game history, receive pattern‑based insights, and access a free tier as well as paid passes for deeper analysis, unlimited challenges, and cloud‑based engine support.
image: https://media.base44.com/images/public/69a04516fd2be6e9fdd5fbde/6ad14156a_ChessDNAlogo-264.png/v1/fill/w_1200,h_630/6ad14156a_ChessDNAlogo-264.png
layout: provider
mcp_servers:
- description: Remote MCP server at mhmwmgesyguaphniiedp.supabase.co over streamable HTTP; 3 tools listed.
  name: Chess DNA MCP Server
  slug: chess-dna
modified: '2026-11-21'
name: ChessDNA
nav: Providers
network: true
overview: 'ChessDNA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Chess, Artificial Intelligence, Analytics, Gaming, and Education.


  ChessDNA''s developer surface includes engineering blog, pricing, and 11 more developer resources.'
plans:
- name: ChessDNA Plans Pricing
  plan_count: 4
  slug: chessdna-app-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.37
      facet: regulatory
      mean: 18.4
      score: 15.9
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chessdna-app/chessdna-app-2026-12-08T195916.png
security:
- kind: domain-security
  name: ChessDNA Domain Security
  slug: chessdna-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ChessDNA Vulnerability Disclosure
  slug: chessdna-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: chessdna-app
tags:
- Chess
- Artificial Intelligence
- Analytics
- Gaming
- Education
website: https://chessdna.app
---
