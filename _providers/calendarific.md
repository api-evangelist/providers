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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Calendarific Agentic Access
  operation_count: 3
  slug: calendarific-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://calendarific.com/api/v2
  baseurl_source: declared
  description: List supported countries and their ISO codes.
  name: Calendarific Countries API
  phrasing_intents:
  - id: listCountries
    intent: List countries supported by Calendarific
    question: Which countries does Calendarific cover?
  phrasing_ops: 1
  slug: calendarific-countries-api
- baseURL: https://calendarific.com/api/v2
  baseurl_source: declared
  description: Retrieve holiday data for any country and year.
  name: Calendarific Holidays API
  phrasing_intents:
  - id: listHolidays
    intent: List a country's holidays
    question: Is January 1st a holiday in Spain?
  phrasing_ops: 1
  slug: calendarific-holidays-api
- baseURL: https://calendarific.com/api/v2
  baseurl_source: declared
  description: List supported languages and their ISO codes.
  name: Calendarific Languages API
  phrasing_intents:
  - id: listLanguages
    intent: List languages supported for holidays
    question: Which languages can I use for holiday names?
  phrasing_ops: 1
  slug: calendarific-languages-api
artifact_total: 48
collections:
- collection_type: postman
  name: Calendarific Holiday Countries API
  slug: postman-calendarific-countries-api
- collection_type: postman
  name: Calendarific Holiday Countries Holidays API
  slug: postman-calendarific-holidays-api
- collection_type: postman
  name: Calendarific Holiday Countries Languages API
  slug: postman-calendarific-languages-api
- collection_type: open
  name: Calendarific Holiday Countries API
  slug: open-calendarific-countries-api
- collection_type: open
  name: Calendarific Holiday Countries Holidays API
  slug: open-calendarific-holidays-api
- collection_type: open
  name: Calendarific Holiday Countries Languages API
  slug: open-calendarific-languages-api
- collection_type: open
  name: Calendarific Holiday API
  slug: open-calendarific
common:
- group: commercial
  href: https://artifacts.apis.io/calendarific/finops/calendarific-finops.yml
  title: ''
  type: FinOps
  url: finops/calendarific-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://calendarific.com/news
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/calendarific/overview
- group: agent
  href: https://artifacts.apis.io/calendarific/agentic-access/calendarific-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calendarific-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/calendarific/security/calendarific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calendarific-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/calendarific/authentication/calendarific-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calendarific-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://calendarific.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://calendarific.com/api-documentation
- group: start
  title: ''
  type: Signup
  url: https://calendarific.com/signup
- group: start
  title: ''
  type: Login
  url: https://calendarific.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://calendarific.com/pricing
- group: commercial
  href: https://artifacts.apis.io/calendarific/plans/calendarific-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calendarific-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/calendarific/rate-limits/calendarific-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/calendarific-rate-limits.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calendarific.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calendarific.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://calendarific.com/contact
- group: operate
  title: ''
  type: Contact
  url: https://calendarific.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/calendarific
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/calendarific/python-calendarific
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/calendarific/node-calendarific
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/calendarific/php-calendarific
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/calendarific/ruby-calendarific
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/calendarific/go-calendarific
- group: build
  title: .NET SDK (community)
  type: SDKs
  url: https://github.com/guibranco/calendarific-sdk-dotnet
- group: build
  title: PowerShell wrapper (community)
  type: SDKs
  url: https://github.com/rchaganti/PSCalendarific
- group: build
  title: Elixir wrapper (community)
  type: SDKs
  url: https://github.com/Bounceapp/elixir-calendarific
- group: design
  href: https://artifacts.apis.io/calendarific/rules/calendarific-rules.yml
  title: ''
  type: SpectralRules
  url: rules/calendarific-rules.yml
- group: design
  href: https://artifacts.apis.io/calendarific/vocabulary/calendarific-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/calendarific-vocabulary.yml
- group: build
  title: Calendarific MCP Server (community)
  type: Tools
  url: https://github.com/noalimoy/calendarific-mcp-server
- group: commercial
  href: https://artifacts.apis.io/calendarific/terms/calendarific-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calendarific-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calendarific/privacy/calendarific-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calendarific-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calendarific/eligibility/calendarific-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calendarific-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calendarific/ai-preferences/calendarific-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calendarific-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calendarific/data-license/calendarific-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calendarific-data-license.yml
