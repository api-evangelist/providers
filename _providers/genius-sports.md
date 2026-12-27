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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 0
  name: Genius Sports Agentic Access
  operation_count: 227
  slug: genius-sports-agentic-access
  summary_line: 227 operations · 62 acting
api_count: 3
apis:
- description: Query information regarding matches, players, statistics etc. both past and future. Covers basketball, 3x3, football (soccer), volleyball, American football, and ice hockey.
  name: Genius Sports REST API
  slug: rest-api
- description: Delivers event-by-event data and aggregated statistics for matches in progress, supporting live consumption of sporting event data.
  name: Genius Sports Streaming API
  slug: streaming-api
- description: Enables publishing of real-time event data from sporting events into the Genius Sports warehouse and statistics engine.
  name: Genius Sports Publish API
  slug: publish-api
- description: Live venue data delivered for TV production and consumers covering basketball, football (soccer), and volleyball.
  name: Genius Sports LiveStats In-Arena Feed
  slug: livestats-in-arena-feed
- description: Retrieves matches and options from the Genius Sports licensing server.
  name: Genius Sports Licensing API
  slug: licensing-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Competitions API from Genius Sports — 2 operation(s) for competitions.
  name: Genius Sports Competitions API
  slug: genius-sports-competitions-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Competitors API from Genius Sports — 21 operation(s) for competitors.
  name: Genius Sports Competitors API
  slug: genius-sports-competitors-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: Groups the operations related to competitors of type Double partnership. When creating a double partnership the competitors must be of the same sport, and the sport should allow creation of double par
  name: Genius Sports competitors/doubles API
  slug: genius-sports-competitors-doubles-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: Groups the operations related to competitors of type Horse
  name: Genius Sports competitors/horses API
  slug: genius-sports-competitors-horses-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: Groups the operations related to competitors of type Player
  name: Genius Sports Competitors/players API
  slug: genius-sports-competitors-players-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: Groups the operations related to to-be-determined competitors.
  name: Genius Sports Competitors/tbds API
  slug: genius-sports-competitors-tbds-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: Groups the operations related to competitors of type Team
  name: Genius Sports Competitors/teams API
  slug: genius-sports-competitors-teams-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Contracts API from Genius Sports — 10 operation(s) for contracts.
  name: Genius Sports Contracts API
  slug: genius-sports-contracts-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Fixtures API from Genius Sports — 7 operation(s) for fixtures.
  name: Genius Sports Fixtures API
  slug: genius-sports-fixtures-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Groups API from Genius Sports — 2 operation(s) for groups.
  name: Genius Sports Groups API
  slug: genius-sports-groups-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Ingestion API from Genius Sports — 12 operation(s) for ingestion.
  name: Genius Sports Ingestion API
  slug: genius-sports-ingestion-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Localities API from Genius Sports — 2 operation(s) for localities.
  name: Genius Sports Localities API
  slug: genius-sports-localities-api
- baseURL: https://api.wh.geniussports.com
  baseurl_source: contract
  description: Match data and broadcasts
  name: Genius Sports Matches API
  slug: genius-sports-matches-api
- baseURL: https://api.wh.geniussports.com
  baseurl_source: contract
  description: Leagues, competitions, clubs, teams
  name: Genius Sports Organization API
  slug: genius-sports-organization-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Organizations API from Genius Sports — 2 operation(s) for organizations.
  name: Genius Sports Organizations API
  slug: genius-sports-organizations-api
- baseURL: https://matching.api.geniussports.com/v2
  baseurl_source: contract
  description: The Pending requests API from Genius Sports — 1 operation(s) for pending requests.
  name: Genius Sports Pending requests API
  slug: genius-sports-pending-requests-api
- baseURL: https://api.wh.geniussports.com
  baseurl_source: contract
  description: Players, officials, staff
  name: Genius Sports People API
  slug: genius-sports-people-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Persons API from Genius Sports — 5 operation(s) for persons.
  name: Genius Sports Persons API
  slug: genius-sports-persons-api
- baseURL: https://matching.api.geniussports.com/v2
  baseurl_source: contract
  description: The results from the this kind of matching are always probabilistic. However we consider matches that have above 90% match score as viable results.
  name: Genius Sports Probabilistic matching API
  slug: genius-sports-probabilistic-matching-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Rounds API from Genius Sports — 5 operation(s) for rounds.
  name: Genius Sports Rounds API
  slug: genius-sports-rounds-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Seasons API from Genius Sports — 4 operation(s) for seasons.
  name: Genius Sports Seasons API
  slug: genius-sports-seasons-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Sourcerequests API from Genius Sports — 1 operation(s) for sourcerequests.
  name: Genius Sports Sourcerequests API
  slug: genius-sports-sourcerequests-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Sports API from Genius Sports — 2 operation(s) for sports.
  name: Genius Sports API
  slug: genius-sports-sports-api
- baseURL: https://api.wh.geniussports.com
  baseurl_source: contract
  description: Competition standings
  name: Genius Sports Standings API
  slug: genius-sports-standings-api
- baseURL: https://api.wh.geniussports.com
  baseurl_source: contract
  description: Team and player statistics
  name: Genius Sports Statistics API
  slug: genius-sports-statistics-api
- baseURL: https://fixtures.api.geniussports.com/v2
  baseurl_source: declared
  description: The Venues API from Genius Sports — 3 operation(s) for venues.
  name: Genius Sports Venues API
  slug: genius-sports-venues-api
artifact_total: 67
collections:
- collection_type: open
  name: Fixtures-v2 Competitions API
  slug: open-genius-sports-competitions-api
