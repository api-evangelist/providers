---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Flipzi Agentic Access
  operation_count: 31
  slug: flipzi-io-agentic-access
  summary_line: 31 operations · 4 acting
api_count: 1
apis:
- baseURL: https://data.flipzi.io
  baseurl_source: declared
  description: Prices, history, analytics, bulk lookups and the changed-price feed.
  name: Flipzi Cards API
  slug: flipzi-io-cards-api
- baseURL: https://data.flipzi.io
  baseurl_source: declared
  description: Games, sets, cards and set-level valuation.
  name: Flipzi Catalog API
  slug: flipzi-io-catalog-api
- baseURL: https://data.flipzi.io
  baseurl_source: declared
  description: Cross-catalog market movement.
  name: Flipzi Market API
  slug: flipzi-io-market-api
- baseURL: https://data.flipzi.io
  baseurl_source: declared
  description: Health and your own usage.
  name: Flipzi Meta API
  slug: flipzi-io-meta-api
- baseURL: https://data.flipzi.io
  baseurl_source: declared
  description: Identify a card from a photo. Included with Ultra and Mega. Served from `https://scan.flipzi.io` with a Scanner API key (`fzs_live_…`) — see the *Card scanning* chapter.
  name: Flipzi Scanning API
  slug: flipzi-io-scanning-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/flipzi-io/capabilities/flipzi-io-capability-edges.yml
  title: Flipzi Business Capability Map
  type: CapabilityMap
  url: capabilities/flipzi-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flipzi-io/agentic-access/flipzi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flipzi-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flipzi-io/plans/flipzi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flipzi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flipzi-io/rules/flipzi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flipzi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flipzi-io/json-ld/flipzi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipzi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipzi-io/vocabulary/flipzi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flipzi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flipzi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flipzi-io/data-model/flipzi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flipzi-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/flipzi-io/changelog/flipzi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flipzi-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/flipzi-io/conventions/flipzi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flipzi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flipzi-io/authentication/flipzi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flipzi-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/flipzi-io/errors/flipzi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flipzi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flipzi-io/conformance/flipzi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flipzi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flipzi-io/llms/flipzi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flipzi-io-llms.txt
- group: other
  href: https://artifacts.apis.io/flipzi-io/hosts/flipzi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flipzi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/flipzi-io/vendors/flipzi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flipzi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/flipzi-io/packages/flipzi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/flipzi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/flipzi-io/packages/flipzi-io-packages.yml
  title: ''
  type: Packages
  url: packages/flipzi-io-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://flipzi.io/account/register?product=data
- group: start
  title: ''
  type: Sandbox
  url: https://flipzi.io/api/playground/
- group: operate
  title: ''
  type: Roadmap
  url: https://flipzi.io/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://flipzi.io/api/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://flipzi.io/changelog/
- group: company
  title: ''
  type: Blog
  url: https://flipzi.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://flipzi.io/docs/data/guides/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://flipzi.io/developers/
- group: auth
  href: https://artifacts.apis.io/flipzi-io/security/flipzi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flipzi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flipzi.io
- group: docs
  title: ''
  type: Documentation
  url: https://flipzi.io/docs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flipzi.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flipzi.io/privacy-policy
created: '2026-11-26'
description: Flipzi provides a RESTful Data API delivering real-time market prices, historical data, and catalog information for trading cards across multiple languages and conditions. The service aggregates data from Cardmarket, eBay, and auction houses, offering developers comprehensive pricing, sales, and availability metrics for Pokémon, One Piece, and other collectible card games. Users can query card prices by condition, language, and marketplace, access catalog listings, and integrate the data into pricing tools, collection management apps, and market analysis platforms.
image: https://flipzi.io/assets/og-image.png
json_schemas:
- name: AuctionSale
  property_count: 16
  slug: flipzi-io-auction-sale
- name: Card
  property_count: 16
  slug: flipzi-io-card
- name: CardSummary
  property_count: 16
  slug: flipzi-io-card-summary
- name: PriceObject
  property_count: 15
  slug: flipzi-io-price-object
- name: SoldPriceObject
  property_count: 18
  slug: flipzi-io-sold-price-object
- name: SoldSale
  property_count: 19
  slug: flipzi-io-sold-sale
jsonld:
- class_count: 34
  name: Flipzi Io Context
  property_count: 144
  slug: flipzi-io-context
layout: provider
modified: '2026-11-26'
name: Flipzi
nav: Providers
network: true
overview: 'Flipzi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cards API, Catalog API, Market API, and 2 more. Tagged areas include Company, Trading Cards, Market Data, and Pricing.


  The Flipzi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flipzi''s developer surface includes changelog, authentication, signup flow, sandbox, pricing, engineering blog, getting-started guide, and 24 more developer resources.'
plans:
- name: Flipzi Plans Pricing
  plan_count: 5
  slug: flipzi-io-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Flipzi API Rules
  rule_count: 73
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 8
  slug: flipzi-io-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.38
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flipzi-io/flipzi-io-2026-12-08T205939.png
security:
- kind: authentication
  name: Flipzi Authentication
  slug: flipzi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flipzi Domain Security
  slug: flipzi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: flipzi-io-card-price-history
  slug: flipzi-io-card-price-history
  url: https://artifacts.apis.io/flipzi-io/skills/flipzi-io-card-price-history.md
- name: flipzi-io-scan-card
  slug: flipzi-io-scan-card
  url: https://artifacts.apis.io/flipzi-io/skills/flipzi-io-scan-card.md
slug: flipzi-io
tags:
- Company
- Trading Cards
- Market Data
- Pricing
website: https://flipzi.io
---
