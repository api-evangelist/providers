---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Einride Agentic Access
  operation_count: 14
  slug: einride-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 4
apis:
- baseURL: https://api.saga.einride.tech
  baseurl_source: declared
  description: The BookingService API from Einride — 7 operation(s) for bookingservice.
  name: Einride BookingService API
  slug: einride-bookingservice-api
- baseURL: https://api.saga.einride.tech
  baseurl_source: declared
  description: The ShipmentService API from Einride — 6 operation(s) for shipmentservice.
  name: Einride ShipmentService API
  slug: einride-shipmentservice-api
- baseURL: https://api.saga.einride.tech
  baseurl_source: declared
  description: Authentication service.
  name: Einride Authentication Service API
  slug: einride-authentication-service-api
artifact_total: 28
collections:
- collection_type: open
  name: 'Einride Extend: Authentication AuthenticationService API'
  slug: open-einride-authenticationservice-api
- collection_type: open
  name: 'Einride Extend: Authentication AuthenticationService BookingService API'
  slug: open-einride-bookingservice-api
- collection_type: open
  name: 'Einride Extend: Authentication AuthenticationService ShipmentService API'
  slug: open-einride-shipmentservice-api
common:
- group: design
  href: https://artifacts.apis.io/einride/rules/einride-rules.yml
  title: ''
  type: Spectral
  url: rules/einride-rules.yml
- group: design
  href: https://artifacts.apis.io/einride/json-ld/einride-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/einride-context.jsonld
- group: design
  href: https://artifacts.apis.io/einride/vocabulary/einride-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/einride-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/einride/hosts/einride-hosts.yml
  title: ''
  type: Hosts
  url: hosts/einride-hosts.yml
- group: build
  href: https://artifacts.apis.io/einride/integrations/einride-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/einride-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/einride/vendors/einride-vendors.yml
  title: ''
  type: Vendors
  url: vendors/einride-vendors.yml
- group: build
  href: https://artifacts.apis.io/einride/packages/einride-packages.yml
  title: ''
  type: SDKs
  url: packages/einride-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.einride.tech/press
- group: other
  href: https://artifacts.apis.io/einride/capabilities/einride-capability-edges.yml
  title: Einride Business Capability Map
  type: CapabilityMap
  url: capabilities/einride-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/einride/overlays/einride-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/einride-auth-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/einride/extend/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/einride/extend/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/einride/extend/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/einride/extend/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/einride/extend/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/einride/agentic-access/einride-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/einride-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/einride/authentication/einride-authentication.yml
  title: ''
  type: Authentication
  url: authentication/einride-authentication.yml
- group: design
  href: https://artifacts.apis.io/einride/conventions/einride-conventions.yml
  title: ''
  type: Conventions
  url: conventions/einride-conventions.yml
- group: design
  href: https://artifacts.apis.io/einride/errors/einride-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/einride-problem-types.yml
- group: design
  href: https://artifacts.apis.io/einride/data-model/einride-data-model.yml
  title: ''
  type: DataModel
  url: data-model/einride-data-model.yml
- group: design
  href: https://artifacts.apis.io/einride/lifecycle/einride-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/einride-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/einride/changelog/einride-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/einride-changelog.yml
- group: design
  href: https://artifacts.apis.io/einride/conformance/einride-conformance.yml
  title: ''
  type: Conformance
  url: conformance/einride-conformance.yml
- group: build
  href: https://artifacts.apis.io/einride/packages/einride-packages.yml
  title: ''
  type: Packages
  url: packages/einride-packages.yml
- group: build
  href: https://artifacts.apis.io/einride/cli/einride-cli.yml
  title: ''
  type: CLI
  url: cli/einride-cli.yml
- group: design
  href: https://artifacts.apis.io/einride/components/einride-components.yml
  title: ''
  type: Components
  url: components/einride-components.yml
- group: agent
  href: https://artifacts.apis.io/einride/mcp/einride-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/einride-mcp.yml
- group: agent
  href: https://artifacts.apis.io/einride/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/einride/well-known/einride-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/einride-well-known.yml
- group: auth
  href: https://artifacts.apis.io/einride/well-known/einride-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/einride-security.txt
- group: auth
  href: https://artifacts.apis.io/einride/security/einride-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/einride-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.einride.tech/security/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/einride/security/einride-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/einride-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://extend.saga.einride.tech
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/einride/extend/blob/master/docs/apis.md
- group: docs
  title: ''
  type: APIReference
  url: https://extend.saga.einride.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/einride
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/einride/extend
- group: company
  title: ''
  type: Blog
  url: https://einride.engineering/blog
