---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Placer Agentic Access
  operation_count: 33
  slug: placer-agentic-access
  summary_line: 33 operations · 28 acting
api_count: 1
apis:
- baseURL: https://papi.placer.ai
  baseurl_source: declared
  description: The Account Info API from Placer — 1 operation(s) for account info.
  name: Placer Account Info API
  phrasing_intents:
  - id: getV1AccountsKeysUsageStatus
    intent: Check my API key's usage and quota
    question: How much of my API key's quota have I used?
  phrasing_ops: 1
  slug: placer-account-info-api
- baseURL: https://papi.placer.ai
  baseurl_source: declared
  description: The Loyalty Reports API from Placer — 1 operation(s) for loyalty reports.
  name: Placer Loyalty Reports API
  phrasing_intents:
  - id: postV1ReportsLoyaltyVisitsFrequency
    intent: Report visit frequency to a POI
    question: How often do visitors come back to a location?
  phrasing_ops: 1
  slug: placer-loyalty-reports-api
- baseURL: https://papi.placer.ai
  baseurl_source: declared
  description: The Manage POIs API from Placer — 6 operation(s) for manage pois.
  name: Placer Manage POIs API
  phrasing_intents:
  - id: deleteV1PoiCustomPoiById
    intent: Delete a custom POI
    question: How do I delete a custom POI I no longer need?
  - id: getV1PoiCustomPoiById
    intent: Get a custom POI
    question: How do I look up a custom POI by its API ID?
  - id: putV1PoiCustomPoiById
    intent: Update a custom POI
    question: Can I change the name or address of a POI I own?
  - id: deleteV1PoiTags
    intent: Remove POIs from an existing tag
    question: How do I detach POIs from a tag without deleting the tag?
  - id: postV1PoiTags
    intent: Create a new tag
    question: How do I create a tag to organize my POIs?
  - id: putV1PoiTags
    intent: Add POIs to an existing tag
    question: How do I attach several POIs to a tag that already exists?
  - id: getV1Poi
    intent: Search POIs in an area
    question: How do I find POIs within a radius of a location?
  - id: getV1PoiByIdEntities
    intent: List sub-entities of a chain, complex or tag
    question: How do I see all the venues inside a chain or complex?
  phrasing_ops: 10
  slug: placer-manage-pois-api
- baseURL: https://papi.placer.ai
  baseurl_source: declared
  description: The Ranking Reports API from Placer — 4 operation(s) for ranking reports.
  name: Placer Ranking Reports API
  phrasing_intents:
  - id: postV1ReportsRankingIndexCloselyRanked
    intent: Rank a property relative to its peers
    question: How do I get a ranked list of properties near a venue in the same chain?
  - id: postV1ReportsRankingIndexTopRanking
    intent: Get the top-ranked properties
    question: How do I get the top-ranked properties within a chain?
  - id: postV1ReportsRankingOverview
    intent: Compare a property's ranking to its peers
    question: How does one venue rank against others in its chain or category?
  - id: postV1ReportsRankingOverviewMulti
    intent: Compare several properties' rankings at once
    question: How do multiple venues rank against each other in their category?
  phrasing_ops: 4
  slug: placer-ranking-reports-api
- baseURL: https://papi.placer.ai
  baseurl_source: declared
  description: The Retail Sales Reports API from Placer — 5 operation(s) for retail sales reports.
  name: Placer Retail Sales Reports API
  phrasing_intents:
  - id: postV1ReportsRetailSalesAvgTicketSizeTrends
    intent: Compare a venue's average ticket size to its category
    question: How big is the average transaction at my venue compared with the category average?
  - id: postV1ReportsRetailSalesDays
    intent: Compare weekday vs weekend sales
    question: Which days of the week bring in the most sales for my venue?
  - id: postV1ReportsRetailSalesOverview
    intent: Get a venue's retail sales overview
    question: What were my total sales and transactions for a date range?
  - id: postV1ReportsRetailSalesSalesTrends
    intent: Track a venue's sales over time
    question: How are my venue's sales trending over time?
  - id: postV1ReportsRetailSalesTransactionTrends
    intent: Track a venue's transactions over time
    question: How are my venue's transaction counts trending over time?
  phrasing_ops: 5
  slug: placer-retail-sales-reports-api
