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
- group: company
  title: ''
  type: Website
  url: https://www.liveauctioneers.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.liveauctioneers.com/how-auctions-work
- group: operate
  title: ''
  type: Support
  url: https://help.liveauctioneers.com/
- group: company
  title: ''
  type: Blog
  url: https://www.liveauctioneers.com/pages/resource-center/
- group: start
  title: ''
  type: Login
  url: https://partners.liveauctioneers.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liveauctioneers.com/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liveauctioneers.com/privacy
- group: agent
  href: https://artifacts.apis.io/liveauctioneers/llms/liveauctioneers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liveauctioneers-llms.txt
- group: auth
  href: https://artifacts.apis.io/liveauctioneers/security/liveauctioneers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveauctioneers-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/liveauctioneers/terms/liveauctioneers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liveauctioneers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liveauctioneers/privacy/liveauctioneers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liveauctioneers-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liveauctioneers/eligibility/liveauctioneers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liveauctioneers-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liveauctioneers/ai-preferences/liveauctioneers-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liveauctioneers-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/liveauctioneers/data-license/liveauctioneers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liveauctioneers-data-license.yml
created: '2026-07-17'
description: LiveAuctioneers is the world's largest online marketplace for fine art, antiques, jewelry, collectibles, and luxury goods, connecting bidders with thousands of vetted auction houses worldwide. Founded in 2002 and headquartered in New York, it is part of Auction Technology Group (ATG). The platform offers live and timed online bidding, absentee and proxy bids, an auction-results and price-research database, seller consignment services, and an auctioneer partner portal. It is included in the API Evangelist network as a consumer-marketplace company profile surfaced from the Bessemer Venture Partners portfolio; it does not currently publish a public developer API.
image: https://p1.liveauctioneers.com/dist/images/logo_og.jpg
layout: provider
modified: '2026-07-20'
name: LiveAuctioneers
nav: Providers
network: true
overview: 'LiveAuctioneers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Marketplace, Auctions, and E-Commerce.


  LiveAuctioneers'' developer surface includes getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.63
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.6
  provenance: null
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
screenshot: https://apis.io/screenshots/liveauctioneers/liveauctioneers-2026-07-25T225353.png
security:
- kind: domain-security
  name: LiveAuctioneers Domain Security
  slug: liveauctioneers-domain-security
  summary_line: TLSv1.3 · DMARC
slug: liveauctioneers
tags:
- Company
- Consumer
- Marketplace
- Auctions
- E-Commerce
- Collectibles
- Art
website: https://www.liveauctioneers.com/
---
