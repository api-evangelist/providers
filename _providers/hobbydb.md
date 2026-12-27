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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://hobbydb.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.hobbydb.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.hobbydb.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hobbydb.com/marketplaces/hobbydb/subscriptions
- group: start
  title: ''
  type: SignUp
  url: https://www.hobbydb.com/marketplaces/hobbydb/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://www.hobbydb.com/marketplaces/hobbydb/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.hobbydb.com/support/solutions/articles/36000264473-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.hobbydb.com/support/solutions/articles/36000268817
- group: auth
  href: https://artifacts.apis.io/hobbydb/security/hobbydb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hobbydb-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hobbydb/terms/hobbydb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hobbydb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hobbydb/privacy/hobbydb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hobbydb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hobbydb/eligibility/hobbydb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hobbydb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hobbydb/ai-preferences/hobbydb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hobbydb-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hobbydb/data-license/hobbydb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hobbydb-data-license.yml
created: '2026-07-17'
description: hobbyDB is a database and marketplace for collectibles — a platform that lets anyone catalog, offer, buy, and sell just about any collectible (Funko Pops, action figures, trading cards, die-cast, and more) at any time, from anywhere, in auction-style or fixed-price formats. It pairs a community-curated reference database of collectible items and variants with personal collection-management tools (lists, condition and grading tracking, pre-orders, trades, and import/export) and a peer-to-peer marketplace for transactions between collectors. hobbyDB is a Techstars-backed company.
image: https://images.hobbydb.com/processed_uploads/market/logo/1/1733769842-158379384103007-0004-6756/hobbyDB_Logo.svg
layout: provider
modified: '2026-07-19'
name: hobbyDB
nav: Providers
network: true
overview: 'hobbyDB is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collectibles, Marketplace, Database, and Collection.


  hobbyDB''s developer surface includes engineering blog, pricing, signup flow, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hobbydb/hobbydb-2026-07-25T221311.png
security:
- kind: domain-security
  name: hobbyDB Domain Security
  slug: hobbydb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hobbydb
tags:
- Company
- Collectibles
- Marketplace
- Database
- Collection
- E-Commerce
- Auctions
- Community
website: https://hobbydb.com/
---
