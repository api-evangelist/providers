---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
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
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Holiday API Agentic Access
  operation_count: 5
  slug: holidays-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://holidayapi.com/v1
  baseurl_source: declared
  description: Country metadata, codes, languages, currencies, and subdivisions.
  name: Holiday API Countries API
  slug: holidays-countries-api
- baseURL: https://holidayapi.com/v1
  baseurl_source: declared
  description: Public holidays and observances for countries, states, and provinces.
  name: Holiday API Holidays API
  slug: holidays-holidays-api
- baseURL: https://holidayapi.com/v1
  baseurl_source: declared
  description: Supported languages for retrieving localized holiday names.
  name: Holiday API Languages API
  slug: holidays-languages-api
- baseURL: https://holidayapi.com/v1
  baseurl_source: declared
  description: Working / business day calculations honoring country workweeks and holidays.
  name: Holiday API Workdays API
  slug: holidays-workdays-api
artifact_total: 57
collections:
- collection_type: postman
  name: Holiday Countries API
  slug: postman-holidays-countries-api
- collection_type: postman
  name: Holiday Countries Holidays API
  slug: postman-holidays-holidays-api
- collection_type: postman
  name: Holiday Countries Languages API
  slug: postman-holidays-languages-api
- collection_type: postman
  name: Holiday Countries Workdays API
  slug: postman-holidays-workdays-api
- collection_type: open
  name: Holiday Countries API
  slug: open-holidays-countries-api
- collection_type: open
  name: Holiday Countries Holidays API
  slug: open-holidays-holidays-api
- collection_type: open
  name: Holiday Countries Languages API
  slug: open-holidays-languages-api
- collection_type: open
  name: Holiday Countries Workdays API
  slug: open-holidays-workdays-api
common:
- group: commercial
  href: https://artifacts.apis.io/holidays/finops/holidays-finops.yml
  title: ''
  type: FinOps
  url: finops/holidays-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/holiday-api/overview
- group: agent
  href: https://artifacts.apis.io/holidays/agentic-access/holidays-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/holidays-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/holidays/security/holidays-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holidays-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://holidayapi.com/
- group: start
  title: ''
  type: Portal
  url: https://holidayapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://holidayapi.com/docs
- group: docs
  href: https://artifacts.apis.io/holidays/openapi/_original/holidays-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/holidays-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/holidays/json-schema/holidays-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/holidays-response-schema.json
- group: design
  href: https://artifacts.apis.io/holidays/json-structure/holidays-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/holidays-response-structure.json
- group: design
  href: https://artifacts.apis.io/holidays/json-ld/holidays-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/holidays-context.jsonld
- group: design
  href: https://artifacts.apis.io/holidays/rules/holidays-rules.yml
  title: ''
  type: SpectralRules
  url: rules/holidays-rules.yml
- group: design
  href: https://artifacts.apis.io/holidays/vocabulary/holidays-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/holidays-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/holidays/plans/holidays-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/holidays-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/holidays/rate-limits/holidays-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/holidays-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://holidayapi.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://holidayapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://holidayapi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://holidayapi.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://holidayapi.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/holidayapi
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  href: https://artifacts.apis.io/holidays/examples/holidays-error-example.json
  title: ''
  type: Examples
  url: examples/holidays-error-example.json
- group: build
  title: ''
  type: SDKs
  url: https://github.com/holidayapi/holidayapi-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/holidayapi/holidayapi-node
- group: build
  title: ''
  type: SDKs
  url: https://github.com/holidayapi/holidayapi-php
- group: build
  title: ''
  type: SDKs
  url: https://github.com/holidayapi/holidayapi-python
- group: build
  title: ''
  type: SDKs
  url: https://github.com/holidayapi/holidayapi-ruby
- group: build
  title: ''
  type: SDKs
  url: https://github.com/holidayapi/holidayapi-raku
- group: commercial
  href: https://artifacts.apis.io/holidays/terms/holidays-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/holidays-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/holidays/eligibility/holidays-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/holidays-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/holidays/ai-preferences/holidays-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/holidays-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/holidays/data-license/holidays-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/holidays-data-license.yml
created: '2026-05-28'
description: Holiday API is a commercial reference-data service that delivers verified public holidays, observances, country and language metadata, and workday calculations for 250 countries and 3,680+ state/province subdivisions in 100+ languages. Operated by Gravity Boulevard, LLC, it exposes five JSON endpoints under https://holidayapi.com/v1/ with official client libraries for Go, Node.js, PHP, Python, Ruby, and Raku.
examples:
- key_count: 3
  name: Holiday API Error Example
  slug: holidays-error-example
- key_count: 4
  name: Holiday API Get Workday Example
  slug: holidays-get-workday-example
- key_count: 3
  name: Holiday API Get Workdays Example
  slug: holidays-get-workdays-example
- key_count: 3
  name: Holiday API List Countries Example
  slug: holidays-list-countries-example
