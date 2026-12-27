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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ThemeParks.wiki Agentic Access
  operation_count: 6
  slug: themeparks-wiki-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.themeparks.wiki/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Theme park resort destinations
  name: ThemeParks.wiki Destinations API
  slug: themeparks-wiki-destinations-api
- baseURL: https://api.themeparks.wiki/v1
  baseurl_source: declared
  conformant_ops: 4
  description: Park entities including rides, shows, restaurants, and parks
  name: ThemeParks.wiki Entities API
  slug: themeparks-wiki-entities-api
- baseURL: https://dev.themeparks.wiki
  baseurl_source: declared
  description: The Entity API from ThemeParks.wiki, for entity.
  name: ThemeParks.wiki Entity API
  slug: themeparks-wiki-entity-api
- baseURL: https://dev.themeparks.wiki
  baseurl_source: declared
  description: The Me API from ThemeParks.wiki, for me.
  name: ThemeParks.wiki Me API
  slug: themeparks-wiki-me-api
- baseURL: https://dev.themeparks.wiki
  baseurl_source: declared
  description: The Search API from ThemeParks.wiki, for search.
  name: ThemeParks.wiki Search API
  slug: themeparks-wiki-search-api
artifact_total: 73
collections:
- collection_type: open
  name: ThemeParks.wiki Destinations API
  slug: open-themeparks-wiki-destinations-api
- collection_type: open
  name: ThemeParks.wiki Destinations Entities API
  slug: open-themeparks-wiki-entities-api
- collection_type: open
  name: ThemeParks.wiki API
  slug: open-themeparks-wiki
common:
- group: design
  href: https://artifacts.apis.io/themeparks-wiki/rules/themeparks-wiki-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/themeparks-wiki-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/themeparks-wiki/rules/themeparks-wiki-rules.yml
  title: ''
  type: Spectral
  url: rules/themeparks-wiki-rules.yml
- group: design
  href: https://artifacts.apis.io/themeparks-wiki/rules/themeparks-wiki-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/themeparks-wiki-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/themeparks-wiki/data-model/themeparks-wiki-data-model.yml
  title: ''
  type: DataModel
  url: data-model/themeparks-wiki-data-model.yml
- group: design
  href: https://artifacts.apis.io/themeparks-wiki/errors/themeparks-wiki-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/themeparks-wiki-problem-types.yml
- group: design
  href: https://artifacts.apis.io/themeparks-wiki/conformance/themeparks-wiki-conformance.yml
  title: ''
  type: Conformance
  url: conformance/themeparks-wiki-conformance.yml
- group: agent
  href: https://artifacts.apis.io/themeparks-wiki/llms/themeparks-wiki-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/themeparks-wiki-llms.txt
- group: agent
  href: https://artifacts.apis.io/themeparks-wiki/mcp/themeparks-wiki-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/themeparks-wiki-mcp.yml
- group: agent
  href: https://artifacts.apis.io/themeparks-wiki/well-known/themeparks-wiki-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/themeparks-wiki-well-known.yml
- group: other
  href: https://artifacts.apis.io/themeparks-wiki/hosts/themeparks-wiki-hosts.yml
  title: ''
  type: Hosts
  url: hosts/themeparks-wiki-hosts.yml
- group: build
  href: https://artifacts.apis.io/themeparks-wiki/integrations/themeparks-wiki-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/themeparks-wiki-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/themeparks-wiki/vendors/themeparks-wiki-vendors.yml
  title: ''
  type: Vendors
  url: vendors/themeparks-wiki-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.themeparks.wiki/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.themeparks.wiki
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.themeparks.wiki/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.themeparks.wiki/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.themeparks.wiki/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.themeparks.wiki/docs/v1
- group: auth
  href: https://artifacts.apis.io/themeparks-wiki/authentication/themeparks-wiki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/themeparks-wiki-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/themeparks-wiki/plans/themeparks-wiki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/themeparks-wiki-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/themeparks-wiki/rate-limits/themeparks-wiki-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/themeparks-wiki-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/themeparks-wiki/finops/themeparks-wiki-finops.yml
  title: ''
  type: FinOps
  url: finops/themeparks-wiki-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.themeparks.wiki/engineering
- group: company
  title: ''
  type: BlogRSS
  url: https://www.themeparks.wiki/engineering/rss.xml
