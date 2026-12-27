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
    mcp_server: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/godpack/llms/godpack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/godpack-llms.txt
- group: other
  href: https://artifacts.apis.io/godpack/hosts/godpack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/godpack-hosts.yml
- group: other
  href: https://artifacts.apis.io/godpack/vendors/godpack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/godpack-vendors.yml
- group: auth
  href: https://artifacts.apis.io/godpack/security/godpack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/godpack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://godpack.com/
- group: company
  title: ''
  type: About
  url: https://godpack.com/about/
- group: company
  title: ''
  type: Blog
  url: https://godpack.com/p/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://godpack.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://godpack.com/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/godpack
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/godpackapp/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/godpack
created: '2026-12-16'
description: Godpack (godpack.com) is a Y Combinator-backed website where collectors open digital packs of Pokémon cards online and pull real physical cards, from Near Mint singles to graded slabs, which they can hold in a vault, trade back or have shipped. It advertises a 100% expected return and publishes provably fair odds and pull rates. Godpack is owned and operated by Abelian, Inc., a Delaware corporation. Its site has no public developer documentation or API reference.
image: https://godpack.com/assets/godpack-link-preview-v3.jpg
layout: provider
modified: '2026-12-16'
name: Godpack
nav: Providers
network: true
overview: 'Godpack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pokémon, Trading Cards, Collectibles, and Pack Opening.


  Godpack''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Godpack Plans Pricing
  plan_count: 0
  slug: godpack-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Godpack Rate Limits
  slug: godpack-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Godpack Domain Security
  slug: godpack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: godpack
tags:
- Company
- Pokémon
- Trading Cards
- Collectibles
- Pack Opening
- Gaming
- Y Combinator
website: https://godpack.com/
---
