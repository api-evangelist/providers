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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Loggi Agentic Access
  operation_count: 10
  slug: loggi-agentic-access
  summary_line: 10 operations · 7 acting
api_count: 17
apis:
- description: Loggi's REST integration platform for freight quotation, shipment creation (sync/async), label generation, package update/cancel, package details, real-time tracking, webhooks, integrator management a
  name: Loggi Platform API
  slug: loggi-platform-api
- baseURL: https://api.loggi.com
  baseurl_source: declared
  description: The DetailsAPI API from Loggi — 1 operation(s) for detailsapi.
  name: Loggi Details API
  slug: loggi-detailsapi-api
- baseURL: https://api.loggi.com
  baseurl_source: declared
  description: The DropoffLocationsAPI API from Loggi — 1 operation(s) for dropofflocationsapi.
  name: Loggi Dropoff Locations API
  slug: loggi-dropofflocationsapi-api
- baseURL: https://api.loggi.com
  baseurl_source: declared
  description: The IntegratorCompanyAPI API from Loggi — 1 operation(s) for integratorcompanyapi.
  name: Loggi Integrator Company API
  slug: loggi-integratorcompanyapi-api
- baseURL: https://api.loggi.com
  baseurl_source: declared
  description: The LabelAPI API from Loggi — 1 operation(s) for labelapi.
  name: Loggi Label API
  slug: loggi-labelapi-api
- baseURL: https://api.loggi.com
  baseurl_source: declared
  description: The PackageCancelAPI API from Loggi — 1 operation(s) for packagecancelapi.
  name: Loggi Package Cancel API
  slug: loggi-packagecancelapi-api
- baseURL: https://api.loggi.com
  baseurl_source: declared
  description: The PackageUpdateAPI API from Loggi — 1 operation(s) for packageupdateapi.
  name: Loggi Package Update API
  slug: loggi-packageupdateapi-api
- baseURL: https://api.loggi.com
  baseurl_source: declared
  description: The QuotationAPI API from Loggi — 1 operation(s) for quotationapi.
  name: Loggi Quotation API
  slug: loggi-quotationapi-api
- baseURL: https://api.loggi.com
  baseurl_source: declared
  description: The ShipmentAPI API from Loggi — 1 operation(s) for shipmentapi.
  name: Loggi Shipment API
  slug: loggi-shipmentapi-api
- baseURL: https://api.loggi.com
  baseurl_source: declared
  description: The TrackingAPI API from Loggi — 1 operation(s) for trackingapi.
  name: Loggi Tracking API
  slug: loggi-trackingapi-api
- baseURL: https://api.loggi.com
  baseurl_source: declared
  description: The OAuth2Token API from Loggi — 1 operation(s) for oauth2token.
  name: Loggi O Auth2 Token API
  slug: loggi-oauth2token-api
artifact_total: 34
asyncapis:
- description: ''
  name: Loggi Webhooks
  slug: loggi-webhooks
common:
- group: other
  href: https://artifacts.apis.io/loggi/capabilities/loggi-capability-edges.yml
  title: Loggi Business Capability Map
  type: CapabilityMap
  url: capabilities/loggi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/loggi/agentic-access/loggi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loggi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/loggi/rules/loggi-rules.yml
  title: ''
  type: Spectral
  url: rules/loggi-rules.yml
- group: design
  href: https://artifacts.apis.io/loggi/json-ld/loggi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loggi-context.jsonld
- group: design
  href: https://artifacts.apis.io/loggi/vocabulary/loggi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loggi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loggi/errors/loggi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loggi-problem-types.yml
- group: other
  href: https://artifacts.apis.io/loggi/hosts/loggi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loggi-hosts.yml
- group: build
  href: https://artifacts.apis.io/loggi/integrations/loggi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/loggi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/loggi/vendors/loggi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loggi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/loggi/scopes/loggi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/loggi-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.loggi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.loggi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.loggi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.loggi.com/reference/nossa-documenta%C3%A7%C3%A3o
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api.loggi.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://ajuda.loggi.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.loggi.com/contas/criar/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loggi.com/aviso-privacidade-clientes/
- group: agent
  href: https://artifacts.apis.io/loggi/llms/loggi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loggi-llms.txt
- group: agent
  href: https://artifacts.apis.io/loggi/well-known/loggi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loggi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/loggi/authentication/loggi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loggi-authentication.yml