- baseURL: https://papi.placer.ai
  baseurl_source: declared
  description: The Trade Area Reports API from Placer — 3 operation(s) for trade area reports.
  name: Placer Trade Area Reports API
  phrasing_intents:
  - id: postV1ReportsTradeAreaDemographics
    intent: Get demographics for a trade area
    question: What is the population living in a trade area defined by drive time?
  - id: postV1ReportsTradeAreaDriveTime
    intent: Get a trade area polygon by drive time
    question: How far can customers drive to a location in a given number of minutes?
  - id: postV1ReportsTrueTradeArea
    intent: Get a trade area from traffic volume
    question: What does a true trade area look like based on traffic volume?
  phrasing_ops: 3
  slug: placer-trade-area-reports-api
- baseURL: https://papi.placer.ai
  baseurl_source: declared
  description: The Visitor Journey Reports API from Placer — 2 operation(s) for visitor journey reports.
  name: Placer Visitor Journey Reports API
  phrasing_intents:
  - id: postV1ReportsFavoritesChains
    intent: Find chains other visitors visited
    question: Which chains do visitors to my location also visit?
  - id: postV1ReportsFavoritesPlaces
    intent: Find favorite places visitors visited
    question: What other places do visitors to my location also visit?
  phrasing_ops: 2
  slug: placer-visitor-journey-reports-api
- baseURL: https://papi.placer.ai
  baseurl_source: declared
  description: The Visits Reports API from Placer — 7 operation(s) for visits reports.
  name: Placer Visits Reports API
  phrasing_intents:
  - id: postV1ReportsVisitMetrics
    intent: Summarize visits across entities
    question: How many visitors and visits did a list of properties get over a date range?
  - id: postV1ReportsVisitMetricsCbgs
    intent: Report visits by census block group
    question: Which census block groups send the most visitors to my properties?
  - id: postV1ReportsVisitMetricsDays
    intent: Break visits down by day of the week
    question: Which day of the week gets the most foot traffic to a venue?
  - id: postV1ReportsVisitMetricsDwellTime
    intent: Break visits down by dwell time
    question: How long do visitors stay at a venue on average?
  - id: postV1ReportsVisitMetricsHours
    intent: Break visits down by hour of the day
    question: What hours of the day does foot traffic peak for a venue?
  - id: postV1ReportsVisitTrends
    intent: Report visit trends over time
    question: How have visit numbers trended for a list of properties over time?
  - id: postV1ReportsVisitTrendsSingle
    intent: Get visit trends for one property
    question: How many visitors did one location get each day last month?
  phrasing_ops: 7
  slug: placer-visits-reports-api
artifact_total: 26
collections:
- collection_type: open
  name: papi Account Info API
  slug: open-placer-account-info-api
- collection_type: open
  name: papi Account Info Loyalty Reports API
  slug: open-placer-loyalty-reports-api
- collection_type: open
  name: papi Account Info Manage POIs API
  slug: open-placer-manage-pois-api
- collection_type: open
  name: papi Account Info Ranking Reports API
  slug: open-placer-ranking-reports-api
- collection_type: open
  name: papi Account Info Retail Sales Reports API
  slug: open-placer-retail-sales-reports-api
- collection_type: open
  name: papi Account Info Trade Area Reports API
  slug: open-placer-trade-area-reports-api
- collection_type: open
  name: papi Account Info Visitor Journey Reports API
  slug: open-placer-visitor-journey-reports-api
- collection_type: open
  name: papi Account Info Visits Reports API
  slug: open-placer-visits-reports-api
common:
- group: other
  href: https://artifacts.apis.io/placer/capabilities/placer-capability-edges.yml
  title: Placer Business Capability Map
  type: CapabilityMap
  url: capabilities/placer-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/placer/plans/placer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/placer-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.placer.ai/anchor/articles/rss.xml
- group: company
  title: ''
  type: Website
  url: https://placer.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.placer.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.placer.ai/docs/welcome-to-placers-feeds
