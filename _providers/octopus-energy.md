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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Octopus Energy Agentic Access
  operation_count: 13
  slug: octopus-energy-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- description: The Octopus Energy developer portal exposes a Kraken-backed REST API alongside the public GraphQL surface. The REST API is generated from an OpenAPI specification published in the developer portal Ref
  name: Octopus Energy Kraken REST API
  slug: octopus-energy-kraken-rest-api
- description: The Octopus Energy GraphQL API is the primary Kraken interface for partner and customer-facing integrations. A single /v1/graphql/ endpoint exposes queries and mutations grouped into API Collections b
  name: Octopus Energy Kraken GraphQL API
  slug: octopus-energy-kraken-graphql-api
- baseURL: https://api.octopus.energy/v1/
  baseurl_source: declared
  description: Half-hourly smart-meter consumption readings.
  name: Octopus Energy Consumption API
  phrasing_intents:
  - id: listElectricityConsumption
    intent: List half-hourly electricity consumption
    question: How much electricity did my smart meter use each half-hour?
  - id: listGasConsumption
    intent: List half-hourly gas consumption
    question: How much gas did my smart meter use each half-hour?
  phrasing_ops: 2
  slug: octopus-energy-consumption-api
- baseURL: https://api.octopus.energy/v1/
  baseurl_source: declared
  description: Electricity meter points (MPAN) and registered meters.
  name: Octopus Energy ElectricityMeterPoints API
  phrasing_intents:
  - id: getElectricityMeterPoint
    intent: Get an electricity meter point
    question: Which GSP region is a given electricity meter point in?
  phrasing_ops: 1
  slug: octopus-energy-electricitymeterpoints-api
- baseURL: https://api.octopus.energy/v1/
  baseurl_source: declared
  description: Electricity tariff unit rates and standing charges.
  name: Octopus Energy ElectricityTariffs API
  phrasing_intents:
  - id: listElectricityStandardUnitRates
    intent: List half-hourly electricity unit rates
    question: What is the half-hourly unit rate for a tariff like Agile Octopus?
  - id: listElectricityStandingCharges
    intent: List electricity standing charges
    question: What standing charge does a tariff have?
  - id: listElectricityDayUnitRates
    intent: List daytime electricity unit rates
    question: What is the daytime unit rate for a tariff?
  - id: listElectricityNightUnitRates
    intent: List nighttime electricity unit rates
    question: What is the nighttime unit rate for a tariff?
  phrasing_ops: 4
  slug: octopus-energy-electricitytariffs-api
- baseURL: https://api.octopus.energy/v1/
  baseurl_source: declared
  description: Gas meter points (MPRN) and registered meters.
  name: Octopus Energy GasMeterPoints API
  phrasing_intents:
  - id: getGasMeterPoint
    intent: Get a gas meter point
    question: What is the gas meter point reference number for my gas meter?
  phrasing_ops: 1
  slug: octopus-energy-gasmeterpoints-api
- baseURL: https://api.octopus.energy/v1/
  baseurl_source: declared
  description: Gas tariff unit rates and standing charges.
  name: Octopus Energy GasTariffs API
  phrasing_intents:
  - id: listGasStandardUnitRates
    intent: List gas standard unit rates
    question: What does a gas tariff charge per kWh?
  - id: listGasStandingCharges
    intent: List gas standing charges
    question: What is the daily standing charge on a gas tariff?
  phrasing_ops: 2
  slug: octopus-energy-gastariffs-api
- baseURL: https://api.octopus.energy/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: UK industry references such as grid supply points.
  name: Octopus Energy Industry API
  phrasing_intents:
  - id: listGridSupplyPoints
    intent: Find grid supply points for a postcode
    question: Which grid supply point does a UK postcode resolve to?
  phrasing_ops: 1
  slug: octopus-energy-industry-api
- baseURL: https://api.octopus.energy/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: Octopus Energy product catalog and tariff lookups.
  name: Octopus Energy Products API
  phrasing_intents:
  - id: listProducts
    intent: List energy products
    question: Which Octopus Energy products are available right now?
  - id: getProduct
    intent: Get an energy product and its tariffs
    question: What tariffs does a specific product include?
  phrasing_ops: 2
  slug: octopus-energy-products-api
artifact_total: 51
collections:
- collection_type: open
  name: Octopus Energy Public Consumption API
  slug: open-octopus-energy-consumption-api
- collection_type: open
  name: Octopus Energy Public Consumption ElectricityMeterPoints API
  slug: open-octopus-energy-electricitymeterpoints-api
- collection_type: open
  name: Octopus Energy Public Consumption ElectricityTariffs API
  slug: open-octopus-energy-electricitytariffs-api
