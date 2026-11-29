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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/arena-club/security/arena-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arena-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arenaclub.com
- group: other
  title: ''
  type: Marketplace
  url: https://arenaclub.com/marketplace
- group: operate
  title: ''
  type: Support
  url: https://arenaclubsupport.zendesk.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://arenaclub.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.arenaclub.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.arenaclub.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arenaclub
- group: agent
  href: https://artifacts.apis.io/arena-club/llms/arena-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arena-club-llms.txt
- group: commercial
  href: https://artifacts.apis.io/arena-club/terms/arena-club-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arena-club-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arena-club/privacy/arena-club-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arena-club-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arena-club/eligibility/arena-club-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arena-club-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arena-club/ai-preferences/arena-club-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arena-club-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arena-club/data-license/arena-club-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arena-club-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Arena Club ships a Next.js web app and native iOS/Android apps backed by an undocumented Express service at api.arenaclub.com, but publishes no developer portal, no API reference, no SDK and no machine-readable contract - every OpenAPI, GraphQL, MCP, agent-card and /.well-known probe against arenaclub.com, api.arenaclub.com and info.arenaclub.com returned 404.
  evidence:
  - status: 404
    url: https://api.arenaclub.com/openapi.json
  - status: 404
    url: https://api.arenaclub.com/graphql
  - status: 404
    url: https://api.arenaclub.com/.well-known/agent-card.json
  - status: 404
    url: https://arenaclub.com/.well-known/api-catalog
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: Arena Club is a technology-first trading-card and collectibles platform founded in 2022 by entrepreneur Brian Lee and baseball Hall-of-Famer Derek Jeter, operating as Arenaclub.com, Inc. The company combines AI- and computer-vision-assisted card grading, an insured physical vault with 24/7 surveillance and climate control, a digital "Showroom" where collectors organize vaulted cards into collections, and an online marketplace for buying, selling and trading slabbed sports and trading-card-game cards. Members submit cards for grading and vaulting, browse and transact in the marketplace, open digital packs, and can retrieve physical cards from the vault on demand. Arena Club ships web and native iOS/Android apps but publishes no public developer program, API documentation, or machine-readable API contract.
image: https://assets.arenaclub.com/homepage_assets/social_img.png
layout: provider
modified: '2026-08-06'
name: Arena Club
nav: Providers
network: true
overview: 'Arena Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collectibles, Trading Cards, Marketplace, and E-Commerce.


  Arena Club''s developer surface includes support, signup flow, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.8
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arena-club/arena-club-2026-08-07T161644.png
security:
- kind: domain-security
  name: Arena Club Domain Security
  slug: arena-club-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arena-club
tags:
- Company
- Collectibles
- Trading Cards
- Marketplace
- E-Commerce
- Sports
- Grading
- Consumer
website: https://arenaclub.com
---
