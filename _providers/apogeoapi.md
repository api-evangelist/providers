---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bundled API for countries, states, cities, IP geolocation, and live exchange rates
  name: ApogeoAPI
  slug: apogeoapi
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/apogeoapi/plans/apogeoapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apogeoapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apogeoapi/vocabulary/apogeoapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apogeoapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apogeoapi/conventions/apogeoapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apogeoapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/apogeoapi/authentication/apogeoapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apogeoapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/apogeoapi/conformance/apogeoapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apogeoapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apogeoapi/well-known/apogeoapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apogeoapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/apogeoapi/hosts/apogeoapi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/apogeoapi-hosts.yml
- group: build
  href: https://artifacts.apis.io/apogeoapi/integrations/apogeoapi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/apogeoapi-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/apogeoapi/packages/apogeoapi-packages.yml
  title: ''
  type: SDKs
  url: packages/apogeoapi-packages.yml
- group: build
  href: https://artifacts.apis.io/apogeoapi/packages/apogeoapi-packages.yml
  title: ''
  type: Packages
  url: packages/apogeoapi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apogeoapi.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://apogeoapi.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apogeoapi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://apogeoapi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.apogeoapi.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://apogeoapi.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://apogeoapi.com/docs/quickstart/curl
- group: company
  title: ''
  type: Blog
  url: https://apogeoapi.com/blog
- group: auth
  href: https://artifacts.apis.io/apogeoapi/security/apogeoapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apogeoapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apogeoapi.com
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: APOGEOAPI provides a comprehensive REST API delivering geographic data including countries, states, cities, timezones, IP geolocation, and real-time currency exchange rates. Over 250 countries, 150K+ cities, and 161 currencies are available, with pagination, filtering, and sorting support. Free tier offers 1,000 requests per month without a credit card.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apogeoapi.png
layout: provider
modified: '2026-10-06'
name: ApogeoAPI
nav: Providers
network: true
overview: 'ApogeoAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Geocoding, Public APIs, Location Data, Foreign Exchange, and REST API.


  ApogeoAPI''s developer surface includes authentication, pricing, documentation, getting-started guide, engineering blog, and 16 more developer resources.'
plans:
- name: ApogeoAPI Plans Pricing
  plan_count: 4
  slug: apogeoapi-plans-pricing
random_paper: 29
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 29.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.3
    catalog_earned_first_party: 12.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 25.7
  facets:
    access_clarity: 61.7
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 4.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apogeoapi/apogeoapi-2026-06-20T172303.png
security:
- kind: authentication
  name: ApogeoAPI Authentication
  slug: apogeoapi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ApogeoAPI Domain Security
  slug: apogeoapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apogeoapi
tags:
- Geocoding
- Public APIs
- Location Data
- Foreign Exchange
- REST API
website: https://apogeoapi.com
---