- collection_type: open
  name: Octopus Energy Public Consumption GasMeterPoints API
  slug: open-octopus-energy-gasmeterpoints-api
- collection_type: open
  name: Octopus Energy Public Consumption GasTariffs API
  slug: open-octopus-energy-gastariffs-api
- collection_type: open
  name: Octopus Energy Public Consumption Industry API
  slug: open-octopus-energy-industry-api
- collection_type: open
  name: Octopus Energy Public Consumption Products API
  slug: open-octopus-energy-products-api
- collection_type: open
  name: Octopus Energy Public API
  slug: open-octopus-energy-public-api
common:
- group: operate
  href: https://artifacts.apis.io/octopus-energy/changelog/octopus-energy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/octopus-energy-changelog.yml
- group: design
  href: https://artifacts.apis.io/octopus-energy/rules/octopus-energy-rules.yml
  title: ''
  type: Spectral
  url: rules/octopus-energy-rules.yml
- group: design
  href: https://artifacts.apis.io/octopus-energy/rules/octopus-energy-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/octopus-energy-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/octopus-energy/vocabulary/octopus-energy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/octopus-energy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/octopus-energy/data-model/octopus-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/octopus-energy-data-model.yml
- group: design
  href: https://artifacts.apis.io/octopus-energy/conformance/octopus-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octopus-energy-conformance.yml
- group: other
  href: https://artifacts.apis.io/octopus-energy/overlays/octopus-energy-consumption-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/octopus-energy-consumption-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/octopus-energy/well-known/octopus-energy-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/octopus-energy-www-security.txt
- group: auth
  href: https://artifacts.apis.io/octopus-energy/well-known/octopus-energy-kraken-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/octopus-energy-kraken-security.txt
- group: agent
  href: https://artifacts.apis.io/octopus-energy/well-known/octopus-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octopus-energy-well-known.yml
- group: other
  href: https://artifacts.apis.io/octopus-energy/hosts/octopus-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octopus-energy-hosts.yml
- group: build
  href: https://artifacts.apis.io/octopus-energy/integrations/octopus-energy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/octopus-energy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/octopus-energy/vendors/octopus-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/octopus-energy-vendors.yml
- group: build
  href: https://artifacts.apis.io/octopus-energy/packages/octopus-energy-packages.yml
  title: ''
  type: Packages
  url: packages/octopus-energy-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://octopus.energy/policies/terms-of-use/
- group: start
  title: ''
  type: Login
  url: https://octopus.energy/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://octopus.energy/blog/intelligent-go-faqs/octopus-charge-setup/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/octopus-energy/overview
- group: company
  title: ''
  type: Website
  url: https://octopus.energy
- group: other
  href: https://artifacts.apis.io/octopus-energy/capabilities/octopus-energy-capability-edges.yml
  title: Octopus Energy Business Capability Map
  type: CapabilityMap
  url: capabilities/octopus-energy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/octopus-energy/agentic-access/octopus-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/octopus-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/octopus-energy/security/octopus-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/octopus-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/octopus-energy/security/octopus-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octopus-energy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/octopus-energy/authentication/octopus-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octopus-energy-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://octopus.energy
- group: start
  title: Octopus Energy Developer Portal
  type: Portal
  url: https://developer.octopus.energy/
- group: docs
  title: Octopus Energy Public API Docs
  type: Documentation
  url: https://developer.octopus.energy/docs/api/
- group: docs
  title: Kraken REST API Docs
  type: Documentation
  url: https://developer.octopus.energy/rest/
- group: docs
  title: Kraken GraphQL API Docs
  type: Documentation
  url: https://developer.octopus.energy/graphql/
- group: operate
  title: API Announcements
  type: ChangeLog
  url: https://developer.octopus.energy/announcements/
- group: start
  title: Developer Portal Login
  type: Signup
  url: https://developer.octopus.energy/auth/login/
- group: start
  title: My Octopus Account
  type: Signup
  url: https://octopus.energy/dashboard/
- group: operate
  title: API Information FAQ
  type: Support
  url: https://octopus.energy/help-and-faqs/articles/api-information/
- group: auth
  title: Security at Octopus Energy
  type: Security
  url: https://octopus.energy/help-and-faqs/articles/security-at-octopus-energy/
- group: docs
  title: Policies
  type: Documentation
  url: https://octopus.energy/policies/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://octopus.energy/privacy/
- group: company
  title: Octopus Energy Blog
  type: Blog
  url: https://octopus.energy/blog/
- group: company
  title: Press
  type: Press
  url: https://octopus.energy/press/
