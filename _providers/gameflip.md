---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://production-gameflip.fingershock.com/api/v1
  baseurl_source: declared
  description: Account and wallet service.
  name: Gameflip Account API
  slug: gameflip-account-api
- baseURL: https://production-gameflip.fingershock.com/api/v1
  baseurl_source: declared
  description: Create and manage sell/buy records (exchanges).
  name: Gameflip Exchange API
  slug: gameflip-exchange-api
- baseURL: https://production-gameflip.fingershock.com/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Create and manipulate listings of items for sale.
  name: Gameflip Listing API
  slug: gameflip-listing-api
- baseURL: https://production-gameflip.fingershock.com/api/v1
  baseurl_source: declared
  description: Account profile service.
  name: Gameflip Profile API
  slug: gameflip-profile-api
- baseURL: https://production-gameflip.fingershock.com/api/v1
  baseurl_source: declared
  description: Create listings/escrow for multiple Steam items with one trade offer.
  name: Gameflip Steam Bulk API
  slug: gameflip-steam-bulk-api
- baseURL: https://production-gameflip.fingershock.com/api/v1
  baseurl_source: declared
  description: Escrow Steam items.
  name: Gameflip Steam Escrow API
  slug: gameflip-steam-escrow-api
artifact_total: 18
collections:
- collection_type: open
  name: Gameflip API (GFAPI) Account API
  slug: open-gameflip-account-api
- collection_type: open
  name: Gameflip API (GFAPI) Account Exchange API
  slug: open-gameflip-exchange-api
- collection_type: open
  name: Gameflip API (GFAPI) Account Listing API
  slug: open-gameflip-listing-api
- collection_type: open
  name: Gameflip API (GFAPI) Account Profile API
  slug: open-gameflip-profile-api
- collection_type: open
  name: Gameflip API (GFAPI) Account Steam Bulk API
  slug: open-gameflip-steam-bulk-api
- collection_type: open
  name: Gameflip API (GFAPI) Account Steam Escrow API
  slug: open-gameflip-steam-escrow-api
common:
- group: operate
  href: https://artifacts.apis.io/gameflip/rate-limits/gameflip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gameflip-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/gameflip/skills/gameflip-create-and-sell.md
  title: ''
  type: AgentSkill
  url: skills/gameflip-create-and-sell.md
- group: agent
  href: https://artifacts.apis.io/gameflip/mcp/gameflip-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gameflip-mcp.yml
- group: other
  href: https://artifacts.apis.io/gameflip/overlays/gameflip-gfapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gameflip-gfapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://gameflip.com
- group: start
  title: ''
  type: GettingStarted
  url: https://gameflip.github.io/gfapi/
- group: docs
  title: ''
  type: Documentation
  url: https://gameflip.github.io/gfapi/
- group: docs
  title: ''
  type: APIReference
  url: https://gameflip.github.io/gfapi/
- group: build
  href: https://artifacts.apis.io/gameflip/packages/gameflip-packages.yml
  title: ''
  type: SDKs
  url: packages/gameflip-packages.yml
- group: build
  href: https://artifacts.apis.io/gameflip/packages/gameflip-packages.yml
  title: ''
  type: Packages
  url: packages/gameflip-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gameflip
- group: operate
  title: ''
  type: Support
  url: https://support.gameflip.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://gameflip.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://gameflip.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gameflip.com/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gameflip.com/about/privacy
- group: auth
  href: https://artifacts.apis.io/gameflip/authentication/gameflip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gameflip-authentication.yml
- group: design
  href: https://artifacts.apis.io/gameflip/conventions/gameflip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gameflip-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gameflip/security/gameflip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gameflip-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gameflip/llms/gameflip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gameflip-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gameflip/terms/gameflip-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gameflip-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gameflip/privacy/gameflip-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gameflip-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gameflip/eligibility/gameflip-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gameflip-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gameflip/ai-preferences/gameflip-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gameflip-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gameflip/data-license/gameflip-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gameflip-data-license.yml
created: '2026-07-17'
description: 'Gameflip is a digital marketplace where gamers buy and sell games, in-game items, gift cards, game accounts, boosting/coaching gigs, and other digital goods, backed by an escrow-style buyer guarantee and a built-in wallet. For developers and power sellers, Gameflip publishes the GFAPI — a JSON REST API (base path /api/v1) for creating and managing listings, searching the marketplace, running exchanges (sell/buy records), reading account profiles and wallet history, and handling Steam item escrow and bulk trade-offer listings. Requests are authenticated with an API key plus a rotating TOTP one-time password sent in the Authorization header (`GFAPI <apikey>:<totp>`). Access is Beta and gated: API keys and TOTP secrets are issued to selected developers through Gameflip support / account settings. An official Node.js client library (gfapi) with sample code is published by Gameflip.'
image: https://gameflip.com/img/app/gf_logo_280x150.jpg
layout: provider
modified: '2026-07-19'
name: Gameflip
nav: Providers
network: true
overview: 'Gameflip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Exchange API, Listing API, and 3 more. Tagged areas include Company, Gaming, Marketplace, Digital Goods, and E-Commerce.


  The Gameflip catalog on APIs.io includes 1 Spectral governance ruleset.


  Gameflip''s developer surface includes getting-started guide, documentation, API reference, support, engineering blog, signup flow, authentication, and 18 more developer resources.'
random_paper: 37
rate_limits:
- limit_count: 1
  name: Gameflip Rate Limits
  slug: gameflip-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Gameflip API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: gameflip-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.48
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 18.7
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 37.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gameflip/gameflip-2026-07-25T215417.png
security:
- kind: authentication
  name: Gameflip Authentication
  slug: gameflip-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gameflip Domain Security
  slug: gameflip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create a listing and put it up for sale
  slug: gameflip-create-and-sell
  url: https://artifacts.apis.io/gameflip/skills/gameflip-create-and-sell.md
- name: Search the marketplace and buy via an exchange
  slug: gameflip-search-and-buy
  url: https://artifacts.apis.io/gameflip/skills/gameflip-search-and-buy.md
slug: gameflip
tags:
- Company
- Gaming
- Marketplace
- Digital Goods
- E-Commerce
- Payments
- Wallets
- Listings
- Steam
- Gift Cards
website: https://gameflip.com
---
