---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Regal Entertainment Group Agentic Access
  operation_count: 9
  slug: regal-entertainment-group-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.regmovies.com/v1
  baseurl_source: declared
  description: Regal Crown Club loyalty rewards
  name: regal-entertainment-group Loyalty API
  slug: regal-entertainment-group-loyalty-api
- baseURL: https://api.regmovies.com/v1
  baseurl_source: declared
  description: Movie catalog and metadata
  name: regal-entertainment-group Movies API
  slug: regal-entertainment-group-movies-api
- baseURL: https://api.regmovies.com/v1
  baseurl_source: declared
  description: Showtime schedules and availability
  name: regal-entertainment-group Showtimes API
  slug: regal-entertainment-group-showtimes-api
- baseURL: https://api.regmovies.com/v1
  baseurl_source: declared
  description: Theatre locations and details
  name: regal-entertainment-group Theatres API
  slug: regal-entertainment-group-theatres-api
- baseURL: https://api.regmovies.com/v1
  baseurl_source: declared
  description: Ticket purchasing and reservations
  name: regal-entertainment-group Tickets API
  slug: regal-entertainment-group-tickets-api
artifact_total: 26
collections:
- collection_type: open
  name: Regal Cinema API
  slug: open-regal-cinema
- collection_type: open
  name: Regal Cinema Loyalty API
  slug: open-regal-entertainment-group-loyalty-api
- collection_type: open
  name: Regal Cinema Loyalty Movies API
  slug: open-regal-entertainment-group-movies-api
- collection_type: open
  name: Regal Cinema Loyalty Showtimes API
  slug: open-regal-entertainment-group-showtimes-api
- collection_type: open
  name: Regal Cinema Loyalty Theatres API
  slug: open-regal-entertainment-group-theatres-api
- collection_type: open
  name: Regal Cinema Loyalty Tickets API
  slug: open-regal-entertainment-group-tickets-api
common:
- group: commercial
  href: https://artifacts.apis.io/regal-entertainment-group/plans/regal-entertainment-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/regal-entertainment-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/regal-entertainment-group/rate-limits/regal-entertainment-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/regal-entertainment-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/regal-entertainment-group/finops/regal-entertainment-group-finops.yml
  title: ''
  type: FinOps
  url: finops/regal-entertainment-group-finops.yml
- group: other
  href: https://artifacts.apis.io/regal-entertainment-group/capabilities/regal-entertainment-group-capability-edges.yml
  title: Regal Entertainment Group Business Capability Map
  type: CapabilityMap
  url: capabilities/regal-entertainment-group-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/regal-entertainment-group/agentic-access/regal-entertainment-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/regal-entertainment-group-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/regal-entertainment-group/security/regal-entertainment-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regal-entertainment-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/regal-entertainment-group/authentication/regal-entertainment-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/regal-entertainment-group-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.regmovies.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.regmovies.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regal-entertainment-group
- group: company
  title: ''
  type: Twitter
  url: https://x.com/regalmovies
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/regal-entertainment-group/refs/heads/main/openapi/regal-cinema-openapi.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/regal-entertainment-group/refs/heads/main/vocabulary/regal-entertainment-group-vocabulary.yml
description: Regal Entertainment Group operates one of the largest motion picture theatre circuits in the United States, with theatres located in densely populated metropolitan markets. Regal provides a developer API portal at developer.regmovies.com, built on Azure API Management, enabling partners and developers to integrate movie showtimes, theatre listings, ticketing, and loyalty reward capabilities into applications. Regal was acquired by Cineworld Group in 2018 and continues to operate under the Regal brand.
examples:
- key_count: 2
  name: Regal Cinema List Movies Example
  slug: regal-cinema-list-movies-example
- key_count: 2
  name: Regal Cinema List Showtimes Example
  slug: regal-cinema-list-showtimes-example
finops:
- has_sources: true
  method: generated
  name: Regal Entertainment Group Finops
  primary_unit: ''
  service_category: Entertainment
  slug: regal-entertainment-group-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regal-entertainment-group.png
json_schemas:
- name: Movie
  property_count: 12
  slug: regal-movie
- name: Showtime
  property_count: 8
  slug: regal-showtime
json_structures:
- name: Regal Movie Structure
  property_count: 0
  slug: regal-movie-structure
- name: Regal Showtime Structure
  property_count: 0
  slug: regal-showtime-structure
jsonld:
- class_count: 35
  name: Regal Entertainment Group Context
  property_count: 0
  slug: regal-entertainment-group-context
layout: provider
modified: '2026-05-19'
name: Regal Entertainment Group
nav: Providers
network: true
overview: 'Regal Entertainment Group publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including regal-entertainment-group Loyalty API, regal-entertainment-group Movies API, regal-entertainment-group Showtimes API, and 2 more. Tagged areas include Cinema, Entertainment, Movies, Ticketing, and Loyalty.


  The Regal Entertainment Group catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Regal Entertainment Group''s developer surface includes authentication and 12 more developer resources.'
plans:
- name: Regal Entertainment Group Plans Pricing
  plan_count: 1
  slug: regal-entertainment-group-plans-pricing
press:
- date: ''
  title: Regal Entertainment Group Ratings Placed On Credi
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/1366316
- date: ''
  title: Entertainment Goes Mobile with Regal App - RMN Digital
  url: https://www.rmndigital.com/entertainment-goes-mobile-with-regal-app/
- date: ''
  title: COMPANY NEWS; REGAL, A MOVIE THEATER CHAIN, PLANS ...
  url: https://www.nytimes.com/2002/04/23/business/company-news-regal-a-movie-theater-chain-plans-a-public-offering.html
- date: ''
  title: Regal Cinemas Partners with Diet Coke to Offer ...
  url: https://www.prnewswire.com/news-releases/regal-cinemas-partners-with-diet-coke-to-offer-moviegoers-a-chance-to-meet-global-superstar-taylor-swift-during-her-upcoming-tour-279342882.html
- date: ''
  title: News
  url: https://www.motionpictures.org/news/
random_paper: 16
rate_limits:
- limit_count: 1
  name: Regal Entertainment Group Rate Limits
  slug: regal-entertainment-group-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Regal Entertainment Group — regal cinema rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: regal-cinema-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Regal Entertainment Group — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: regal-entertainment-group-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.03
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 60.6
    developer_ergonomics: 30.2
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/regal-entertainment-group/regal-entertainment-group-2026-10-11T192832.png
security:
- kind: authentication
  name: Regal Entertainment Group Authentication
  slug: regal-entertainment-group-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Regal Entertainment Group Domain Security
  slug: regal-entertainment-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: regal-entertainment-group
tags:
- Cinema
- Entertainment
- Movies
- Ticketing
- Loyalty
- Theatre
- Fortune 500
website: https://www.regmovies.com
---