- group: start
  title: ''
  type: SignUp
  url: https://forms.gle/Sn3CYSgUgJbJE78X9
- group: operate
  title: ''
  type: Support
  url: https://www.einride.tech/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.einride.tech/privacy/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.einride.tech/
- group: other
  href: https://artifacts.apis.io/einride/privacy/einride-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/einride-privacy-policy.yml
created: '2026-07-17'
description: Einride is a Swedish freight technology company delivering an end-to-end platform for electric and autonomous road freight, combining purpose-built autonomous trucks, electric vehicles, smart charging, and the Saga operating software. Its developer-facing product, Einride Extend, exposes open, resource-oriented APIs (designed with Google AIP) over both gRPC and HTTP for booking truck tours and creating, releasing, and tracking shipments. The Extend APIs are alpha (v1beta1) and offered to select developers during an early-access phase, with a saga CLI, Buf Schema Registry proto module, and React UI component library. Einride serves customers including PepsiCo, Heineken, and DP World across Europe, the US, and the Middle East.
image: https://raw.githubusercontent.com/einride/extend/master/docs/img/header.png
json_schemas:
- name: bookv1beta1Unit
  property_count: 9
  slug: einride-bookv1beta1-unit
- name: Shipment service type
  property_count: 0
  slug: einride-shipment-service
- name: TourPreliminaryShipment
  property_count: 3
  slug: einride-tour-preliminary-shipment
- name: TourStop
  property_count: 7
  slug: einride-tour-stop
- name: v1beta1Address
  property_count: 12
  slug: einride-v1beta1-address
- name: v1beta1ExchangeSecretRequest
  property_count: 2
  slug: einride-v1beta1-exchange-secret-request
- name: v1beta1ExchangeSecretResponse
  property_count: 2
  slug: einride-v1beta1-exchange-secret-response
- name: v1beta1ListShipmentsResponse
  property_count: 3
  slug: einride-v1beta1-list-shipments-response
- name: v1beta1ListToursResponse
  property_count: 3
  slug: einride-v1beta1-list-tours-response
- name: v1beta1SearchToursResponse
  property_count: 3
  slug: einride-v1beta1-search-tours-response
- name: v1beta1Shipment
  property_count: 23
  slug: einride-v1beta1-shipment
- name: v1beta1Tour
  property_count: 15
  slug: einride-v1beta1-tour
- name: Holds vehicle information
  property_count: 3
  slug: einride-v1beta1-vehicle
jsonld:
- class_count: 29
  name: Einride Context
  property_count: 71
  slug: einride-context
layout: provider
modified: '2026-07-19'
name: Einride
nav: Providers
network: true
overview: 'Einride publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: BookingService API, ShipmentService API, and Authentication Service API. Tagged areas include Company, Sustainable Transport, Freight, Logistics, and Autonomous Vehicles.


  The Einride catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Einride''s developer surface includes authentication, changelog, CLI, documentation, API reference, engineering blog, signup flow, and 37 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Einride API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 4
  slug: einride-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.11
      facet: regulatory
      mean: 15.1
      score: 29.2
      weight: 0.15
    - against: base
      contribution: 3.76
      facet: open_source
      score: 79.7
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.25
  coverage:
    artifact_dirs: 43
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 45.9
    discoverability: 80.4
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  open_source:
    applies: true
    score: 79.7
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/einride/einride-2026-07-25T213026.png
security:
- kind: authentication
  name: Einride Authentication
  slug: einride-authentication
  summary_line: bearer · 1 scheme
- kind: domain-security
  name: Einride Domain Security
  slug: einride-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Einride Vulnerability Disclosure
  slug: einride-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: authenticate-with-einride-extend
  slug: einride-authenticate
  url: https://artifacts.apis.io/einride/skills/einride-authenticate.md
- name: book-and-confirm-a-truck-tour
  slug: einride-book-truck-tour
  url: https://artifacts.apis.io/einride/skills/einride-book-truck-tour.md
- name: create-release-and-track-a-shipment
  slug: einride-create-and-track-shipment
  url: https://artifacts.apis.io/einride/skills/einride-create-and-track-shipment.md
slug: einride
tags:
- Company
- Sustainable Transport
- Freight
- Logistics
- Autonomous Vehicles
- Electric Vehicles
- Shipping
- gRPC
- Sweden
website: https://www.einride.tech/
---
