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
  url: https://in.bookmyshow.com
- group: operate
  title: ''
  type: Support
  url: https://support.bookmyshow.com/support/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://in.bookmyshow.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://in.bookmyshow.com/privacy
- group: agent
  href: https://artifacts.apis.io/book-my-show/llms/book-my-show-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/book-my-show-llms.txt
- group: auth
  href: https://artifacts.apis.io/book-my-show/security/book-my-show-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/book-my-show-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/book-my-show/terms/book-my-show-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/book-my-show-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/book-my-show/data-license/book-my-show-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/book-my-show-data-license.yml
created: '2026-07-17'
description: BookMyShow (Bigtree Entertainment Pvt. Ltd.) is India's premier online entertainment ticketing platform, serving as a centralized hub for discovering and booking movies, live music festivals, comedy, theatre, sports, activities, and Video-on-Demand (VOD) streaming. For enterprise partners and event organizers it also provides venue management software, box-office point-of-sale solutions, corporate vouchers, gift cards, and end-to-end event production capabilities. Added to the API Evangelist network as a portfolio company of Accel; enriched by the enrichment pipeline. No public developer API or portal was found, but BookMyShow publishes an agent-facing llms.txt describing its consumer inventory hubs and B2B services.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/book-my-show.png
layout: provider
modified: '2026-07-18'
name: Book My Show
nav: Providers
network: true
overview: 'Book My Show is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Entertainment, Ticketing, and Movies.


  Book My Show''s developer surface includes support and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/book-my-show/book-my-show-2026-07-25T203606.png
security:
- kind: domain-security
  name: Book My Show Domain Security
  slug: book-my-show-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: book-my-show
tags:
- Company
- Consumer
- Entertainment
- Ticketing
- Movies
- Live Events
- India
website: https://in.bookmyshow.com
---