- key_count: 3
  name: Holiday API List Holidays Example
  slug: holidays-list-holidays-example
- key_count: 3
  name: Holiday API List Languages Example
  slug: holidays-list-languages-example
features:
- description: Proprietary holiday generation system continuously verifies holidays for 250 countries.
  name: Verified Holiday Data
- description: 3,680 state and province subdivisions on the States & Provinces plan via ISO 3166-2.
  name: Subdivision Coverage
- description: Localized holiday names in over 100 languages via ISO 639-1 codes.
  name: 100+ Languages
- description: Get workdays and count business days between dates honoring country-specific workweeks and holidays.
  name: Workday Calculator
- description: Coverage from year 1 through year 2050+ on paid plans.
  name: Historic and Future Dates
- description: JSON, XML, YAML, CSV, TSV, and PHP serialization.
  name: Multiple Response Formats
- description: Unlimited offline caching during active paid subscription; 24-hour window on free tier.
  name: Offline Storage
- description: All plans share a monthly request quota (1M requests/month) with no per-second or per-minute limits.
  name: No Velocity Throttling
- description: Enterprise-grade infrastructure designed for 99.999% availability.
  name: Five-Nines Uptime
finops:
- has_sources: true
  method: derived
  name: Holiday API Finops
  primary_unit: subscription
  service_category: ''
  slug: holidays-finops
  template: false
image: https://holidayapi.com/images/calendar.svg
integrations:
- description: Pull holiday data into Google Sheets / Excel via the JSON, CSV, or TSV format options.
  name: Spreadsheets
- description: Feed holiday and workday data into Looker, Tableau, or Metabase for calendar dimensions.
  name: BI Tools
- description: Trigger Zapier or n8n flows on upcoming/previous holidays per country.
  name: Workflow Automation
- description: Sync verified holiday data into Google Calendar, Outlook, or iCal feeds.
  name: Calendar Platforms
json_schemas:
- name: Country
  property_count: 8
  slug: holidays-country
- name: Holiday
  property_count: 8
  slug: holidays-holiday
- name: Language
  property_count: 2
  slug: holidays-language
- name: Response
  property_count: 4
  slug: holidays-response
- name: Workday
  property_count: 2
  slug: holidays-workday
json_structures:
- name: Holiday API Country Structure
  property_count: 8
  slug: holidays-country-structure
- name: Holiday API Holiday Structure
  property_count: 8
  slug: holidays-holiday-structure
- name: Holiday API Language Structure
  property_count: 2
  slug: holidays-language-structure
- name: Holiday API Response Structure
  property_count: 4
  slug: holidays-response-structure
- name: Holiday API Workday Structure
  property_count: 2
  slug: holidays-workday-structure
jsonld:
- class_count: 16
  name: Holidays Context
  property_count: 17
  slug: holidays-context
layout: provider
modified: '2026-05-29'
name: Holiday API
nav: Providers
network: true
overview: 'Holiday API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Countries API, Holidays API, Languages API, and 1 more. Tagged areas include Calendar, Holidays, Public Holidays, Observances, and Reference Data.


  The Holiday API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Holiday API''s developer surface includes developer portal, documentation, pricing, signup flow, code examples, and 28 more developer resources.'
plans:
- name: Holiday API Plans Pricing
  plan_count: 2
  slug: holidays-plans-pricing
- name: Holiday API Price Estimates
  plan_count: 0
  slug: holidays-price-estimates
random_paper: 21
rate_limits:
- limit_count: 1
  name: Holiday API Rate Limits
  slug: holidays-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Holiday API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: holidays-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Holiday API API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 7
  slug: holidays-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 48.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.59
  coverage:
    artifact_dirs: 28
    catalog_earned: 79.0
    catalog_earned_first_party: 8.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 27.3
    contract_quality: 70.4
    developer_ergonomics: 36.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/holidays/holidays-2026-06-20T182809.png
security:
- kind: domain-security
  name: Holiday API Domain Security
  slug: holidays-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: holidays
tags:
- Calendar
- Holidays
- Public Holidays
- Observances
- Reference Data
- Countries
- Language
- Workdays
- Business Days
- Localization
use_cases:
- description: Mark public holidays on calendar UIs and prevent scheduling on non-business days.
  name: Calendar and Scheduling Apps
- description: Compute promised-by dates that honor weekends and country-specific holidays.
  name: Business Day SLA Calculation
- description: Determine paid time off, observed holidays, and country-specific leave eligibility.
  name: HR and Payroll Systems
- description: Time outreach to align with public holidays in target countries and languages.
  name: Localized Marketing Campaigns
- description: Forecast shipping ETAs that respect carrier and destination-country holidays.
  name: E-commerce Fulfillment
- description: Adjust transaction value dates and settlement windows around bank holidays.
  name: Financial Settlement
- description: Coordinate distributed teams across regions with accurate observed-holiday data.
  name: Global Workforce Management
website: https://holidayapi.com/
---