- collection_type: open
  name: Fixtures-v2 Competitions Competitors API
  slug: open-genius-sports-competitors-api
- collection_type: open
  name: Fixtures-v2 Competitions competitors/doubles API
  slug: open-genius-sports-competitors-doubles-api
- collection_type: open
  name: Fixtures-v2 Competitions competitors/horses API
  slug: open-genius-sports-competitors-horses-api
- collection_type: open
  name: Fixtures-v2 Competitions competitors/players API
  slug: open-genius-sports-competitors-players-api
- collection_type: open
  name: Fixtures-v2 Competitions competitors/tbds API
  slug: open-genius-sports-competitors-tbds-api
- collection_type: open
  name: Fixtures-v2 Competitions competitors/teams API
  slug: open-genius-sports-competitors-teams-api
- collection_type: open
  name: Fixtures-v2 Competitions Contracts API
  slug: open-genius-sports-contracts-api
- collection_type: open
  name: v2 Competitions Fixtures API
  slug: open-genius-sports-fixtures-api
- collection_type: open
  name: Fixtures-v2
  slug: open-genius-sports-fixtures-v2
- collection_type: open
  name: Fixtures-v2 Competitions Groups API
  slug: open-genius-sports-groups-api
- collection_type: open
  name: Fixtures-v2 Competitions Ingestion API
  slug: open-genius-sports-ingestion-api
- collection_type: open
  name: Fixtures-v2 Competitions Localities API
  slug: open-genius-sports-localities-api
- collection_type: open
  name: Fixtures-v2 Competitions Matches API
  slug: open-genius-sports-matches-api
- collection_type: open
  name: fixtures-matching-v2
  slug: open-genius-sports-matching-v2
- collection_type: open
  name: Fixtures-v2 Competitions Organization API
  slug: open-genius-sports-organization-api
- collection_type: open
  name: Fixtures-v2 Competitions Organizations API
  slug: open-genius-sports-organizations-api
- collection_type: open
  name: Fixtures-v2 Competitions Pending requests API
  slug: open-genius-sports-pending-requests-api
- collection_type: open
  name: Fixtures-v2 Competitions People API
  slug: open-genius-sports-people-api
- collection_type: open
  name: Fixtures-v2 Competitions Persons API
  slug: open-genius-sports-persons-api
- collection_type: open
  name: Fixtures-v2 Competitions Probabilistic matching API
  slug: open-genius-sports-probabilistic-matching-api
- collection_type: open
  name: Fixtures-v2 Competitions Rounds API
  slug: open-genius-sports-rounds-api
- collection_type: open
  name: Fixtures-v2 Competitions Seasons API
  slug: open-genius-sports-seasons-api
- collection_type: open
  name: Fixtures-v2 Competitions Sourcerequests API
  slug: open-genius-sports-sourcerequests-api
- collection_type: open
  name: Fixtures-v2 Competitions Sports API
  slug: open-genius-sports-sports-api
- collection_type: open
  name: Fixtures-v2 Competitions Standings API
  slug: open-genius-sports-standings-api
- collection_type: open
  name: Fixtures-v2 Competitions Statistics API
  slug: open-genius-sports-statistics-api
- collection_type: open
  name: Fixtures-v2 Competitions Venues API
  slug: open-genius-sports-venues-api
- collection_type: open
  name: Genius Sports Data Warehouse REST API
  slug: open-genius-sports
common:
- group: other
  href: https://artifacts.apis.io/genius-sports/capabilities/genius-sports-capability-edges.yml
  title: Genius Sports Business Capability Map
  type: CapabilityMap
  url: capabilities/genius-sports-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/genius-sports/plans/genius-sports-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genius-sports-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/genius-sports/rate-limits/genius-sports-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/genius-sports-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/genius-sports/finops/genius-sports-finops.yml
  title: ''
  type: FinOps
  url: finops/genius-sports-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.geniussports.com/newsroom/
- group: agent
  href: https://artifacts.apis.io/genius-sports/agentic-access/genius-sports-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genius-sports-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/genius-sports/security/genius-sports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genius-sports-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/genius-sports/authentication/genius-sports-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genius-sports-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/geniussportsgroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/geniussports
- group: company
  title: ''
  type: Website
  url: https://geniussports.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.geniussports.com/
created: '2025-03-01'
description: Genius Sports provides APIs to query information regarding matches, players, statistics etc. both past and future across multiple sports including basketball, football (soccer), volleyball, American football, and ice hockey.
finops:
- has_sources: false
  method: generated
  name: Genius Sports Finops
  primary_unit: request
  service_category: API
  slug: genius-sports-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/genius-sports.png
layout: provider
modified: '2026-10-06'
name: Genius Sports
nav: Providers
network: true
overview: 'Genius Sports publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Competitions API, Competitors API, competitors/doubles API, and 28 more. Tagged areas include Sports, Statistics, Live Data, and Fixtures.


  The Genius Sports catalog on APIs.io includes 1 Spectral governance ruleset.


  Genius Sports'' developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Genius Sports Plans Pricing
  plan_count: 3
  slug: genius-sports-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Genius Sports Rate Limits
  slug: genius-sports-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Genius Sports API Rules
  rule_count: 61
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 11
  slug: genius-sports-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 28.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.5
    developer_ergonomics: 23.3
    discoverability: 53.6
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/genius-sports/genius-sports-2026-06-20T181734.png
security:
- kind: authentication
  name: Genius Sports Authentication
  slug: genius-sports-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Genius Sports Domain Security
  slug: genius-sports-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: genius-sports
tags:
- Sports
- Statistics
- Live Data
- Fixtures
website: https://geniussports.com/
---
