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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/starchild-music/plans/starchild-music-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/starchild-music-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/starchild-music/llms/starchild-music-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starchild-music-llms.txt
- group: other
  href: https://artifacts.apis.io/starchild-music/hosts/starchild-music-hosts.yml
  title: ''
  type: Hosts
  url: hosts/starchild-music-hosts.yml
- group: other
  href: https://artifacts.apis.io/starchild-music/vendors/starchild-music-vendors.yml
  title: ''
  type: Vendors
  url: vendors/starchild-music-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://starchild.music/press
- group: start
  title: ''
  type: Login
  url: https://starchild.music/login
- group: auth
  href: https://artifacts.apis.io/starchild-music/security/starchild-music-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starchild-music-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://starchild.music/
- group: docs
  title: ''
  type: Documentation
  url: https://starchild.music/how-it-works
- group: start
  title: ''
  type: GettingStarted
  url: https://starchild.music/signup
- group: operate
  title: ''
  type: Support
  url: https://starchild.music/contact
- group: company
  title: ''
  type: Blog
  url: https://starchild.music/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://starchild.music/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://starchild.music/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://starchild.music/legal
coverage:
  checked: '2026-11-26'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 403
    url: https://starchild.music/openapi.json
  - status: 0
    url: https://api.starchild.music/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Starchild Music is an adaptive marketplace for songwriters, catalog owners, and artists to license and personalize music. It offers a searchable library of original songs, tools for auditioning tracks, and flexible licensing options for creators and producers. Users can explore songs by genre, mood, or purpose, and purchase licenses for use in recordings, films, ads, or personal projects. The platform also provides pricing plans, API access for integration, and support resources for developers and musicians alike.
image: https://media.starchild.music/marketplace/meta/og-default.png
layout: provider
modified: '2026-11-26'
name: Starchild Music
nav: Providers
network: true
overview: 'Starchild Music is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music Licensing, Song Marketplace, Catalog, Sync Licensing, and Royalty-Free Music.


  Starchild Music''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Starchild Music Plans Pricing
  plan_count: 11
  slug: starchild-music-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 23.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.48
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 22.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Starchild Music Domain Security
  slug: starchild-music-domain-security
  summary_line: TLSv1.3
slug: starchild-music
tags:
- Music Licensing
- Song Marketplace
- Catalog
- Sync Licensing
- Royalty-Free Music
website: https://starchild.music/
---
