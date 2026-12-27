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
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ticketmaster Agentic Access
  operation_count: 11
  slug: ticketmaster-agentic-access
  summary_line: 11 operations
api_count: 2
apis:
- description: The Ticketmaster Partner API is a restricted API for authorized distribution partners that enables reserving, purchasing, and retrieving ticket and event information programmatically. Authentication u
  name: Ticketmaster Partner API
  slug: ticketmaster-partner-api
- baseURL: https://app.ticketmaster.com/commerce/v2
  baseurl_source: contract
  description: Check ticket availability for events
  name: Ticketmaster Availability API
  slug: ticketmaster-availability-api
- baseURL: https://app.ticketmaster.com/commerce/v2
  baseurl_source: contract
  description: Retrieve ticket offerings and pricing
  name: Ticketmaster Offerings API
  slug: ticketmaster-offerings-api
- baseURL: https://app.ticketmaster.com/partners/v1
  baseurl_source: declared
  description: Search artists, sports teams, and other attractions
  name: Ticketmaster Attractions API
  slug: ticketmaster-attractions-api
- baseURL: https://app.ticketmaster.com/partners/v1
  baseurl_source: declared
  description: Browse event segments, genres, and sub-genres
  name: Ticketmaster Classifications API
  slug: ticketmaster-classifications-api
- baseURL: https://app.ticketmaster.com/partners/v1
  baseurl_source: declared
  description: Search and retrieve live event information
  name: Ticketmaster Events API
  slug: ticketmaster-events-api
- baseURL: https://app.ticketmaster.com/partners/v1
  baseurl_source: declared
  description: Search suggestions and autocomplete
  name: Ticketmaster Suggestions API
  slug: ticketmaster-suggestions-api
- baseURL: https://app.ticketmaster.com/partners/v1
  baseurl_source: declared
  description: Search and retrieve venue information
  name: Ticketmaster Venues API
  slug: ticketmaster-venues-api
- baseURL: https://app.ticketmaster.com/discovery/v2
  baseurl_source: declared
  description: Search and retrieve attraction information.
  name: Ticketmaster Discovery Attractions API
  slug: live-nation-entertainment-attractions-api
- baseURL: https://app.ticketmaster.com/discovery/v2
  baseurl_source: declared
  description: Search and retrieve classification/genre information.
  name: Ticketmaster Discovery Classifications API
  slug: live-nation-entertainment-classifications-api
- baseURL: https://app.ticketmaster.com/discovery/v2
  baseurl_source: declared
  description: Search and retrieve event information.
  name: Ticketmaster Discovery Events API
  slug: live-nation-entertainment-events-api
- baseURL: https://app.ticketmaster.com/discovery/v2
  baseurl_source: declared
  description: Search and retrieve venue information.
  name: Ticketmaster Discovery Venues API
  slug: live-nation-entertainment-venues-api
artifact_total: 43
collections:
- collection_type: open
  name: Ticketmaster Discovery Attractions API
  slug: open-ticketmaster-attractions-api
- collection_type: open
  name: Ticketmaster Commerce Availability API
  slug: open-ticketmaster-availability-api
- collection_type: open
  name: Ticketmaster Discovery Classifications API
  slug: open-ticketmaster-classifications-api
- collection_type: open
  name: Ticketmaster Commerce API
  slug: open-ticketmaster-commerce
- collection_type: open
  name: Ticketmaster Discovery Events API
  slug: open-ticketmaster-events-api
- collection_type: open
  name: Ticketmaster Commerce Availability Offerings API
  slug: open-ticketmaster-offerings-api
- collection_type: open
  name: Ticketmaster Discovery Suggestions API
  slug: open-ticketmaster-suggestions-api
- collection_type: open
  name: Ticketmaster Discovery Venues API
  slug: open-ticketmaster-venues-api
common:
- group: design
  href: https://artifacts.apis.io/ticketmaster/rules/ticketmaster-rules.yml
  title: ''
  type: Spectral
  url: rules/ticketmaster-rules.yml
- group: design
  href: https://artifacts.apis.io/ticketmaster/rules/ticketmaster-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ticketmaster-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ticketmaster/vocabulary/ticketmaster-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ticketmaster-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ticketmaster/data-model/ticketmaster-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ticketmaster-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ticketmaster/changelog/ticketmaster-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ticketmaster-changelog.yml
- group: design
  href: https://artifacts.apis.io/ticketmaster/errors/ticketmaster-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ticketmaster-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ticketmaster/conformance/ticketmaster-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ticketmaster-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ticketmaster/llms/ticketmaster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ticketmaster-llms.txt
- group: agent
  href: https://artifacts.apis.io/ticketmaster/well-known/ticketmaster-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ticketmaster-well-known.yml
- group: other
  href: https://artifacts.apis.io/ticketmaster/hosts/ticketmaster-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ticketmaster-hosts.yml
- group: build
  href: https://artifacts.apis.io/ticketmaster/integrations/ticketmaster-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ticketmaster-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ticketmaster/vendors/ticketmaster-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ticketmaster-vendors.yml
- group: build
  href: https://artifacts.apis.io/ticketmaster/packages/ticketmaster-packages.yml
  title: ''
  type: SDKs
  url: packages/ticketmaster-packages.yml
- group: build
  href: https://artifacts.apis.io/ticketmaster/packages/ticketmaster-packages.yml
  title: ''
  type: Packages
  url: packages/ticketmaster-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.ticketmaster.com