- group: company
  title: Careers
  type: Careers
  url: https://octopus.energy/careers/
- group: company
  title: About Us
  type: AboutUs
  url: https://octopus.energy/about-us/
- group: operate
  title: Contact Us
  type: ContactUs
  url: https://octopus.energy/contact-us/
- group: start
  title: Kraken Technologies
  type: Portal
  url: https://kraken.tech/
- group: company
  title: Kraken News
  type: Blog
  url: https://kraken.tech/news
- group: docs
  title: Kraken Customer Management
  type: Documentation
  url: https://kraken.tech/customer-management
- group: docs
  title: Kraken Residential Flexibility
  type: Documentation
  url: https://kraken.tech/residential-flexibility
- group: docs
  title: Kraken Field Operations
  type: Documentation
  url: https://kraken.tech/field-operations
- group: docs
  title: Kraken Infrastructure Flexibility
  type: Documentation
  url: https://kraken.tech/infrastructure-flexibility
- group: docs
  title: Octopus Agile
  type: Documentation
  url: https://octopus.energy/agile/
- group: docs
  title: Octopus Tracker
  type: Documentation
  url: https://octopus.energy/smart/tracker/
- group: docs
  title: Intelligent Octopus Go
  type: Documentation
  url: https://octopus.energy/smart/intelligent-octopus-go/
- group: docs
  title: Octopus Electroverse
  type: Documentation
  url: https://octopus.energy/electric-vehicles/electroverse/
- group: docs
  title: Cosy Octopus (Heat Pumps)
  type: Documentation
  url: https://octopus.energy/heat-pumps/
- group: docs
  title: Octopus Electric Vehicles
  type: Documentation
  url: https://octopusev.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/octoenergy
- group: build
  title: Octopus Energy Public Conventions
  type: Tools
  url: https://github.com/octoenergy/public-conventions
- group: build
  title: xocto - Python/Django Utilities from Kraken Technologies
  type: SDKs
  url: https://github.com/octoenergy/xocto
- group: build
  title: Octopus Energy Japan API Example
  type: CodeExamples
  url: https://github.com/octoenergy/oejp-api-example
- group: build
  title: octotools - UK Energy Market Utilities
  type: Tools
  url: https://github.com/octoenergy/octotools
- group: build
  title: Tech Zero Hackathon 2024
  type: CodeExamples
  url: https://github.com/octoenergy/techzero-hackathon-2024
- group: build
  title: timeserio - Time Series Models
  type: Tools
  url: https://github.com/octoenergy/timeserio
- group: build
  title: Terraform Provider for Split Policies
  type: Tools
  url: https://github.com/octoenergy/terraform-provider-splitpolicies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/octopus-energy
- group: company
  title: Kraken Technologies LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/krakentech
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/octopus_energy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@OctopusEnergy
- group: commercial
  href: https://artifacts.apis.io/octopus-energy/plans/octopus-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octopus-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/octopus-energy/rate-limits/octopus-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/octopus-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/octopus-energy/finops/octopus-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/octopus-energy-finops.yml
- group: other
  href: https://artifacts.apis.io/octopus-energy/privacy/octopus-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/octopus-energy-privacy-policy.yml
created: '2026-05-25T00:00:00.000Z'
description: Octopus Energy is a UK-founded retail energy supplier and the parent of Kraken Technologies, the AI-powered energy operating system that runs both Octopus and many of the world's largest utilities. Octopus operates a free, open REST API at api.octopus.energy/v1/ that exposes the full UK product catalog, electricity and gas tariff pricing (including the half-hourly wholesale-linked Agile Octopus and Tracker tariffs), meter-point details, half-hourly smart-meter consumption, and industry grid supply points. The Kraken developer portal at developer.octopus.energy adds a second REST surface generated from an OpenAPI spec plus a GraphQL API at /v1/graphql/ with API Collections grouping partner-facing queries and mutations for accounts, ledgers, billing, smart meters, EV charging, heat pumps, batteries, and Intelligent Octopus dispatch. Through Kraken Technologies the same platform powers 90M+ customer accounts at EDF, E.ON, Origin Energy, Tokyo Gas, Plentitude, National Grid, Severn
  Trent, and other utilities in 30 countries — making Octopus one of the most consequential open and programmable surfaces in retail energy.
examples:
- key_count: 4
  name: Octopus Energy List Electricity Consumption Example
  slug: octopus-energy-list-electricity-consumption-example
- key_count: 4
  name: Octopus Energy List Electricity Standard Unit Rates Example
  slug: octopus-energy-list-electricity-standard-unit-rates-example
- key_count: 4
  name: Octopus Energy List Products Example
  slug: octopus-energy-list-products-example