created: '2026-05-28'
description: Worldwide public holidays REST API covering 230+ countries. Calendarific provides national, local, religious, and observance holiday data with localization across many ISO-639 languages. Used for ecommerce scheduling, HR systems, travel planning, payroll, and global operations.
examples:
- key_count: 2
  name: Calendarific List Countries Example
  slug: calendarific-list-countries-example
- key_count: 2
  name: Calendarific List Holidays Example
  slug: calendarific-list-holidays-example
- key_count: 2
  name: Calendarific List Languages Example
  slug: calendarific-list-languages-example
features:
- description: Coverage of national holidays across more than 230 countries.
  name: 230+ Countries
- description: Holiday names and descriptions in many ISO-639 languages (premium).
  name: Multi-Language Localization
- description: Filter by national, local, religious, or observance categories.
  name: Holiday Type Filtering
- description: Filter by ISO-3166-2 state or region codes.
  name: Sub-Region Filtering
- description: Holidays from historical years through 2049.
  name: Historical and Future Data
- description: Download holiday data as flat files in addition to API access.
  name: CSV and XLS Export
- description: Multiple keys per account for environment separation.
  name: Multiple API Keys
finops:
- has_sources: true
  method: derived
  name: Calendarific Finops
  primary_unit: subscription
  service_category: ''
  slug: calendarific-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/calendarific.png
integrations:
- description: Imported holiday data into Google Calendar via custom calendars.
  name: Google Calendar
- description: Hydrate Outlook calendars with localized holiday events.
  name: Microsoft Outlook
- description: Community Home Assistant sensor uses Calendarific as a data source.
  name: Home Assistant
- description: Community ETL examples using Python, SQLite, and Apache Airflow.
  name: ETL Pipelines
json_schemas:
- name: Country
  property_count: 5
  slug: calendarific-country
- name: Holiday
  property_count: 11
  slug: calendarific-holiday
- name: Language
  property_count: 2
  slug: calendarific-language
json_structures:
- name: Calendarific Country Structure
  property_count: 5
  slug: calendarific-country-structure
- name: Calendarific Holiday Structure
  property_count: 10
  slug: calendarific-holiday-structure
- name: Calendarific Language Structure
  property_count: 2
  slug: calendarific-language-structure
jsonld:
- class_count: 18
  name: Calendarific Context
  property_count: 2
  slug: calendarific-context
layout: provider
modified: '2026-10-06'
name: Calendarific
nav: Providers
network: true
overview: 'Calendarific publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Countries API, Holidays API, and Languages API. Tagged areas include Calendar, Public APIs, Holidays, Worldwide, and Localization.


  The Calendarific catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Calendarific''s developer surface includes engineering blog, authentication, signup flow, pricing, support, tooling, and 28 more developer resources.'
plans:
- name: Calendarific Plans Pricing
  plan_count: 8
  slug: calendarific-plans-pricing
- name: Calendarific Price Estimates
  plan_count: 0
  slug: calendarific-price-estimates
random_paper: 37
rate_limits:
- limit_count: 0
  name: Calendarific Rate Limits
  slug: calendarific-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Calendarific — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: calendarific-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Calendarific API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 4
  slug: calendarific-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 55.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.28
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.4
    catalog_earned_first_party: 12.0
    catalog_gap: 40.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 27.3
    contract_quality: 68.9
    developer_ergonomics: 57.0
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/calendarific/calendarific-2026-06-20T173842.png
security:
- kind: authentication
  name: Calendarific Authentication
  slug: calendarific-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Calendarific Domain Security
  slug: calendarific-domain-security
  summary_line: TLSv1.3 · DMARC
slug: calendarific
solutions:
- description: REST API for embedding holiday data into apps and services.
  name: Developer API
- description: CSV and XLS bulk exports for analytics and offline use.
  name: Data Downloads
tags:
- Calendar
- Public APIs
- Holidays
- Worldwide
- Localization
use_cases:
- description: Plan promotions, shipping cutoffs, and customer service hours around local holidays.
  name: Ecommerce Scheduling
- description: Populate localized leave calendars and statutory holiday pay.
  name: HR and Payroll
- description: Surface holiday windows that affect bookings, demand, and pricing.
  name: Travel Planning
- description: Plan global team staffing around local public holidays.
  name: Workforce Scheduling
- description: Hydrate enterprise calendars (Google, Outlook) with localized holidays.
  name: Calendar Sync
- description: Identify country-specific trading and settlement closures.
  name: Financial Markets
website: https://calendarific.com/
---