- group: agent
  href: https://artifacts.apis.io/themeparks-wiki/agentic-access/themeparks-wiki-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/themeparks-wiki-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/themeparks-wiki/security/themeparks-wiki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/themeparks-wiki-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://themeparks.wiki/
- group: docs
  title: ''
  type: Documentation
  url: https://api.themeparks.wiki/docs/v1/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThemeParks
- group: design
  href: https://artifacts.apis.io/themeparks-wiki/rules/themeparks-wiki-spectral-rules.yml
  title: ThemeParks.wiki Spectral Rules
  type: SpectralRules
  url: rules/themeparks-wiki-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/themeparks-wiki/vocabulary/themeparks-wiki-vocabulary.yml
  title: ThemeParks.wiki Vocabulary
  type: Vocabulary
  url: vocabulary/themeparks-wiki-vocabulary.yml
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://themeparks.wiki/llms.txt
created: '2025-02-24'
description: An ever-growing database of real-time data for the world's best theme parks, including wait times, schedules, and park information.
examples:
- key_count: 4
  name: ThemeParks.wiki Children Response Example
  slug: themeparks-wiki-children-response-example
- key_count: 5
  name: ThemeParks.wiki Destination Example
  slug: themeparks-wiki-destination-example
- key_count: 1
  name: ThemeParks.wiki Destinations Response Example
  slug: themeparks-wiki-destinations-response-example
- key_count: 6
  name: ThemeParks.wiki Entity Example
  slug: themeparks-wiki-entity-example
- key_count: 4
  name: ThemeParks.wiki Live Data Response Example
  slug: themeparks-wiki-live-data-response-example
- key_count: 7
  name: ThemeParks.wiki Live Entity Data Example
  slug: themeparks-wiki-live-entity-data-example
- key_count: 2
  name: ThemeParks.wiki Location Example
  slug: themeparks-wiki-location-example
- key_count: 2
  name: ThemeParks.wiki Park Example
  slug: themeparks-wiki-park-example
- key_count: 1
  name: ThemeParks.wiki Queue Data Example
  slug: themeparks-wiki-queue-data-example
- key_count: 5
  name: ThemeParks.wiki Schedule Entry Example
  slug: themeparks-wiki-schedule-entry-example
- key_count: 4
  name: ThemeParks.wiki Schedule Response Example
  slug: themeparks-wiki-schedule-response-example
features:
- description: Live queue wait times and operational status for attractions at 75+ destinations
  name: Real-Time Wait Times
- description: Operating hours, special event schedules, and monthly calendar views for parks
  name: Park Schedules
- description: Complete listing of all supported theme park resort destinations worldwide
  name: Destination Catalog
- description: Detailed information for parks, attractions, shows, and restaurants
  name: Entity Metadata
- description: Real-time OPERATING, DOWN, CLOSED, and REFURBISHMENT status for all entities
  name: Live Operational Status
- description: Historical and future operating schedules by specific month and year
  name: Monthly Schedule Lookup
finops:
- has_sources: false
  method: generated
  name: ThemeParks.wiki Finops
  primary_unit: request
  service_category: API
  slug: themeparks-wiki-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/themeparks-wiki.png
integrations:
- description: Community integrations for theme park data displays
  name: EmulationStation/RetroPie
- description: Smart home integrations for displaying live park data on dashboards
  name: Home Assistant
- description: Media center plugin integrations for theme park information
  name: Kodi
json_schemas:
- name: ChildrenResponse
  property_count: 4
  slug: themeparks-wiki-children-response
- name: Destination
  property_count: 5
  slug: themeparks-wiki-destination
- name: DestinationsResponse
  property_count: 1
  slug: themeparks-wiki-destinations-response
- name: EntityData
  property_count: 11
  slug: themeparks-wiki-entity-data
- name: Entity
  property_count: 7
  slug: themeparks-wiki-entity
- name: HistoryCoverageDocument
  property_count: 11
  slug: themeparks-wiki-history-coverage-document
- name: HistoryDailyEnvelope
  property_count: 10
  slug: themeparks-wiki-history-daily-envelope
- name: HistoryEnvelope
  property_count: 11
  slug: themeparks-wiki-history-envelope
- name: HistoryParkCoverageDocument
  property_count: 10
  slug: themeparks-wiki-history-park-coverage-document
- name: HistoryParkDailyEnvelope
  property_count: 9
  slug: themeparks-wiki-history-park-daily-envelope
