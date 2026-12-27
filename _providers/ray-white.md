---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.raywhite.com/rss/news
- group: auth
  href: https://artifacts.apis.io/ray-white/security/ray-white-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ray-white-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ray-white/security/ray-white-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ray-white-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.raywhite.com/
- group: company
  title: ''
  type: About
  url: https://www.raywhite.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.raywhite.com/news-and-market-insights/news-media
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/raywhitegroup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/raywhite
- group: company
  title: Ray White and REA Group announce landmark partnership
  type: Press
  url: https://www.raywhite.com/news-and-market-insights/news-media/ray-white-and-rea-group-announce-landmark-partnership
- group: auth
  href: https://artifacts.apis.io/ray-white/well-known/ray-white-security.txt
  title: security.txt
  type: SecurityTxt
  url: well-known/ray-white-security.txt
- group: agent
  href: https://artifacts.apis.io/ray-white/well-known/ray-white-well-known.yml
  title: Well-known probe index
  type: WellKnown
  url: well-known/ray-white-well-known.yml
- group: auth
  title: Security disclosure contact (security.txt)
  type: Security
  url: https://www.raywhite.com/.well-known/security.txt
- group: build
  href: https://artifacts.apis.io/ray-white/packages/ray-white-packages.yml
  title: Published packages (@raywhite, @nurturecloud npm scopes)
  type: Packages
  url: packages/ray-white-packages.yml
- group: agent
  href: https://artifacts.apis.io/ray-white/llms/ray-white-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/ray-white-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.raywhite.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raywhite.com/contact/privacy-policy
- group: commercial
  title: Legal information
  type: TermsOfService
  url: https://www.raywhite.com/contact/legal-information
- group: company
  title: ''
  type: Careers
  url: https://www.raywhite.com/property-experts/ray-white-careers
- group: other
  href: https://artifacts.apis.io/ray-white/privacy/ray-white-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ray-white-privacy-policy.yml
created: '2026-07-26'
description: Ray White is Australasia's largest real estate group, a family-owned brokerage network founded in 1902 and headquartered in Brisbane, Australia, running 550+ Australian offices and roughly a thousand offices in total across Australia, New Zealand, Indonesia, Hong Kong, China, Papua New Guinea, the Middle East and Atlanta USA, spanning residential sales, auctions, commercial (Ray White Commercial / rwc.com.au), rural and livestock, property management, projects, marine, hotels, valuations, business sales, insurance and mortgage broking through sister brand Loan Market. In the Australian property value chain Ray White sits on the AGENCY side of a portal duopoly — it lists into REA Group's realestate.com.au and Domain rather than operating a portal or a registry of its own — and it is an API CONSUMER, not an API producer. In December 2025 Ray White named realestate.com.au and PropTrack its data partners explicitly for their "industry leading API architecture", piping that licensed
  market data into its proprietary OneSystem, NurtureCloud and Pulse platforms. Its API posture is therefore honestly stated as none-published — as of 2026-07-26 no developer portal, no public API documentation, no OpenAPI or OData $metadata contract, and no published partner-API application path could be found on raywhite.com or any developer/api/docs subdomain (all of which fail DNS resolution). RESO is absent — Ray White does not appear in the RESO certification directory, which is unsurprising because RESO is a North American, NAR-driven mandate with no Australian counterpart; Australia's closest thing to a required machine-readable property rail is PEXA electronic conveyancing, which Ray White transacts through as a participant rather than exposes.
layout: provider
modified: '2026-10-06'
name: Ray White
nav: Providers
network: true
overview: 'Ray White is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Australia, Brokerage, Property Listings, and Property Management.


  Ray White''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.6
      score: 19.6
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ray-white/ray-white-2026-10-11T192828.png
security:
- kind: domain-security
  name: Ray White Domain Security
  slug: ray-white-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Ray White Vulnerability Disclosure
  slug: ray-white-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: ray-white
tags:
- Real Estate
- Australia
- Brokerage
- Property Listings
- Property Management
- Rentals
- Commercial Real Estate
- Auctions
- Valuation
- PropTech
- Conveyancing
- Mortgage
website: https://www.raywhite.com/
---
