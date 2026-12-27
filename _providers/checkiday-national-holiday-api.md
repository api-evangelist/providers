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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Checkiday - National Holiday and Event API Agentic Access
  operation_count: 3
  slug: checkiday-national-holiday-api-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.apilayer.com/checkiday
  baseurl_source: declared
  description: List, search, and retrieve holidays, observances, and events.
  name: Checkiday - National Holiday and Event API Events API
  phrasing_intents:
  - id: getEvents
    intent: Get events for a date
    question: What national holidays and events happen on a given date?
  - id: getEventInfo
    intent: Get details for an event
    question: Who founded a particular event and how do people observe it?
  - id: searchEvents
    intent: Search events by keyword
    question: How do I find events that match a keyword?
  phrasing_ops: 3
  slug: checkiday-national-holiday-api-events-api
artifact_total: 24
collections:
- collection_type: postman
  name: Checkiday - National Holiday and Event Events API
  slug: postman-checkiday-national-holiday-api-events-api
- collection_type: open
  name: Checkiday - National Holiday and Event Events API
  slug: open-checkiday-national-holiday-api-events-api
- collection_type: open
  name: Checkiday - National Holiday and Event API
  slug: open-checkiday
common:
- group: commercial
  href: https://artifacts.apis.io/checkiday-national-holiday-api/plans/checkiday-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkiday-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/checkiday-national-holiday-api/rate-limits/checkiday-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkiday-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkiday-national-holiday-api/finops/checkiday-finops.yml
  title: ''
  type: FinOps
  url: finops/checkiday-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/westy92/holiday-event-api-js/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/westy92/holiday-event-api-js/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/westy92/holiday-event-api-js/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/checkiday---national-holiday-and-event-api/overview
- group: agent
  href: https://artifacts.apis.io/checkiday-national-holiday-api/agentic-access/checkiday-national-holiday-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/checkiday-national-holiday-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/checkiday-national-holiday-api/security/checkiday-national-holiday-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkiday-national-holiday-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/checkiday-national-holiday-api/authentication/checkiday-national-holiday-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkiday-national-holiday-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://apilayer.com/marketplace/checkiday-api
- group: start
  title: ''
  type: Portal
  url: https://apilayer.com/
- group: other
  title: ''
  type: Marketplace
  url: https://apilayer.com/marketplace
- group: start
  title: ''
  type: Signup
  url: https://apilayer.com/marketplace/checkiday-api#pricing
- group: start
  title: ''
  type: Login
  url: https://apilayer.com/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://apilayer.com/marketplace/checkiday-api#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apilayer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apilayer.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://apilayer.com/contact
- group: operate
  title: ''
  type: Contact
  url: https://apilayer.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apilayer.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.apilayer.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/westy92
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/westy92/holiday-event-api-js
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/checkiday-national-holiday-api/json-ld/checkiday-national-holiday-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/checkiday-national-holiday-api-context.jsonld
- group: other
  href: https://artifacts.apis.io/checkiday-national-holiday-api/vocabulary/checkiday-national-holiday-api-vocabulary.yml
  title: Checkiday Vocabulary
  type: Resources
  url: vocabulary/checkiday-national-holiday-api-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/checkiday-national-holiday-api/rules/checkiday-rules.yml
  title: Checkiday Spectral Rules
  type: Resources
  url: rules/checkiday-rules.yml
- group: other
  href: https://artifacts.apis.io/checkiday-national-holiday-api/finops/checkiday-finops.yml
  title: Checkiday FinOps
  type: Resources
  url: finops/checkiday-finops.yml
created: '2026-05-28'
description: Industry-leading Holiday and Event API by Checkiday, providing data on more than 5,000 national, international, and bizarre holidays and observances with thousands of descriptions, hashtags, images, founders, alternate names, and multi-year occurrence patterns. Routed through the apilayer marketplace with X-API-Key (apikey) header authentication and official client libraries for JavaScript, TypeScript, Python, C#, PHP, Go, Dart, Rust, and Java/Kotlin. Trusted since 2011 by media organizations including CNN, The New York Times, and USA Today.
examples:
- key_count: 5
  name: Checkiday Get Event Info Example
  slug: checkiday-get-event-info-example
- key_count: 5
  name: Checkiday Get Events Example
  slug: checkiday-get-events-example
- key_count: 5
  name: Checkiday Search Example
  slug: checkiday-search-example
finops:
- has_sources: true
  method: derived
  name: Checkiday Finops
  primary_unit: requests
  service_category: ''
  slug: checkiday-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/checkiday-national-holiday-api.png
json_schemas:
- name: Checkiday Event Detail
  property_count: 14
  slug: checkiday-event-detail
- name: Checkiday Event Summary
  property_count: 3
  slug: checkiday-event-summary
- name: Checkiday GetEventInfo Response
  property_count: 2
  slug: checkiday-get-event-info-response
- name: Checkiday GetEvents Response
  property_count: 7
  slug: checkiday-get-events-response
- name: Checkiday Search Response
  property_count: 4
  slug: checkiday-search-response
json_structures:
- name: Checkiday Event Detail Structure
  property_count: 14
  slug: checkiday-event-detail-structure
- name: Checkiday Event Summary Structure
  property_count: 3
  slug: checkiday-event-summary-structure
jsonld:
- class_count: 40
  name: Checkiday National Holiday Api Context
  property_count: 6
  slug: checkiday-national-holiday-api-context
layout: provider
modified: '2026-05-30'
name: Checkiday - National Holiday and Event API
nav: Providers
network: true
overview: 'Checkiday - National Holiday and Event API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Events API. Tagged areas include Calendar, Holidays, Event, Observances, and Dates.


  The Checkiday - National Holiday and Event API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Checkiday - National Holiday and Event API''s developer surface includes authentication, developer portal, signup flow, pricing, support, engineering blog, and 23 more developer resources.'
plans:
- name: Checkiday - National Holiday and Event API Price Estimates
  plan_count: 0
  slug: checkiday-national-holiday-api-price-estimates
- name: Checkiday Plans Pricing
  plan_count: 5
  slug: checkiday-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Checkiday Rate Limits
  slug: checkiday-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Checkiday - National Holiday and Event API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: checkiday-national-holiday-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Checkiday - National Holiday and Event API — checkiday rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 2
  slug: checkiday-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    - against: base
      contribution: -2.81
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 53.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.19
  coverage:
    artifact_dirs: 25
    catalog_earned: 75.3
    catalog_earned_first_party: 0.0
    catalog_gap: 39.7
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.5
    contract_governance: 13.6
    contract_quality: 74.9
    developer_ergonomics: 57.0
    discoverability: 73.2
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 25.0
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/checkiday-national-holiday-api/checkiday-national-holiday-api-2026-06-20T174241.png
security:
- kind: authentication
  name: Checkiday - National Holiday and Event API Authentication
  slug: checkiday-national-holiday-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Checkiday - National Holiday and Event API Domain Security
  slug: checkiday-national-holiday-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: checkiday-national-holiday-api
tags:
- Calendar
- Holidays
- Event
- Observances
- Dates
- Time
- Public APIs
website: https://apilayer.com/marketplace/checkiday-api
---