- name: LiveDataResponse
  property_count: 4
  slug: themeparks-wiki-live-data-response
- name: LiveEntityData
  property_count: 7
  slug: themeparks-wiki-live-entity-data
- name: Location
  property_count: 2
  slug: themeparks-wiki-location
- name: Park
  property_count: 2
  slug: themeparks-wiki-park
- name: QueueData
  property_count: 1
  slug: themeparks-wiki-queue-data
- name: ScheduleEntry
  property_count: 5
  slug: themeparks-wiki-schedule-entry
- name: ScheduleResponse
  property_count: 4
  slug: themeparks-wiki-schedule-response
- name: SearchResponse
  property_count: 3
  slug: themeparks-wiki-search-response
- name: V1Me
  property_count: 6
  slug: themeparks-wiki-v1-me
json_structures:
- name: ThemeParks.wiki Children Response Structure
  property_count: 4
  slug: themeparks-wiki-children-response-structure
- name: ThemeParks.wiki Destination Structure
  property_count: 5
  slug: themeparks-wiki-destination-structure
- name: ThemeParks.wiki Destinations Response Structure
  property_count: 1
  slug: themeparks-wiki-destinations-response-structure
- name: ThemeParks.wiki Entity Structure
  property_count: 7
  slug: themeparks-wiki-entity-structure
- name: ThemeParks.wiki Live Data Response Structure
  property_count: 4
  slug: themeparks-wiki-live-data-response-structure
- name: ThemeParks.wiki Live Entity Data Structure
  property_count: 7
  slug: themeparks-wiki-live-entity-data-structure
- name: ThemeParks.wiki Location Structure
  property_count: 2
  slug: themeparks-wiki-location-structure
- name: ThemeParks.wiki Park Structure
  property_count: 2
  slug: themeparks-wiki-park-structure
- name: ThemeParks.wiki Queue Data Structure
  property_count: 1
  slug: themeparks-wiki-queue-data-structure
- name: ThemeParks.wiki Schedule Entry Structure
  property_count: 5
  slug: themeparks-wiki-schedule-entry-structure
- name: ThemeParks.wiki Schedule Response Structure
  property_count: 4
  slug: themeparks-wiki-schedule-response-structure
jsonld:
- class_count: 12
  name: Themeparks Wiki Context
  property_count: 32
  slug: themeparks-wiki-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.themeparks.wiki.
  name: ThemeParks.wiki MCP Server
  slug: themeparks-wiki-mcp-yml
modified: '2026-10-06'
name: ThemeParks.wiki
nav: Providers
network: true
overview: 'ThemeParks.wiki publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Destinations API, Entities API, Entity API, and 2 more. Tagged areas include Entertainment, Real-Time, Theme Parks, Wait Times, and Travel.


  The ThemeParks.wiki catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  ThemeParks.wiki''s developer surface includes pricing, API reference, authentication, engineering blog, documentation, and 27 more developer resources.'
plans:
- name: ThemeParks.wiki Plans Pricing
  plan_count: 3
  slug: themeparks-wiki-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: ThemeParks.wiki Rate Limits
  slug: themeparks-wiki-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ThemeParks.wiki — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: themeparks-wiki-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: ThemeParks.wiki API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 9
  slug: themeparks-wiki-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: ThemeParks.wiki API Rules
  rule_count: 27
  severity_counts:
    error: 8
    hint: 0
    info: 4
    warn: 15
  slug: themeparks-wiki-spectral-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 42.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.2
  coverage:
    artifact_dirs: 30
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 56.1
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 26.2
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 33.3
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/themeparks-wiki/themeparks-wiki-2026-06-20T195346.png
security:
- kind: authentication
  name: ThemeParks.wiki Authentication
  slug: themeparks-wiki-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ThemeParks.wiki Domain Security
  slug: themeparks-wiki-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: themeparks-wiki
tags:
- Entertainment
- Real-Time
- Theme Parks
- Wait Times
- Travel
use_cases:
- description: Research park schedules and wait time patterns before visiting
  name: Trip Planning
- description: Monitor live wait times and attraction availability during a park visit
  name: Real-Time Monitoring
- description: Power home media center displays with live park data and wait times
  name: Media Centers
- description: Power AI agents that help users plan and navigate theme park visits
  name: AI Park Assistant
website: https://themeparks.wiki/
---
