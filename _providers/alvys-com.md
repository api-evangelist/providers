---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 9
  name: Alvys Agentic Access
  operation_count: 153
  slug: alvys-com-agentic-access
  summary_line: 153 operations · 81 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Obtain an OAuth 2.0 access token for the Alvys Public API.
  name: Alvys Authentication API
  slug: alvys-com-authentication-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Search carrier settlement statements and retrieve a single statement by number.
  name: Alvys Carrier Settlement Statements API
  slug: alvys-com-carrier-settlement-statements-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read carrier records, search carriers, and manage carrier documents.
  name: Alvys Carriers API
  slug: alvys-com-carriers-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Create, read, update, delete, and search customer records.
  name: Alvys Customers API
  slug: alvys-com-customers-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Create one-time deductions and search or delete existing deduction records.
  name: Alvys Deductions API
  slug: alvys-com-deductions-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Dispatch preferences endpoints for reading dispatch rules and preferences.
  name: Alvys Dispatch Preferences API
  slug: alvys-com-dispatchpreferences-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Search driver settlement statements and retrieve a single statement by number.
  name: Alvys Driver Settlement Statements API
  slug: alvys-com-driver-settlement-statements-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: The Driver Settlements API from Alvys, for driver settlements.
  name: Alvys Driver Settlements API
  slug: alvys-com-driver-settlements-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read driver records, search drivers and driver events, and manage driver documents.
  name: Alvys Drivers API
  slug: alvys-com-drivers-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read and search fuel transactions.
  name: Alvys Fuel API
  slug: alvys-com-fuel-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read invoices, create carrier invoices, and record carrier and customer payments.
  name: Alvys Invoices API
  slug: alvys-com-invoices-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read, update, and search loads; manage load documents, notes, and custom references.
  name: Alvys Loads API
  slug: alvys-com-loads-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read and search company location details.
  name: Alvys Locations API
  slug: alvys-com-locations-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read and search maintenance records.
  name: Alvys Maintenance API
  slug: alvys-com-maintenance-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: List tenant custom reference definitions and create or update values on existing loads, stops, and trips.
  name: Alvys References API
  slug: alvys-com-references-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: List your company's subsidiaries and read a single subsidiary, so an integration can resolve a subsidiary id to a recognizable name.
  name: Alvys Subsidiaries API
  slug: alvys-com-subsidiaries-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Create, accept, reject, cancel, update, and search inbound EDI tenders.
  name: Alvys Tenders API
  slug: alvys-com-tenders-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read and search toll transactions.
  name: Alvys Tolls API
  slug: alvys-com-tolls-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Record an asset's current location or telemetry from a third-party source, such as an external ELD or a self-reporting vehicle.
  name: Alvys Tracking API
  slug: alvys-com-tracking-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read trailers, search trailer events, and manage trailer documents.
  name: Alvys Trailers API
  slug: alvys-com-trailers-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read and search trips; manage trip documents, stop appointments, arrivals, departures, and stop and trip custom references.
  name: Alvys Trips API
  slug: alvys-com-trips-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read trucks, search truck events, and manage truck documents.
  name: Alvys Trucks API
  slug: alvys-com-trucks-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: List and search users.
  name: Alvys Users API
  slug: alvys-com-users-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Read inbound and outbound visibility history and search outbound visibility errors.
  name: Alvys Visibility API
  slug: alvys-com-visibility-api
- baseURL: https://integrations.alvys.com
  baseurl_source: declared
  description: Create, read, update, delete, enable, disable, verify, test, and rotate secrets for webhook subscriptions; read event types, delivery logs, and health metrics.
  name: Alvys Webhooks API
  slug: alvys-com-webhooks-api
artifact_total: 46
common:
- group: agent
  href: https://artifacts.apis.io/alvys-com/agentic-access/alvys-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alvys-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/alvys-com/rate-limits/alvys-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alvys-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alvys-com/plans/alvys-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alvys-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alvys-com/rules/alvys-com-rules.yml
  title: ''
  type: Spectral
  url: rules/alvys-com-rules.yml
- group: design
  href: https://artifacts.apis.io/alvys-com/json-ld/alvys-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alvys-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/alvys-com/vocabulary/alvys-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alvys-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alvys-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alvys-com/data-model/alvys-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alvys-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/alvys-com/changelog/alvys-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alvys-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/alvys-com/conventions/alvys-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alvys-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/alvys-com/conventions/alvys-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alvys-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/alvys-com/sandbox/alvys-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alvys-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/alvys-com/scopes/alvys-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alvys-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/alvys-com/lifecycle/alvys-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/alvys-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alvys-com/lifecycle/alvys-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alvys-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alvys-com/errors/alvys-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alvys-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alvys-com/conformance/alvys-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alvys-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/alvys-com/overlays/alvys-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alvys-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/alvys-com/llms/alvys-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alvys-com-llms.txt
- group: build
  href: https://artifacts.apis.io/alvys-com/mcp/alvys-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/alvys-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alvys-com/mcp/alvys-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alvys-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/alvys-com/well-known/alvys-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alvys-com-security.txt
- group: auth
  href: https://artifacts.apis.io/alvys-com/well-known/alvys-com-releases-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alvys-com-releases-security.txt
