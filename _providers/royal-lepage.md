---
access_model:
  confidence: high
  label: No published developer access · Licensed listing data via CREA DDF
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - website
  - terms-of-service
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
api_count: 1
apis:
- description: No public developer API is published; the site states data is provided via CREA DDF and prohibits automated access.
  name: Royal LePage API
  slug: royal-lepage-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/royal-lepage/hosts/royal-lepage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/royal-lepage-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.royallepage.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rlpnetwork.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.royallepage.ca/feed/
- group: auth
  href: https://artifacts.apis.io/royal-lepage/security/royal-lepage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/royal-lepage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.royallepage.ca/en/
- group: company
  title: ''
  type: About
  url: https://www.royallepage.ca/en/realestate/about-us/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.bridgemarq.com/
- group: start
  title: ''
  type: Portal
  url: https://www.rlpnetwork.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.royallepage.ca/en/realestate/about-us/media-room/
- group: other
  title: ''
  type: Research
  url: https://www.royallepage.ca/en/realestate/house-prices/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.royallepage.ca/en/realestate/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.royallepage.ca/en/realestate/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.royallepage.ca/en/realestate/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://www.royallepage.ca/en/realestate/join-us/
- group: other
  title: ''
  type: Accessibility
  url: https://www.royallepage.ca/en/realestate/accessibility/
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/royal-lepage
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/royallepage/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/royal_lepage
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/RoyalLePageCanada
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Royal_LePage
- group: other
  title: ''
  type: Wikidata
  url: https://www.wikidata.org/wiki/Q7374385
- group: build
  title: ''
  type: GitHubProfile
  url: https://github.com/RoyalLePage
- group: design
  href: https://artifacts.apis.io/royal-lepage/conformance/royal-lepage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/royal-lepage-conformance.yml
- group: design
  href: https://artifacts.apis.io/royal-lepage/json-ld/royal-lepage-organization.jsonld
  title: ''
  type: JSONLD
  url: json-ld/royal-lepage-organization.jsonld
- group: other
  href: https://artifacts.apis.io/royal-lepage/privacy/royal-lepage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/royal-lepage-privacy-policy.yml
coverage:
  checked: '2026-12-20'
  detail: The website and terms state no public developer API is offered and automated access is prohibited.
  evidence:
  - status: 200
    url: https://www.royallepage.ca/en/realestate/legal-notice/
  reason: no-developer-program
  state: none
created: '2026-07-26'
description: 'Royal LePage is Canada''s largest residential real estate brokerage brand, founded in Toronto in 1913 as A.E. LePage and operated today under franchise and corporately-owned brokerages by Bridgemarq Real Estate Services (TSX: BRE), an affiliate of Brookfield. It spans roughly 20,000 licensed REALTORS across 600-plus offices nationwide, and sits in the value chain as a brokerage/franchisor rather than as a data platform. Its consumer search at royallepage.ca is a downstream CONSUMER of listing data, not a publisher of it - the site states its inventory is "226,755 active MLS listings via the CREA DDF network," meaning the machine-readable feed belongs to the Canadian Real Estate Association''s Data Distribution Facility, not to Royal LePage. On API posture the honest finding is that there is none published for developers - no developer portal, no documented API, no OpenAPI or OData $metadata, no RESO Web API or Data Dictionary certification anywhere in evidence (RESO is a US
  NAR-adjacent regime and is simply absent from the Canadian brokerage layer), and no SDKs, webhooks, or Postman collections. Account registration on the site creates a Virtual Office Website (VOW) relationship with Royal LePage Real Estate Services, Brokerage that restricts data to personal, non-commercial use, and the legal notice expressly forbids "spiders, robots, crawlers, data mining tools, or the like." Any programmatic access to the underlying Canadian listing record runs through CREA membership and the DDF licence, not through Royal LePage.'
image: https://www.royallepage.ca/media/main/svg/logos/rlp_crec_logo_en.svg
jsonld:
- class_count: 0
  name: Royal Lepage Organization Context
  property_count: 0
  slug: royal-lepage-organization
layout: provider
modified: '2026-10-06'
name: Royal LePage
nav: Providers
network: true
overview: 'Royal LePage is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Canada, Property Listings, MLS, and Brokerage.


  The Royal LePage catalog on APIs.io includes 1 JSON-LD context.


  Royal LePage''s developer surface includes engineering blog, documentation, developer portal, support, YouTube channel, and 21 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 20.6
      score: 13.5
      weight: 0.15
    base: 19.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.36
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.2
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 7.9
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/royal-lepage/royal-lepage-2026-09-02T154148.png
security:
- kind: domain-security
  name: Royal LePage Domain Security
  slug: royal-lepage-domain-security
  summary_line: TLSv1.3 · DMARC
slug: royal-lepage
tags:
- Real Estate
- Canada
- Property Listings
- MLS
- Brokerage
- IDX
- VOW
- Residential Real Estate
- Franchise
- PropTech
website: https://www.royallepage.ca/en/
---
