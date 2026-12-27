---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CarGurus Agentic Access
  operation_count: 6
  slug: cargurus-dealer-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://www.cargurus.com/Cars/api/1.0
  baseurl_source: declared
  conformant_ops: 1
  description: Open API for building new/used listing search widgets.
  name: CarGurus Car Selector API
  slug: cargurus-dealer-car-selector-api
- baseURL: https://www.cargurus.com/Cars/api/1.0
  baseurl_source: declared
  description: Retrieve sales reviews for a specific dealer.
  name: CarGurus Dealer Reviews API
  slug: cargurus-dealer-dealer-reviews-api
- baseURL: https://www.cargurus.com/Cars/api/1.0
  baseurl_source: declared
  description: Retrieve dealer inventory performance statistics.
  name: CarGurus Dealer Stats API
  slug: cargurus-dealer-dealer-stats-api
- baseURL: https://www.cargurus.com/Cars/api/1.0
  baseurl_source: declared
  description: Retrieve CarGurus Instant Market Value and deal rating for cars.
  name: CarGurus Instant Market Value API
  slug: cargurus-dealer-instant-market-value-api
- description: Retrieves daily performance statistics for dealer inventory including search result page views, vehicle detail page clicks, and lead generation metrics across email, phone, chat, and SMS channels.
  name: CarGurus Dealer Stats API
  slug: dealer-stats-api
- description: Returns vehicle market valuations and deal ratings (Great Price, Good Price, Fair Price, etc.) based on VIN, make, model, trim, mileage, and location data, enabling real-time price comparison and mark
  name: CarGurus Instant Market Value API
  slug: instant-market-value-api
- description: Provides access to consumer dealer reviews including ratings, review text, author information, timestamps, and dealer management responses, supporting reputation management and review display integrat
  name: CarGurus Dealer Reviews API
  slug: dealer-reviews-api
- description: Enables dealers to send SMS and MMS messages to consumers, supporting text and media content up to 1600 characters and 10 media attachments for direct dealer-to-consumer communication through the CarG
  name: CarGurus Dealer SMS API
  slug: dealer-sms-api
- description: Provides vehicle make and model lookup capabilities and generates search result URLs for new and used vehicle listings, supporting affiliate and partner integration for vehicle shopping search experie
  name: CarGurus Car Selector API
  slug: car-selector-api
- description: Generates targeted landing page URLs for Search Engine Marketing ad campaigns, enabling partners to create deep-linked pages pointing to relevant vehicle search results on CarGurus.
  name: CarGurus SEM Ad Landing Page URL Generator API
  slug: sem-ad-url-generator-api
- description: Supplies filter values used for constructing SEM campaigns and search configurations on the CarGurus platform, supporting dynamic ad targeting and search filter integration.
  name: CarGurus SEM Filter Values API
  slug: sem-filter-values-api
- description: Provides vehicle body type classification and translation data, mapping CarGurus body type identifiers to human-readable labels for use in vehicle search and filtering interfaces.
  name: CarGurus Body Type Groups API
  slug: body-type-groups-api
artifact_total: 19
collections:
- collection_type: open
  name: CarGurus Developer APIs Car Selector API
  slug: open-cargurus-dealer-car-selector-api
- collection_type: open
  name: CarGurus Developer APIs Car Selector Dealer Stats API
  slug: open-cargurus-dealer-dealer-stats-api
- collection_type: open
  name: CarGurus Developer APIs Car Selector Instant Market Value API
  slug: open-cargurus-dealer-instant-market-value-api
common:
- group: agent
  href: https://artifacts.apis.io/cargurus-dealer/agentic-access/cargurus-dealer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cargurus-dealer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cargurus-dealer/security/cargurus-dealer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cargurus-dealer-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cargurus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cargurus
- group: company
  title: ''
  type: Website
  url: https://www.cargurus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cargurus.com/Cars/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cargurus.com/Cars/developers/docs/CarSelector.html
- group: start
  title: ''
  type: SignUp
  url: https://dealers.cargurus.com/
- group: commercial
  href: https://artifacts.apis.io/cargurus-dealer/plans/cargurus-dealer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cargurus-dealer-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://dealers.cargurus.com/drc
- group: company
  title: ''
  type: Blog
  url: https://cargurus.dev/
created: '2026-07-10'
description: CarGurus is an automotive shopping and dealer marketing platform that connects car shoppers with franchise and independent dealers through data-driven listings, its Instant Market Value (IMV) deal ratings, and dealer reviews. For developers and partners, CarGurus publishes a small set of documented HTTP APIs under /Cars/api/ - an open Car Selector API for building new/used search widgets, and partner/dealer-gated APIs for Instant Market Value, dealer reviews, and dealer performance statistics (leads, VDPs, SRPs, impressions). Dealer inventory itself is ingested through inventory feeds (feed providers / IMT), not a documented public pull API, and leads are delivered to dealer CRMs rather than exposed as a public REST endpoint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cargurus-dealer.png
layout: provider
modified: '2026-07-10'
name: CarGurus
nav: Providers
network: true
overview: 'CarGurus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Car Selector API, Dealer Reviews API, Dealer Stats API, and 9 more. Tagged areas include Automotive, Marketplace, Car Listings, Dealers, and Vehicle Pricing.


  The CarGurus catalog on APIs.io includes 1 Spectral governance ruleset.


  CarGurus'' developer surface includes documentation, signup flow, engineering blog, and 8 more developer resources.'
plans:
- name: CarGurus Plans Pricing
  plan_count: 3
  slug: cargurus-dealer-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: CarGurus API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: cargurus-dealer-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.43
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 48.3
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cargurus-dealer/cargurus-dealer-2026-07-25T204615.png
security:
- kind: domain-security
  name: CarGurus Domain Security
  slug: cargurus-dealer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cargurus-dealer
tags:
- Automotive
- Marketplace
- Car Listings
- Dealers
- Vehicle Pricing
- Reviews
- Inventory
website: https://www.cargurus.com
---
