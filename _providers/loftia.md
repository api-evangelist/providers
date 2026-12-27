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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/loftia/security/loftia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loftia-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.loftia.gg/feed/
- group: company
  title: Website
  type: Website
  url: https://loftia.gg/
- group: company
  title: About
  type: About
  url: https://loftia.gg/about/
- group: operate
  title: FAQ
  type: FAQ
  url: https://loftia.gg/faq/
- group: company
  title: Blog
  type: Blog
  url: https://loftia.gg/blog/
- group: start
  title: Sign Up
  type: SignUp
  url: https://loftia.gg/register/
- group: start
  title: Login
  type: Login
  url: https://loftia.gg/login/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://loftia.gg/privacy/
- group: company
  title: Careers
  type: Careers
  url: https://loftia.gg/jobs/
- group: company
  title: Press Kit
  type: PressKit
  url: https://loftia.gg/press/
- group: operate
  title: Community
  type: Support
  url: https://discord.gg/loftia
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/qloudgames
- group: other
  title: Steam
  type: Steam
  url: https://store.steampowered.com/app/2320980/Loftia/
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://au.linkedin.com/company/qloud-games
- group: other
  href: https://artifacts.apis.io/loftia/privacy/loftia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loftia-privacy-policy.yml
created: '2026-07-17'
description: Loftia is a cozy, solarpunk massively-multiplayer online (MMO) game developed by Qloud Games Pty Ltd, a remote-first indie studio founded in 2022 and headquartered in Sydney, Australia. Set across floating islands in a warm, sustainable world, players farm, craft, decorate, socialize, and build a life in the sky alongside friends in a shared world that grows over time. The studio (founded by Eric Mallon, Martina Qin, and Michael Su) raised a $5M seed round led by BITKRAFT Ventures and GFR Fund with participation from Andreessen Horowitz (a16z), and took part in a16z's SPEEDRUN gaming accelerator. Loftia is a consumer game company with no public developer API surface as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loftia.png
layout: provider
modified: '2026-10-06'
name: Loftia
nav: Providers
network: true
overview: 'Loftia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Gaming, MMO, and Entertainment.


  Loftia''s developer surface includes FAQ, engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loftia/loftia-2026-07-25T225452.png
security:
- kind: domain-security
  name: Loftia Domain Security
  slug: loftia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loftia
tags:
- Company
- Games
- Gaming
- MMO
- Entertainment
- Consumer
- Solarpunk
website: https://loftia.gg/
---