- group: auth
  href: https://artifacts.apis.io/alvys-com/well-known/alvys-com-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alvys-com-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/alvys-com/well-known/alvys-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alvys-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/alvys-com/hosts/alvys-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alvys-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/alvys-com/integrations/alvys-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alvys-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alvys-com/vendors/alvys-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alvys-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alvys-com/authentication/alvys-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alvys-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alvys-com/security/alvys-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alvys-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alvys-com/security/alvys-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alvys-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alvys.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alvys.com/en/api/guides/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alvys.com/en/help
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alvys.com/en/api/guides/getting-started
- group: operate
  title: ''
  type: Support
  url: https://portal.alvys.com/en/
- group: operate
  title: ''
  type: Contact
  url: https://alvys.com/resources/contact
- group: company
  title: ''
  type: Blog
  url: https://alvys.com/resources/blog
- group: company
  title: ''
  type: Newsroom
  url: https://alvys.com/resources/news
- group: company
  title: ''
  type: Careers
  url: https://alvys.com/resources/careers
- group: operate
  title: ''
  type: ChangeLog
  url: https://releases.alvys.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://alvys.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.alvys.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alvys.com/
- group: auth
  title: ''
  type: Security
  url: https://alvys.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.alvys.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alvys.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alvys.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alvysinc
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.alvys.com/llms.txt
created: '2026-12-09'
description: Alvys, Inc. builds a cloud transportation management system (TMS) for trucking carriers, freight brokers and hybrid brokerages, covering dispatch, loads and trips, EDI, accounting, settlements, fleet assets and reporting. Alvys publishes a Public API secured with OAuth 2.0 client credentials, plus webhooks, an MCP integration guide and a changelog, so customers can integrate loads, tenders and operational data with their own systems.
image: https://cdn.prod.website-files.com/66e9003ba08889f442e3ceef/66e91c22be3791424f1d584c_company-logo.svg
json_schemas:
- name: Alvys.Models.Loads.LoadResponse
  property_count: 51
  slug: alvys-com-alvys-models-loads-load-response
- name: Alvys.Models.Trailers.TrailerCreateRequest
  property_count: 35
  slug: alvys-com-alvys-models-trailers-trailer-create-request
- name: Alvys.Models.Trailers.TrailerUpdateRequest
  property_count: 35
  slug: alvys-com-alvys-models-trailers-trailer-update-request
- name: Alvys.Models.Trips.TripDetailsResponse
  property_count: 38
  slug: alvys-com-alvys-models-trips-trip-details-response
- name: Alvys.Models.Trucks.TruckCreateRequest
  property_count: 39
  slug: alvys-com-alvys-models-trucks-truck-create-request
- name: Alvys.Models.Trucks.TruckUpdateRequest
  property_count: 39
  slug: alvys-com-alvys-models-trucks-truck-update-request
jsonld:
- class_count: 120
  name: Alvys Com Context
  property_count: 335
  slug: alvys-com-context
layout: provider
mcp_servers:
- description: Alvys-hosted remote MCP server that sits in front of the Alvys Public API as a governed, authenticated gateway (scope-checked tools, tenant isolation, per-token rate limiting, response size caps, audi
  name: Alvys MCP Server
  slug: alvys-mcp-server
modified: '2026-12-09'
name: Alvys
nav: Providers
network: true
overview: 'Alvys publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Authentication API, Carrier Settlement Statements API, Carriers API, and 22 more. Tagged areas include Company, Transportation Management System, Trucking, Freight Brokerage, and Logistics.


  The Alvys catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alvys'' developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, support, engineering blog, and 43 more developer resources.'
plans:
- name: Alvys Plans Pricing
  plan_count: 3
  slug: alvys-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Alvys Rate Limits
  slug: alvys-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Alvys API Rules
  rule_count: 61
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 11
  slug: alvys-com-rules
scopes:
- name: Alvys Scopes
  scope_count: 67
  slug: alvys-com-scopes
  summary_line: 67 scopes
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.75
      facet: regulatory
      mean: 15.1
      score: 46.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.47
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 70.7
    developer_ergonomics: 57.6
    discoverability: 86.7
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Alvys Authentication
  slug: alvys-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Alvys Domain Security
  slug: alvys-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Alvys Vulnerability Disclosure
  slug: alvys-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: dispatch-a-driver
  slug: alvys-com-dispatch-a-driver
  url: https://artifacts.apis.io/alvys-com/skills/alvys-com-dispatch-a-driver.md
- name: find-and-cover-a-load
  slug: alvys-com-find-and-cover-a-load
  url: https://artifacts.apis.io/alvys-com/skills/alvys-com-find-and-cover-a-load.md
- name: onboard-a-carrier
  slug: alvys-com-onboard-a-carrier
  url: https://artifacts.apis.io/alvys-com/skills/alvys-com-onboard-a-carrier.md
- name: reconcile-a-settlement
  slug: alvys-com-reconcile-a-settlement
  url: https://artifacts.apis.io/alvys-com/skills/alvys-com-reconcile-a-settlement.md
- name: track-a-shipment
  slug: alvys-com-track-a-shipment
  url: https://artifacts.apis.io/alvys-com/skills/alvys-com-track-a-shipment.md
slug: alvys-com
tags:
- Company
- Transportation Management System
- Trucking
- Freight Brokerage
- Logistics
- Dispatch
- EDI
- Software-as-a-Service
website: https://alvys.com
---
