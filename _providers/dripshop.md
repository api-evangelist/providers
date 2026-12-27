---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party GraphQL API powering Drip Shop Live's livestream shopping clients — streams, auctions, box breaks, giveaways, catalog, carts, orders, payments and messaging. 268 queries, 283 mutations, 56
  name: Drip Shop Live GraphQL API
  slug: drip-shop-live-graphql-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.dripshop.live/blog/
- group: docs
  href: https://artifacts.apis.io/dripshop/graphql/dripshop-schema.graphql
  title: ''
  type: GraphQL
  url: graphql/dripshop-schema.graphql
- group: auth
  href: https://artifacts.apis.io/dripshop/authentication/dripshop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dripshop-authentication.yml
- group: design
  href: https://artifacts.apis.io/dripshop/conventions/dripshop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dripshop-conventions.yml
- group: design
  href: https://artifacts.apis.io/dripshop/data-model/dripshop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dripshop-data-model.yml
- group: design
  href: https://artifacts.apis.io/dripshop/conformance/dripshop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dripshop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dripshop/mcp/dripshop-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dripshop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dripshop/llms/dripshop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dripshop-llms.txt
- group: auth
  href: https://artifacts.apis.io/dripshop/security/dripshop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dripshop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dripshop.live/
- group: operate
  title: ''
  type: Support
  url: https://help.dripshop.live/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://host.dripshop.live/creator-program/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dripshop.live/tos
- group: commercial
  href: https://artifacts.apis.io/dripshop/terms/dripshop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dripshop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dripshop/eligibility/dripshop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dripshop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dripshop/ai-preferences/dripshop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dripshop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dripshop/data-license/dripshop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dripshop-data-license.yml
created: '2026-07-17'
description: Drip Shop Live (legal entity Flourish Cares, Inc. DBA Drip Shop Live) is a livestream shopping marketplace and community built for collectors. Sellers host live streams to run realtime auctions, box breaks, provably-fair pull games and giveaways across trading cards (Pokémon, Magic, Yu-Gi-Oh!, Digimon), sports cards and other collectibles, while buyers watch, bid, chat and check out in-stream and earn Drip Coin rewards. The platform is crypto-native — wallet sign-in, Solana, Base and a Farcaster mini-app — alongside Stripe and PayPal payments, and is backed by Kindred Ventures. It runs on a single first-party GraphQL API (introspection enabled) powering its iOS, Android and web clients.
graphqls:
- description: Drip Shop Live (legal entity **Flourish Cares, Inc.** DBA Drip Shop Live) operates a
  name: Drip Shop Live GraphQL API
  slug: dripshop-graphql
image: https://cdn.dripshop.live/images/mini_app_hero.jpg
layout: provider
modified: '2026-10-06'
name: Dripshop
nav: Providers
network: true
overview: 'Dripshop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Live Shopping, Collectibles, Trading Cards, and Marketplace.


  Dripshop''s developer surface includes engineering blog, authentication, support, getting-started guide, and 13 more developer resources.'
random_paper: 33
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 27.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 26.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dripshop/dripshop-2026-07-25T212415.png
security:
- kind: authentication
  name: Dripshop Authentication
  slug: dripshop-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Dripshop Domain Security
  slug: dripshop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dripshop
tags:
- Company
- Live Shopping
- Collectibles
- Trading Cards
- Marketplace
- E-Commerce
- Auctions
- Live Streaming
- Payments
- GraphQL
website: https://dripshop.live/
---