- group: start
  title: ''
  type: Login
  url: https://developer-account.ticketmaster.com/user/login
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ticketmaster/overview
- group: commercial
  href: https://artifacts.apis.io/ticketmaster/plans/ticketmaster-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ticketmaster-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ticketmaster/rate-limits/ticketmaster-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ticketmaster-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ticketmaster/finops/ticketmaster-finops.yml
  title: ''
  type: FinOps
  url: finops/ticketmaster-finops.yml
- group: agent
  href: https://artifacts.apis.io/ticketmaster/agentic-access/ticketmaster-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ticketmaster-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ticketmaster/security/ticketmaster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticketmaster-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ticketmaster/authentication/ticketmaster-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ticketmaster-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ticketmaster
- group: start
  title: ''
  type: Portal
  url: https://developer.ticketmaster.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ticketmaster.com/products-and-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ticketmaster.com/products-and-docs/apis/getting-started/
- group: other
  title: ''
  type: API Explorer
  url: https://developer.ticketmaster.com/api-explorer/v2/
- group: company
  title: ''
  type: Website
  url: https://www.ticketmaster.com
- group: company
  title: ''
  type: Blog
  url: https://developer.ticketmaster.com/blog/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ticketmaster
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ticketmaster
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.ticketmaster.com/support/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ticketmaster.com/h/privacy.html
- group: design
  href: https://artifacts.apis.io/ticketmaster/json-ld/ticketmaster-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ticketmaster-context.jsonld
- group: docs
  href: https://artifacts.apis.io/ticketmaster/json-schema/ticketmaster-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ticketmaster-event-schema.json
- group: commercial
  href: https://artifacts.apis.io/ticketmaster/terms/ticketmaster-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ticketmaster-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ticketmaster/privacy/ticketmaster-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ticketmaster-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ticketmaster/eligibility/ticketmaster-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ticketmaster-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ticketmaster/ai-preferences/ticketmaster-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ticketmaster-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ticketmaster/data-license/ticketmaster-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ticketmaster-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.ticketmaster.com/products/and-docs/apis/discovery-api/v2/
  reason: js-rendered-docs
  state: unreadable
created: '2025-01-08'
description: Ticketmaster is the world's largest live entertainment ticketing company, providing access to tickets for concerts, sports, theater, and other live events globally. Their developer platform offers APIs for event discovery, ticket commerce, venue data, and partner integrations, giving developers access to over 230,000 events across dozens of countries.
examples:
- key_count: 2
  name: Ticketmaster Get Event Offers Example
  slug: ticketmaster-get-event-offers-example
- key_count: 2
  name: Ticketmaster Search Events Example
  slug: ticketmaster-search-events-example
- key_count: 2
  name: Ticketmaster Search Venues Example
  slug: ticketmaster-search-venues-example
finops:
- has_sources: true
  method: generated
  name: Ticketmaster Finops
  primary_unit: ''
  service_category: Events & Ticketing Data
  slug: ticketmaster-finops
  template: false
image: https://www.ticketmaster.com/favicon.ico
json_schemas:
- name: Attraction
  property_count: 9
  slug: ticketmaster-attraction
- name: AttractionSearchResponse
  property_count: 3
  slug: ticketmaster-attraction-search-response
- name: ClassificationSearchResponse
  property_count: 3
  slug: ticketmaster-classification-search-response
- name: EventAvailability
  property_count: 4
  slug: ticketmaster-event-availability
- name: EventImages
  property_count: 3
  slug: ticketmaster-event-images
- name: EventOffers
  property_count: 4
  slug: ticketmaster-event-offers
- name: Ticketmaster Event
  property_count: 9
  slug: ticketmaster-event
- name: EventSearchResponse
  property_count: 3
  slug: ticketmaster-event-search-response
- name: Ticketmaster Venue
  property_count: 12
  slug: ticketmaster-venue
- name: VenueSearchResponse
  property_count: 3
  slug: ticketmaster-venue-search-response
json_structures:
- name: Ticketmaster Event Structure
  property_count: 0
  slug: ticketmaster-event-structure
jsonld:
- class_count: 31
  name: Ticketmaster Context
  property_count: 7
  slug: ticketmaster-context
layout: provider
modified: '2026-05-19'
name: Ticketmaster
nav: Providers
network: true
overview: 'Ticketmaster publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Availability API, Offerings API, Attractions API, and 9 more. Tagged areas include Commerce, Concerts, Entertainment, Event, and Sports.


  The Ticketmaster catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ticketmaster''s developer surface includes changelog, support, authentication, developer portal, documentation, getting-started guide, engineering blog, and 34 more developer resources.'
plans:
- name: Ticketmaster Plans Pricing
  plan_count: 2
  slug: ticketmaster-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Ticketmaster Rate Limits
  slug: ticketmaster-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Ticketmaster — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: ticketmaster-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Ticketmaster API Rules
  rule_count: 11
  severity_counts:
    error: 3
    hint: 0
    info: 4
    warn: 4
  slug: ticketmaster-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 48.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.03
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.7
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 62.4
    developer_ergonomics: 54.7
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ticketmaster/ticketmaster-2026-06-20T195332.png
security:
- kind: authentication
  name: Ticketmaster Authentication
  slug: ticketmaster-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ticketmaster Domain Security
  slug: ticketmaster-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: ticketmaster
tags:
- Commerce
- Concerts
- Entertainment
- Event
- Sports
- Ticketing
- Venues
website: https://www.ticketmaster.com
---
