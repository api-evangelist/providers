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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Itron Agentic Access
  operation_count: 13
  slug: itron-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- description: Partner-gated platform for building purpose-built applications that execute on Itron-DI-enabled electric meters at the grid edge. Itron describes DI as moving "grid analysis, decision-making and contr
  name: Itron Distributed Intelligence (DI) Platform
  slug: itron-distributed-intelligence-di-platform
- description: The IC platform combines Itron's IPv6-enabled RF mesh Network Platform with a Control Platform that manages the lifecycle of connected devices. Itron describes it as "an open, standards-based IPv6-ena
  name: Itron Intelligent Connectivity (IC) Platform
  slug: itron-intelligent-connectivity-ic-platform
- description: REST-based OData 4.0 query API exposing the Itron Analytics data warehouse for Itron Enterprise Edition / IA Platform tenants. Authentication uses a JWT obtained from the Itron Identity Service with a
  name: Itron Analytics Data Warehouse API
  slug: itron-analytics-data-warehouse-api
- description: REST/JSON API that enables utility customer portals to enroll consumers into Distributed Intelligence (DI) programs by forwarding requests into the Itron Enterprise Application Center (EAC) and orches
  name: Itron Third-Party Gateway API
  slug: itron-third-party-gateway-api
- description: Legacy web-service surface for Itron Enterprise Edition (IEE) Meter Data Management. Documented as a mix of WCF services (with annotated WSDL and XSD files shipped in the installation's `bin\ServiceMe
  name: Itron IEE Web Services
  slug: itron-iee-web-services
- description: Itron describes Consumer Energy Stream as a data product that allows electricity meter consumption data "from a consumer's meter to stream to an Itron-authenticated receiver over the consumer's intern
  name: Itron Consumer Energy Stream (CES) API
  slug: itron-consumer-energy-stream-ces-api
- description: GenX is the marketing umbrella under which Itron positions next-generation grid-edge solutions for developer partners; Starfish Studio is a related sandbox/prototyping surface for IoT solution builder
  name: Itron GenX / Starfish Studio
  slug: itron-genx-starfish-studio
- baseURL: https://partner.itron.com/
  baseurl_source: declared
  description: Reusable sensor-shape templates for devices.
  name: Itron Device Templates API
  slug: itron-device-templates-api
- baseURL: https://partner.itron.com/
  baseurl_source: declared
  description: Device registration, lookup, and querying.
  name: Itron Devices API
  slug: itron-devices-api
- baseURL: https://partner.itron.com/
  baseurl_source: declared
  description: Time-series sensor observation ingest and query.
  name: Itron Observations API
  slug: itron-observations-api
- baseURL: https://partner.itron.com/
  baseurl_source: declared
  description: OAuth 2.0 token issuance for browser-suitable, short-lived bearer tokens.
  name: Itron Tokens API
  slug: itron-tokens-api
artifact_total: 34
collections:
- collection_type: open
  name: Itron Starfish Data Platform Device Templates API
  slug: open-itron-device-templates-api
- collection_type: open
  name: Itron Starfish Data Platform Device Templates Devices API
  slug: open-itron-devices-api
- collection_type: open
  name: Itron Starfish Data Platform Device Templates Observations API
  slug: open-itron-observations-api
- collection_type: open
  name: Itron Starfish Data Platform Device Templates Tokens API
  slug: open-itron-tokens-api
- collection_type: open
  name: Itron Starfish Data Platform API
  slug: open-starfish-data-platform
common:
- group: company
  title: ''
  type: Website
  url: https://www.itron.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/silverspringnetworks/starfish-js/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/silverspringnetworks/starfish-js/releases
- group: agent
  href: https://artifacts.apis.io/itron/agentic-access/itron-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/itron-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/itron/security/itron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itron-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/itron/authentication/itron-authentication.yml
  title: ''
  type: Authentication
  url: authentication/itron-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://na.itron.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://na.itron.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.itrontotal.com/
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://customer.itron.com/
- group: start
  title: ''
  type: Signup
  url: https://partner.itron.com/flow/af4b0f91-1acd-4c07-9425-7fb4c31ac22b
- group: auth
  title: ''
  type: Authentication
  url: https://docs.itrontotal.com/IAPlatform/Cloud/AdminPortal/help/Content/DataWarehouseAPI.htm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silverspringnetworks
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/silverspringnetworks/starfish-js
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/silverspringnetworks/developer_program
- group: company
  title: ''
  type: Blog
  url: https://na.itron.com/w
- group: company
  title: ''
  type: Newsroom
  url: https://na.itron.com/na/company/newsroom
- group: company
  title: ''
  type: Partners
  url: https://na.itron.com/partners
- group: other
  title: ''
  type: Customers
  url: https://na.itron.com/who-we-serve
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/itron-inc/
- group: other
  title: ''
  type: X
  url: https://twitter.com/ItronInc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/itroninc
- group: other
  title: ''
  type: Glossary
  url: https://apps.itron.com/ItronGlossary/
- group: company
  title: ''
  type: Investors
  url: https://investors.itron.com/
- group: commercial
  href: https://artifacts.apis.io/itron/plans/itron-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/itron-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/itron/rate-limits/itron-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/itron-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/itron/finops/itron-finops.yml
  title: ''
  type: FinOps
  url: finops/itron-finops.yml
- group: design
  href: https://artifacts.apis.io/itron/vocabulary/itron-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/itron-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/itron/json-ld/itron-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/itron-context.jsonld
created: '2026-05-22'
description: 'Itron, Inc. (NASDAQ: ITRI) is a Liberty Lake, Washington–based industrial technology company providing smart-meter, grid-edge, and IoT infrastructure to electric, gas, and water utilities and cities. Itron''s self-described mission is "Creating a more resourceful world" and the company reports 7,700+ customers in 100+ countries with 310M+ communicating endpoints delivered and 112M+ endpoints under management. The Itron developer surface is partner-gated rather than self-serve, centered on three platform families: (1) Distributed Intelligence (DI) — purpose-built apps that run at the grid edge on Itron smart meters; (2) Intelligent Connectivity (IC) — an IPv6/RF-mesh network platform (Itron Networks, formerly Cisco IoT FAN); and (3) the Starfish / Itron Networked Solutions Data Platform — a REST API + JavaScript SDK for device management and observation data, inherited from the Silver Spring Networks acquisition. A separate Data Warehouse OData API serves the Itron Analytics
  product, a Third-Party Gateway REST API bridges utility customer portals into DI enrollment, and legacy IEE web services (WCF/SOAP) and Consumer Energy Stream (CES) APIs document the Itron Enterprise Edition stack. Public OpenAPI/AsyncAPI artifacts are not published — access to specs, SDKs, and sandboxes is brokered through partner.itron.com after program acceptance. The developer.itron.com hostname now redirects to na.itron.com/developers/.'
examples:
- key_count: 3
  name: Starfish Device Template Example
  slug: starfish-device-template-example
- key_count: 1
  name: Starfish List Devices Example
  slug: starfish-list-devices-example
- key_count: 4
  name: Starfish Post Observation Example
  slug: starfish-post-observation-example
- key_count: 2
  name: Starfish Query Observations Example
  slug: starfish-query-observations-example
- key_count: 2
  name: Starfish Token Request Example
  slug: starfish-token-request-example
finops:
- has_sources: false
  method: generated
  name: Itron Finops
  primary_unit: ''
  service_category: ''
  slug: itron-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/api-evangelist-icon.jpg
json_schemas:
- name: Itron Starfish Device
  property_count: 6
  slug: starfish-device
- name: Itron Starfish Device Template
  property_count: 3
  slug: starfish-device-template
- name: Itron Starfish Observation
  property_count: 4
  slug: starfish-observation
json_structures:
- name: Starfish Data Platform Structure
  property_count: 0
  slug: starfish-data-platform-structure
jsonld:
- class_count: 29
  name: Itron Context
  property_count: 0
  slug: itron-context
layout: provider
modified: '2026-05-23'
name: Itron
nav: Providers
network: true
overview: 'Itron publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Device Templates API, Devices API, Observations API, and 8 more. Tagged areas include Itron, Utilities, Smart Meter, Smart Grid, and Smart Cities.


  The Itron catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Itron''s developer surface includes authentication, developer portal, documentation, signup flow, engineering blog, YouTube channel, and 23 more developer resources.'
plans:
- name: Itron Plans Pricing
  plan_count: 4
  slug: itron-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Itron Rate Limits
  slug: itron-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Itron — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: itron-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Itron — starfish data platform rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: starfish-data-platform-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 13.2
      score: 9.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.78
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 62.9
    developer_ergonomics: 47.6
    discoverability: 67.9
    operational_transparency: 26.2
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/itron/itron-2026-06-20T183633.png
security:
- kind: authentication
  name: Itron Authentication
  slug: itron-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Itron Domain Security
  slug: itron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: itron
tags:
- Itron
- Utilities
- Smart Meter
- Smart Grid
- Smart Cities
- IoT
- Energy
- Water
- Gas
- Electricity
- Distributed Intelligence
- Grid Edge
- AMI
- AMR
- RF Mesh
- IPv6
- OData
- Industrial IoT
- Fortune 1000
- NASDAQ ITRI
website: https://www.itron.com/
---