- group: docs
  title: ''
  type: APIReference
  url: https://docs.placer.ai/reference/welcome-to-papi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.placer.ai/reference/getting-started
- group: auth
  href: https://artifacts.apis.io/placer/authentication/placer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/placer-authentication.yml
- group: docs
  href: https://artifacts.apis.io/placer/openapi/_original/placer-papi-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/placer-papi-openapi.json
- group: other
  href: https://artifacts.apis.io/placer/overlays/placer-papi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/placer-papi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/placer/errors/placer-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/placer-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/placer/rate-limits/placer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/placer-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/placer/conventions/placer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/placer-conventions.yml
- group: design
  href: https://artifacts.apis.io/placer/lifecycle/placer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/placer-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.placer.ai/reference/versioning
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.placer.ai/changelog
- group: design
  href: https://artifacts.apis.io/placer/conformance/placer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/placer-conformance.yml
- group: design
  href: https://artifacts.apis.io/placer/data-model/placer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/placer-data-model.yml
- group: agent
  href: https://artifacts.apis.io/placer/mcp/placer-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/placer-mcp.yml
- group: agent
  href: https://artifacts.apis.io/placer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/placer/agentic-access/placer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/placer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/placer/security/placer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/placer-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/placer/llms/placer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/placer-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://analytics.placer.ai/my-zone/my-requests/support-requests
- group: start
  title: ''
  type: Login
  url: https://analytics.placer.ai
- group: company
  title: ''
  type: Blog
  url: https://www.placer.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.placer.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.placer.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.placer.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/placer/terms/placer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/placer-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/placer/deprecation/placer-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/placer-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/placer/eligibility/placer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/placer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/placer/data-license/placer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/placer-data-license.yml
created: '2026-07-17'
description: Placer.ai is a location analytics and foot-traffic intelligence platform that measures visits, trade areas, demographics, and consumer behavior for physical points of interest across retail, CPG, commercial real estate, hospitality, and the public sector. Its public developer surface, the Placer API (PAPI, base https://papi.placer.ai), lets developers and data analysts extract Placer's location analytics programmatically to enrich, filter, or combine it with other data sources for custom dashboards, internal reporting, and competitive analysis. The v1 REST API covers entity/POI search, custom POI and tag management, and a suite of report endpoints spanning visit metrics and trends, trade area (true trade area, drive-time, demographics), ranking, loyalty, and retail sales. Authentication is a static API key sent in the x-api-key header.
finops:
- has_sources: true
  method: derived
  name: Placer Finops
  primary_unit: ''
  service_category: ''
  slug: placer-finops
  template: true
image: https://files.readme.io/338fd63-small-Placer_logo_ai_308px2x.png
layout: provider
modified: '2026-10-06'
name: Placer
nav: Providers
network: true
overview: 'Placer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account Info API, Loyalty Reports API, Manage POIs API, and 5 more. Tagged areas include Company, Location Analytics, Foot Traffic, Geospatial, and Retail Analytics.


  The Placer catalog on APIs.io includes 1 Spectral governance ruleset.


  Placer''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 27 more developer resources.'
plans:
- name: Placer Plans Pricing
  plan_count: 1
  slug: placer-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 7
  name: Placer Rate Limits
  slug: placer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Placer API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 5
  slug: placer-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.16
  coverage:
    artifact_dirs: 36
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 56.6
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/placer/placer-2026-08-17T081250.png
security:
- kind: authentication
  name: Placer Authentication
  slug: placer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Placer Domain Security
  slug: placer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create and manage custom POIs and tags
  slug: placer-manage-custom-pois
  url: https://artifacts.apis.io/placer/skills/placer-manage-custom-pois.md
- name: Analyze the trade area of a place
  slug: placer-trade-area
  url: https://artifacts.apis.io/placer/skills/placer-trade-area.md
- name: Pull visit metrics for a place
  slug: placer-visit-metrics
  url: https://artifacts.apis.io/placer/skills/placer-visit-metrics.md
slug: placer
tags:
- Company
- Location Analytics
- Foot Traffic
- Geospatial
- Retail Analytics
- Real Estate
- Consumer Insights
- Data
website: https://placer.ai
---
