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
api_count: 1
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/worlddataapi/vocabulary/worlddataapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worlddataapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/worlddataapi/conventions/worlddataapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/worlddataapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/worlddataapi/conformance/worlddataapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worlddataapi-conformance.yml
- group: other
  href: https://artifacts.apis.io/worlddataapi/hosts/worlddataapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worlddataapi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/worlddataapi/security/worlddataapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worlddataapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worlddataapi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.worlddataapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://worlddataapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://worlddataapi.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://worlddataapi.com/docs/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://worlddataapi.com/auth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worlddataapi.com/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://worlddataapi.com/about/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://worlddataapi.com/auth/login
- group: commercial
  href: https://artifacts.apis.io/worlddataapi/terms/worlddataapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/worlddataapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/worlddataapi/privacy/worlddataapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/worlddataapi-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/worlddataapi/data-license/worlddataapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/worlddataapi-data-license.yml
coverage:
  checked: '2026-10-19'
  detail: Documentation pages are HTML only and no OpenAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://worlddataapi.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-19'
description: World Data API provides a comprehensive suite of global data endpoints covering countries, regions, cities, currencies, languages, timezones, airports, airlines, holidays, and premium astronomy, business days, and travel data. The platform offers RESTful JSON APIs with extensive documentation, quickstart guides, authentication via API keys, and a developer portal for testing. It serves developers, businesses, and researchers needing reliable geographic and temporal data for applications, analytics, and integration.
image: https://worlddataapi.com/og/landing.png
layout: provider
modified: '2026-10-19'
name: World Data API
nav: Providers
network: true
overview: 'World Data API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Geography, and Travel.


  World Data API''s developer surface includes documentation, API reference, getting-started guide, signup flow, and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 20.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 23.3
    catalog_earned_first_party: 0.0
    catalog_gap: 91.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 19.7
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/worlddataapi/worlddataapi-2026-11-03T150246.png
security:
- kind: domain-security
  name: World Data API Domain Security
  slug: worlddataapi-domain-security
  summary_line: TLSv1.3
slug: worlddataapi
tags:
- Company
- Data
- Geography
- Travel
website: https://worlddataapi.com/
---
