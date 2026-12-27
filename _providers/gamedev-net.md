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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read‑only MCP tools over GameDev.net public content: unified site search, thread retrieval, recent content, and game‑industry news.'
  name: GameDev.net MCP
  slug: gamedev-net-mcp
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/gamedev-net/changelog/gamedev-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gamedev-net-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gamedev-net/security/gamedev-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gamedev-net-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/gamedev-net/llms/gamedev-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gamedev-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/gamedev-net/well-known/gamedev-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gamedev-net-security.txt
- group: agent
  href: https://artifacts.apis.io/gamedev-net/well-known/gamedev-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gamedev-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/gamedev-net/hosts/gamedev-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gamedev-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/gamedev-net/vendors/gamedev-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gamedev-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gamedev.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gamedev.net/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://gamedev.net/news/
- group: start
  title: ''
  type: Login
  url: https://gamedev.net/account/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gamedev.net/developers/mcp/
- group: operate
  title: ''
  type: ChangeLog
  url: https://gamedev.net/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://gamedev.net/guide/
- group: auth
  href: https://artifacts.apis.io/gamedev-net/security/gamedev-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gamedev-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gamedev-net/security/gamedev-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gamedev-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gamedev.net/
- group: docs
  title: ''
  type: Documentation
  url: https://gamedev.net/tutorials/
- group: company
  title: ''
  type: Blog
  url: https://gamedev.net/blogs/
- group: operate
  title: ''
  type: Support
  url: https://gamedev.net/forums/
- group: commercial
  title: ''
  type: Pricing
  url: https://gamedev.net/account/signup/
created: '2026-11-09'
description: GameDev.net is a long‑standing online community and resource hub for game developers, offering news, tutorials, forums, blogs, and a marketplace for tools and assets. It provides extensive documentation, guides, and community support for all stages of game development, from design to publishing.
image: https://gamedev.net/static/images/gamedev-social-card.e9841bc8d246.webp
layout: provider
modified: '2026-11-09'
name: GameDev.net
nav: Providers
network: true
overview: 'GameDev.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Community, Tutorials, and Forums.


  GameDev.net''s developer surface includes changelog, getting-started guide, documentation, engineering blog, support, pricing, and 15 more developer resources.'
random_paper: 21
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 26.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.36
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 85.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GameDev.net Domain Security
  slug: gamedev-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GameDev.net Vulnerability Disclosure
  slug: gamedev-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gamedev-net
tags:
- Company
- Gaming
- Community
- Tutorials
- Forums
website: https://gamedev.net/
---
