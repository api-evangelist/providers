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
    auth_clarity: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Steelcase Agentic Access
  operation_count: 7
  slug: steelcase-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://roomwizard.local/api
  baseurl_source: declared
  description: Manage conference room reservations including creating, retrieving, updating, and cancelling bookings.
  name: Steelcase Bookings API
  slug: steelcase-bookings-api
- baseURL: https://roomwizard.local/api
  baseurl_source: declared
  description: Retrieve room information including availability, capacity, and equipment details.
  name: Steelcase Rooms API
  slug: steelcase-rooms-api
- baseURL: https://roomwizard.local/api
  baseurl_source: declared
  description: Monitor the connectivity and health status of RoomWizard devices and the connector service.
  name: Steelcase Status API
  slug: steelcase-status-api
artifact_total: 22
collections:
- collection_type: open
  name: Steelcase RoomWizard Bookings API
  slug: open-steelcase-bookings-api
- collection_type: open
  name: Steelcase RoomWizard Bookings Rooms API
  slug: open-steelcase-rooms-api
- collection_type: open
  name: Steelcase RoomWizard API
  slug: open-steelcase-roomwizard-api
- collection_type: open
  name: Steelcase RoomWizard Bookings Status API
  slug: open-steelcase-status-api
common:
- group: commercial
  href: https://artifacts.apis.io/steelcase/plans/steelcase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/steelcase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/steelcase/rate-limits/steelcase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/steelcase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/steelcase/finops/steelcase-finops.yml
  title: ''
  type: FinOps
  url: finops/steelcase-finops.yml
- group: agent
  href: https://artifacts.apis.io/steelcase/agentic-access/steelcase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/steelcase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/steelcase/security/steelcase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steelcase-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/steelcase
- group: company
  title: ''
  type: Website
  url: https://www.steelcase.com
- group: operate
  title: ''
  type: TechSupport
  url: https://www.steelcase.com/techsupport/
- group: other
  title: ''
  type: Downloads
  url: https://www.steelcase.com/techsupport/downloads/
- group: docs
  href: https://artifacts.apis.io/steelcase/json-schema/steelcase-booking-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/steelcase-booking-schema.json
- group: docs
  href: https://artifacts.apis.io/steelcase/json-schema/steelcase-room-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/steelcase-room-schema.json
- group: design
  href: https://artifacts.apis.io/steelcase/json-structure/steelcase-booking-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/steelcase-booking-structure.json
- group: design
  href: https://artifacts.apis.io/steelcase/json-structure/steelcase-room-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/steelcase-room-structure.json
- group: design
  href: https://artifacts.apis.io/steelcase/json-ld/steelcase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/steelcase-context.jsonld
- group: design
  href: https://artifacts.apis.io/steelcase/rules/steelcase-rules.yml
  title: ''
  type: SpectralRules
  url: rules/steelcase-rules.yml
- group: design
  href: https://artifacts.apis.io/steelcase/vocabulary/steelcase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/steelcase-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.steelcase.com/marketplace/
- group: company
  title: ''
  type: Blog
  url: https://www.steelcase.com/feed/
created: '2025-03-01'
description: Steelcase is a global leader in the office furniture and workplace design industry, providing furniture, technology, and research-based insights to help organizations create effective work environments. Steelcase offers the RoomWizard API for integrating room scheduling and conference room reservation systems with enterprise calendaring platforms. The API enables developers to manage room bookings, retrieve availability, and synchronize reservations with Microsoft Exchange, Office 365, and Google Calendar.
examples:
- key_count: 2
  name: Steelcase Create Booking Example
  slug: steelcase-create-booking-example
- key_count: 2
  name: Steelcase Get Bookings Example
  slug: steelcase-get-bookings-example
- key_count: 2
  name: Steelcase Get Room Availability Example
  slug: steelcase-get-room-availability-example
finops:
- has_sources: false
  method: generated
  name: Steelcase Finops
  primary_unit: request
  service_category: API
  slug: steelcase-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/steelcase.png
json_schemas:
- name: Steelcase Room Booking
  property_count: 12
  slug: steelcase-booking
- name: Steelcase Room
  property_count: 9
  slug: steelcase-room
json_structures:
- name: Steelcase Booking Structure
  property_count: 0
  slug: steelcase-booking-structure
- name: Steelcase Room Structure
  property_count: 0
  slug: steelcase-room-structure
jsonld:
- class_count: 28
  name: Steelcase Context
  property_count: 0
  slug: steelcase-context
layout: provider
modified: '2026-05-19'
name: Steelcase
nav: Providers
network: true
overview: 'Steelcase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Bookings API, Rooms API, and Status API. Tagged areas include Office Furniture, Workplace, Room Scheduling, Facilities Management, and IoT.


  The Steelcase catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Steelcase''s developer surface includes engineering blog and 17 more developer resources.'
plans:
- name: Steelcase Plans Pricing
  plan_count: 3
  slug: steelcase-plans-pricing
press:
- date: ''
  title: Working With AI Assistants
  url: https://www.steelcase.com/research/articles/topics/ai/onboarding-ai/
- date: ''
  title: HNI Corporation to Acquire Steelcase Inc.
  url: https://www.steelcase.com/press-releases/hni-corporation-to-acquire-steelcase-inc/
- date: ''
  title: Steelcase Recognized as One of America’s 50 Most Community-Minded Companies
  url: https://www.steelcase.com/press-releases/steelcase-recognized-as-one-of-america-50-most-community-minded-companies/
- date: ''
  title: Office Design Ideas to Support AI in the Workplace
  url: https://www.steelcase.com/research/articles/topics/learning/four-new-designs-for-ai-ready-workplaces/
- date: ''
  title: 'The Transhuman Future: AI in the Workplace'
  url: https://www.steelcase.com/asia-en/research/articles/topics/culture-talent/translating-transhuman-code/
- date: ''
  title: Steelcase Recognized as One of the World’s Most Admired Companies for the 20th Year
  url: https://www.steelcase.com/press-releases/steelcase-recognized-as-one-of-the-worlds-most-admired-companies-for-the-20th-year/
- date: ''
  title: Steelcase 2025 Impact Report Highlights the Strength of Community and Progress Toward a Net-Zero Future
  url: https://www.steelcase.com/press-releases/steelcase-2025-impact-report-highlights-the-strength-of-community-and-progress-toward-a-net-zero-future/
- date: ''
  title: HNI Corporation Completes Acquisition of Steelcase Inc.
  url: https://www.steelcase.com/press-releases/hni-corporation-completes-acquisition-of-steelcase-inc/
random_paper: 33
rate_limits:
- limit_count: 5
  name: Steelcase Rate Limits
  slug: steelcase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Steelcase — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: steelcase-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Steelcase API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: steelcase-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.22
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 55.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/steelcase/steelcase-2026-10-11T130405.png
security:
- kind: domain-security
  name: Steelcase Domain Security
  slug: steelcase-domain-security
  summary_line: TLSv1.3 · DMARC
slug: steelcase
tags:
- Office Furniture
- Workplace
- Room Scheduling
- Facilities Management
- IoT
- Smart Office
- Fortune 1000
website: https://www.steelcase.com
---