features:
- Public REST API at api.octopus.energy/v1/ — open product catalog, electricity/gas tariffs, meter points, half-hourly consumption, and industry grid supply points
- HTTP Basic authentication with a per-customer API key for account, meter-point, and consumption endpoints; products and tariffs endpoints are open and unauthenticated
- Half-hourly Agile Octopus and 30-minute Octopus Tracker pricing endpoints for wholesale-linked smart tariffs that publish 16-48 hours of forward unit rates
- Industry grid supply points lookup so consumers can resolve the correct distribution region from a postcode
- JSON request/response over HTTPS with cursor-style pagination on collection endpoints
- Half-hourly smart-meter consumption pulls for electricity (MPAN + serial number) and gas (MPRN + serial number)
- Kraken developer portal at developer.octopus.energy with REST API Reference generated from an OpenAPI specification
- Kraken developer portal GraphQL API at /v1/graphql/ with introspection, API Collections, and a public changelog
- API Collections that group GraphQL queries and mutations by feature — accounts, ledgers, billing, smart meters, half-hourly consumption, EV charging, heat pumps, batteries, Octopus Electroverse
- Intelligent Octopus dispatch schedules exposed via GraphQL for partners to read EV-charging and heat-pump optimization windows
- Public conventions repository documenting Octopus Energy's internal Python and Django style guide
- xocto open-source Python/Django utility library from Kraken Technologies — typed money, ranges, settlement periods, and event sourcing primitives
- oejp-api-example reference application showing how to consume the Octopus Energy Japan API
- octotools Python utilities for the UK energy market — DNO/GSP lookups and tariff parsing helpers
- Kraken Technologies SaaS platform powering 90M+ customer accounts across EDF, E.ON, Origin Energy, Tokyo Gas, Plentitude, Severn Trent, National Grid, and other partners in 30 countries
- Kraken product suites — Customer Management, Residential Flexibility, Field Operations, Infrastructure Flexibility — covering retail energy, water, and telecom utilities
- Domain coverage for electricity and gas retail, electric vehicles via Octopus Electroverse, heat pumps via Cosy Octopus, solar, batteries, and tariff-aware smart device control
- UK-first API surface with parallel Octopus Energy Japan, Australia, New Zealand, Germany, France, Italy, Spain, and United States deployments via the same Kraken platform
finops:
- has_sources: false
  method: generated
  name: Octopus Energy Finops
  primary_unit: ''
  service_category: ''
  slug: octopus-energy-finops
  template: true
graphqls:
- description: The Octopus Energy GraphQL API is the primary Kraken interface for partner and customer-facing integrations. A single /v1/graphql/ endpoint exposes queries and mutations grouped into API Collections b
  name: Octopus Energy GraphQL API
  slug: octopus-energy-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/octopus-energy.png
json_schemas:
- name: OctopusEnergyConsumptionReading
  property_count: 3
  slug: octopus-energy-consumption
- name: OctopusEnergyProduct
  property_count: 15
  slug: octopus-energy-product
jsonld:
- class_count: 31
  name: Octopus Energy Context
  property_count: 0
  slug: octopus-energy-context
layout: provider
modified: '2026-09-16'
name: Octopus Energy
nav: Providers
network: true
overview: 'Octopus Energy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Consumption API, ElectricityMeterPoints API, ElectricityTariffs API, and 6 more. Tagged areas include Energy, Electricity, Gas, Renewable Energy, and Smart Meter.


  The Octopus Energy catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Octopus Energy''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, signup flow, support, and 62 more developer resources.'
plans:
- name: Octopus Energy Plans Pricing
  plan_count: 2
  slug: octopus-energy-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: Octopus Energy Rate Limits
  slug: octopus-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Octopus Energy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: octopus-energy-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Octopus Energy API Rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 2
  slug: octopus-energy-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 13.2
      score: 26.6
      weight: 0.15
    base: 47.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.75
  coverage:
    artifact_dirs: 36
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 66.8
    developer_ergonomics: 41.9
    discoverability: 69.6
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/octopus-energy/octopus-energy-2026-06-20T190615.png
security:
- kind: authentication
  name: Octopus Energy Authentication
  slug: octopus-energy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Octopus Energy Domain Security
  slug: octopus-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Octopus Energy Vulnerability Disclosure
  slug: octopus-energy-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: octopus-energy
tags:
- Energy
- Electricity
- Gas
- Renewable Energy
- Smart Meter
- Tariffs
- Kraken
- United Kingdom
- DER
- Electric Vehicles
- Heat Pumps
- Solar
- Battery
- Utilities
website: https://octopus.energy
---
