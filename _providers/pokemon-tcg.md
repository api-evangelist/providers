---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pokémon TCG API Agentic Access
  operation_count: 8
  slug: pokemon-tcg-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.pokemontcg.io/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Individual Pokémon, Trainer, and Energy cards with full gameplay data, images, legalities, and market prices.
  name: Pokémon TCG API Cards API
  slug: pokemon-tcg-cards-api
- baseURL: https://api.pokemontcg.io/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The controlled vocabularies used across cards - energy types, card subtypes, supertypes, and rarities.
  name: Pokémon TCG API Metadata API
  slug: pokemon-tcg-metadata-api
- baseURL: https://api.pokemontcg.io/v2
  baseurl_source: declared
  description: Trading card game sets (expansions), from Base Set onward.
  name: Pokémon TCG API Sets API
  slug: pokemon-tcg-sets-api
artifact_total: 14
collections:
- collection_type: open
  name: Pokémon TCG Cards API
  slug: open-pokemon-tcg-cards-api
- collection_type: open
  name: Pokémon TCG Cards Metadata API
  slug: open-pokemon-tcg-metadata-api
- collection_type: open
  name: Pokémon TCG Cards Sets API
  slug: open-pokemon-tcg-sets-api
- collection_type: open
  name: Pokémon TCG API
  slug: open-pokemon-tcg
common:
- group: agent
  href: https://artifacts.apis.io/pokemon-tcg/agentic-access/pokemon-tcg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pokemon-tcg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pokemon-tcg/security/pokemon-tcg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pokemon-tcg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pokemon-tcg/authentication/pokemon-tcg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pokemon-tcg-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://pokemontcg.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pokemontcg.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PokemonTCG
- group: start
  title: ''
  type: PortalSignup
  url: https://dev.pokemontcg.io
- group: build
  title: ''
  type: SDKs
  url: https://docs.pokemontcg.io/sdks/overview
- group: docs
  title: ''
  type: RateLimitsDocumentation
  url: https://docs.pokemontcg.io/getting-started/rate-limits
- group: auth
  title: ''
  type: Authentication
  url: https://docs.pokemontcg.io/getting-started/authentication
- group: design
  title: ''
  type: Errors
  url: https://docs.pokemontcg.io/getting-started/errors
- group: commercial
  href: https://artifacts.apis.io/pokemon-tcg/plans/pokemon-tcg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pokemon-tcg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pokemon-tcg/rate-limits/pokemon-tcg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pokemon-tcg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pokemon-tcg/finops/pokemon-tcg-finops.yml
  title: ''
  type: FinOps
  url: finops/pokemon-tcg-finops.yml
created: '2026-07-11'
description: The Pokémon TCG API is a free, community-run REST API created and maintained by Andrew Backes that serves Pokémon Trading Card Game data - more than 20,000 cards across 170+ sets, from Base Set onward. Every card carries full gameplay data (attacks, abilities, weaknesses, resistances, retreat costs), format legalities, high-resolution card images, and daily-updated market prices from TCGplayer and Cardmarket. A Lucene-like query syntax supports keyword, phrase, wildcard, exact, range, and nested-field searches across every field. The API works without authentication at a reduced rate limit; a free API key from the developer portal, sent in the X-Api-Key header, raises the limits. Official SDKs cover Python, Ruby, JavaScript, TypeScript, C#, Kotlin, PHP, Go, Dart, and Elixir.
finops:
- has_sources: true
  method: generated
  name: Pokémon TCG API Finops
  primary_unit: ''
  service_category: Gaming and Entertainment Data
  slug: pokemon-tcg-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pokemon-tcg.png
layout: provider
modified: '2026-07-11'
name: Pokémon TCG API
nav: Providers
network: true
overview: 'Pokémon TCG API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Cards API, Metadata API, and Sets API. Tagged areas include Pokemon, Trading Cards, TCG, Gaming, and Card Games.


  The Pokémon TCG API catalog on APIs.io includes 1 Spectral governance ruleset.


  Pokémon TCG API''s developer surface includes authentication, documentation, and 12 more developer resources.'
plans:
- name: Pokémon TCG API Plans Pricing
  plan_count: 3
  slug: pokemon-tcg-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Pokémon TCG API Rate Limits
  slug: pokemon-tcg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Pokémon TCG API API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: pokemon-tcg-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 32.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.29
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pokemon-tcg/pokemon-tcg-2026-09-02T151635.png
security:
- kind: authentication
  name: Pokémon TCG API Authentication
  slug: pokemon-tcg-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pokémon TCG API Domain Security
  slug: pokemon-tcg-domain-security
  summary_line: TLSv1.3
slug: pokemon-tcg
tags:
- Pokemon
- Trading Cards
- TCG
- Gaming
- Card Games
- Collectibles
- Card Prices
website: https://pokemontcg.io
---