- group: design
  href: https://artifacts.apis.io/loggi/conventions/loggi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loggi-conventions.yml
- group: design
  href: https://artifacts.apis.io/loggi/lifecycle/loggi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/loggi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/loggi/lifecycle/loggi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/loggi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/loggi/asyncapi/loggi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/loggi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/loggi/mcp/loggi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/loggi-mcp.yml
- group: design
  href: https://artifacts.apis.io/loggi/errors/loggi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/loggi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/loggi/conformance/loggi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loggi-conformance.yml
- group: design
  href: https://artifacts.apis.io/loggi/data-model/loggi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loggi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/loggi/security/loggi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loggi-domain-security.yml
- group: other
  href: https://artifacts.apis.io/loggi/privacy/loggi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loggi-privacy-policy.yml
created: '2026-07-17'
description: 'Loggi is the largest private shipping and last-mile logistics company in Brazil, operating its own delivery network across more than 4,000 municipalities. Loggi publishes a REST developer platform (docs.api.loggi.com) that lets partner platforms and integrators estimate freight prices and delivery times, create single or multiple shipments (synchronously or asynchronously), generate Loggi shipping labels, update or cancel packages, retrieve package details, track packages in real time, and receive delivery status updates via webhooks. Authentication is OAuth2 client-credentials style (client_id/client_secret exchanged for a JWT). Backed by Fifth Wall, GGV Capital and SoftBank Vision Fund. Sector: logistics.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loggi.png
json_schemas:
- name: ListDropoffLocationsRequest
  property_count: 11
  slug: loggi-list-dropoff-locations-request
- name: ListDropoffLocationsResponse
  property_count: 2
  slug: loggi-list-dropoff-locations-response
- name: QuoteRequest
  property_count: 3
  slug: loggi-quote-request
- name: QuoteResponse
  property_count: 1
  slug: loggi-quote-response
- name: ServiceAccountTokenRequest
  property_count: 2
  slug: loggi-service-account-token-request
- name: ServiceAccountTokenResponse
  property_count: 2
  slug: loggi-service-account-token-response
- name: v1CreateAsyncShipmentRequest
  property_count: 6
  slug: loggi-v1-create-async-shipment-request
- name: v1CreateAsyncShipmentResponse
  property_count: 1
  slug: loggi-v1-create-async-shipment-response
- name: v1CreateLabelRequest
  property_count: 5
  slug: loggi-v1-create-label-request
- name: v1CreateLabelResponse
  property_count: 2
  slug: loggi-v1-create-label-response
- name: v1IntegratorCompanyResponse
  property_count: 1
  slug: loggi-v1-integrator-company-response
- name: v1PackageCancelResponse
  property_count: 2
  slug: loggi-v1-package-cancel-response
- name: v1PackageDetailsResponse
  property_count: 1
  slug: loggi-v1-package-details-response
- name: v1PackageUpdateRequest
  property_count: 1
  slug: loggi-v1-package-update-request
- name: v1PackageUpdateResponse
  property_count: 2
  slug: loggi-v1-package-update-response
- name: v1TrackPackageTrackingCodeResponse
  property_count: 1
  slug: loggi-v1-track-package-tracking-code-response
jsonld:
- class_count: 30
  name: Loggi Context
  property_count: 89
  slug: loggi-context
layout: provider
modified: '2026-07-20'
name: Loggi
nav: Providers
network: true
overview: 'Loggi publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Details API, Dropoff Locations API, Integrator Company API, and 8 more. Tagged areas include Company, Logistics, Shipping, Last Mile Delivery, and Freight.


  The Loggi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Loggi''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, authentication, and 25 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Loggi API Rules
  rule_count: 16
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 3
  slug: loggi-rules
scopes:
- name: Loggi Scopes
  scope_count: 0
  slug: loggi-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.78
  coverage:
    artifact_dirs: 30
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 53.5
    discoverability: 78.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/loggi/loggi-2026-07-25T225453.png
security:
- kind: authentication
  name: Loggi Authentication
  slug: loggi-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Loggi Domain Security
  slug: loggi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: loggi
tags:
- Company
- Logistics
- Shipping
- Last Mile Delivery
- Freight
- Tracking
- Brazil
website: https://www.loggi.com/
---
