---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 4
  name: Traqo Ocean Agentic Access
  operation_count: 50
  slug: traqocontainer-com-agentic-access
  summary_line: 50 operations · 16 acting · 4 human-in-the-loop
api_count: 5
apis:
- baseURL: https://traqocontainer.com/api/v1
  baseurl_source: declared
  description: Your plan, quota and billing cycle
  name: Traqo Ocean Account API
  slug: traqocontainer-com-account-api
- baseURL: https://traqocontainer.com/api/vizion
  baseurl_source: declared
  description: The Carriers API from Traqo Ocean, for carriers.
  name: Traqo Ocean Carriers API
  slug: traqocontainer-com-carriers-api
- baseURL: https://traqocontainer.com/api/searates
  baseurl_source: declared
  description: The Container API from Traqo Ocean, for container.
  name: Traqo Ocean Container API
  slug: traqocontainer-com-container-api
- baseURL: https://traqocontainer.com/api/v1
  baseurl_source: declared
  description: Port and trade disruptions — strikes, closures, canal delays, weather, surcharges
  name: Traqo Ocean Disruptions API
  slug: traqocontainer-com-disruptions-api
- baseURL: https://traqocontainer.com/api/searates
  baseurl_source: declared
  description: The History API from Traqo Ocean, for history.
  name: Traqo Ocean History API
  slug: traqocontainer-com-history-api
- baseURL: https://traqocontainer.com/api/searates
  baseurl_source: declared
  description: The Info API from Traqo Ocean, for info.
  name: Traqo Ocean Info API
  slug: traqocontainer-com-info-api
- baseURL: https://traqocontainer.com/api/project44
  baseurl_source: declared
  description: The Oauth2 API from Traqo Ocean, for oauth2.
  name: Traqo Ocean Oauth2 API
  slug: traqocontainer-com-oauth2-api
- baseURL: https://traqocontainer.com/api/v1
  baseurl_source: declared
  description: The Ocean API from Traqo Ocean, for ocean.
  name: Traqo Ocean Ocean API
  slug: traqocontainer-com-ocean-api
- baseURL: https://traqocontainer.com/api/v1
  baseurl_source: declared
  description: Port congestion analytics
  name: Traqo Ocean Ports API
  slug: traqocontainer-com-ports-api
- baseURL: https://traqocontainer.com/api/vizion
  baseurl_source: declared
  description: The References API from Traqo Ocean, for references.
  name: Traqo Ocean References API
  slug: traqocontainer-com-references-api
- baseURL: https://traqocontainer.com/api/searates
  baseurl_source: declared
  description: The Route API from Traqo Ocean, for route.
  name: Traqo Ocean Route API
  slug: traqocontainer-com-route-api
- baseURL: https://traqocontainer.com/api/v1
  baseurl_source: declared
  description: Public, revocable tracking links for your customers
  name: Traqo Ocean Sharing API
  slug: traqocontainer-com-sharing-api
- baseURL: https://traqocontainer.com/api/project44
  baseurl_source: declared
  description: The Shipments API from Traqo Ocean, for shipments.
  name: Traqo Ocean Shipments API
  slug: traqocontainer-com-shipments-api
- baseURL: https://traqocontainer.com/api/v1
  baseurl_source: declared
  description: Vessel position lookup
  name: Traqo Ocean Vessels API
  slug: traqocontainer-com-vessels-api
- baseURL: https://traqocontainer.com/api/v1
  baseurl_source: declared
  description: Sailing schedules
  name: Traqo Ocean Voyages API
  slug: traqocontainer-com-voyages-api
- baseURL: https://traqocontainer.com/api/searates
  baseurl_source: declared
  description: Supported carriers
  name: Traqo Ocean Reference API
  slug: traqocontainer-com-reference-api
- baseURL: https://traqocontainer.com/api/searates
  baseurl_source: declared
  description: Track containers, bills of lading and air waybills
  name: Traqo Ocean Tracking API
  slug: traqocontainer-com-tracking-api
artifact_total: 60
asyncapis:
- description: ''
  name: Traqocontainer Com Webhooks
  slug: traqocontainer-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/traqocontainer-com/agentic-access/traqocontainer-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traqocontainer-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/traqocontainer-com/rate-limits/traqocontainer-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/traqocontainer-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/traqocontainer-com/plans/traqocontainer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/traqocontainer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/rules/traqocontainer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/traqocontainer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/json-ld/traqocontainer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/traqocontainer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/vocabulary/traqocontainer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traqocontainer-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/traqocontainer-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/asyncapi/traqocontainer-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/traqocontainer-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/data-model/traqocontainer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traqocontainer-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/traqocontainer-com/changelog/traqocontainer-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/traqocontainer-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/conventions/traqocontainer-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/traqocontainer-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/conventions/traqocontainer-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/traqocontainer-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/traqocontainer-com/sandbox/traqocontainer-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/traqocontainer-com-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/traqocontainer-com/lifecycle/traqocontainer-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/traqocontainer-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/lifecycle/traqocontainer-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/traqocontainer-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/errors/traqocontainer-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/traqocontainer-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/errors/traqocontainer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traqocontainer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traqocontainer-com/conformance/traqocontainer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traqocontainer-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/traqocontainer-com/overlays/traqocontainer-com-project44-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/traqocontainer-com-project44-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/traqocontainer-com/llms/traqocontainer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traqocontainer-com-llms.txt
- group: build
  href: https://artifacts.apis.io/traqocontainer-com/mcp/traqocontainer-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/traqocontainer-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/traqocontainer-com/mcp/traqocontainer-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/traqocontainer-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/traqocontainer-com/well-known/traqocontainer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traqocontainer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/traqocontainer-com/hosts/traqocontainer-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/traqocontainer-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/traqocontainer-com/integrations/traqocontainer-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/traqocontainer-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/traqocontainer-com/vendors/traqocontainer-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/traqocontainer-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/traqocontainer-com/authentication/traqocontainer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traqocontainer-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/traqocontainer-com/security/traqocontainer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traqocontainer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traqocontainer.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://traqocontainer.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://traqocontainer.com/developer
- group: docs
  title: ''
  type: APIReference
  url: https://traqocontainer.com/developer/reference/list-carriers
- group: start
  title: ''
  type: GettingStarted
  url: https://traqocontainer.com/container-tracking-api
- group: company
  title: ''
  type: Blog
  url: https://traqocontainer.com/blogs
- group: operate
  title: ''
  type: ChangeLog
  url: https://traqocontainer.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://traqocontainer.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://traqocontainer.com/status
- group: operate
  title: ''
  type: HelpCenter
  url: https://traqocontainer.com/help
- group: operate
  title: ''
  type: Support
  url: https://traqocontainer.com/support
- group: start
  title: ''
  type: Login
  url: https://traqocontainer.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sites.google.com/view/traqotermsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sites.google.com/view/traqo-privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/traqo-ocean/traqo-ocean-api
- group: agent
  title: ''
  type: LLMsTxt
  url: https://traqocontainer.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/traqo-io/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@traqo_io
created: '2026-12-24'
description: Traqo Ocean tracks ocean shipments by container number or bill of lading number across major shipping lines, detecting the carrier from the number and reporting milestones, vessel, ETA and arrival, with email alerts on changes. It offers a web app with bulk upload and a REST API with webhooks, plus endpoints compatible with SeaRates, ShipsGo, project44 and Vizion integrations. Traqo Ocean is operated by Traqo, Inc., the company behind the Traqo.ai transportation management platform.
image: https://traqocontainer.com/og-image.png
json_schemas:
- name: CarrierCandidate
  property_count: 5
  slug: traqocontainer-com-carrier-candidate
- name: Carrier
  property_count: 3
  slug: traqocontainer-com-carrier
- name: ContainerRow
  property_count: 7
  slug: traqocontainer-com-container-row
- name: Created
  property_count: 2
  slug: traqocontainer-com-created
- name: DescribeShipmentResponse
  property_count: 8
  slug: traqocontainer-com-describe-shipment-response
- name: Disruption
  property_count: 13
  slug: traqocontainer-com-disruption
- name: EventRow
  property_count: 10
  slug: traqocontainer-com-event-row
- name: HistoryByIdSuccessOK
  property_count: 3
  slug: traqocontainer-com-history-by-id-success-ok
- name: HistorySuccessOK
  property_count: 3
  slug: traqocontainer-com-history-success-ok
- name: Message
  property_count: 1
  slug: traqocontainer-com-message
- name: Meta
  property_count: 2
  slug: traqocontainer-com-meta
- name: Metadata
  property_count: 4
  slug: traqocontainer-com-metadata
- name: OAuth2Token
  property_count: 3
  slug: traqocontainer-com-oauth2-token
- name: OceanCarrier
  property_count: 3
  slug: traqocontainer-com-ocean-carrier
- name: OceanShipmentListItem
  property_count: 15
  slug: traqocontainer-com-ocean-shipment-list-item
- name: OceanShipment
  property_count: 17
  slug: traqocontainer-com-ocean-shipment
- name: OceanShipmentShort
  property_count: 4
  slug: traqocontainer-com-ocean-shipment-short
- name: PortDwell
  property_count: 12
  slug: traqocontainer-com-port-dwell
- name: Reference
  property_count: 23
  slug: traqocontainer-com-reference
- name: RouteWithAisSuccessOK
  property_count: 3
  slug: traqocontainer-com-route-with-ais-success-ok
- name: ShipmentEventHistory
  property_count: 6
  slug: traqocontainer-com-shipment-event-history
- name: ShipmentPositionHistory
  property_count: 2
  slug: traqocontainer-com-shipment-position-history
- name: TerminalRecord
  property_count: 14
  slug: traqocontainer-com-terminal-record
- name: TrackedShipmentHistory
  property_count: 7
  slug: traqocontainer-com-tracked-shipment-history
- name: TrackedShipment
  property_count: 7
  slug: traqocontainer-com-tracked-shipment
- name: TrackingByAnyNumberSuccessOK
  property_count: 3
  slug: traqocontainer-com-tracking-by-any-number-success-ok
- name: TrackingByContainerNumberSuccessOK
  property_count: 3
  slug: traqocontainer-com-tracking-by-container-number-success-ok
- name: TrackingByReferenceNumberSuccessOK
  property_count: 3
  slug: traqocontainer-com-tracking-by-reference-number-success-ok
- name: Update
  property_count: 8
  slug: traqocontainer-com-update
jsonld:
- class_count: 71
  name: Traqocontainer Com Context
  property_count: 227
  slug: traqocontainer-com-context
layout: provider
mcp_servers:
- description: Traqo Ocean runs a remote, read-only MCP server over Streamable HTTP (stateless, no SSE transport). Tools are scoped to the caller's own organisation. Clients connect either by signing in to Traqo (OA
  name: Traqo Ocean MCP Server
  slug: traqo-ocean-mcp-server
modified: '2026-12-24'
name: Traqo Ocean
nav: Providers
network: true
overview: 'Traqo Ocean publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Carriers API, Container API, and 14 more. Tagged areas include Company, Container Tracking, Ocean Freight, Logistics, and Shipping.


  The Traqo Ocean catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Traqo Ocean''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 39 more developer resources.'
plans:
- name: Traqo Ocean Plans Pricing
  plan_count: 5
  slug: traqocontainer-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 12
  name: Traqo Ocean Rate Limits
  slug: traqocontainer-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Traqo Ocean API Rules
  rule_count: 64
  severity_counts:
    error: 43
    hint: 0
    info: 11
    warn: 10
  slug: traqocontainer-com-rules
scopes:
- name: Traqo Ocean Scopes
  scope_count: 0
  slug: traqocontainer-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 73.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 67.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.96
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 79.1
    developer_ergonomics: 69.2
    discoverability: 80.0
    operational_transparency: 71.4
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
      callable: 94.1
      derived: 0
      marker_coverage: 64.7
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Traqo Ocean Authentication
  slug: traqocontainer-com-authentication
  summary_line: apiKey/http/oauth2 · 7 schemes
- kind: domain-security
  name: Traqo Ocean Domain Security
  slug: traqocontainer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: manage-shipment
  slug: traqocontainer-com-manage-shipment
  url: https://artifacts.apis.io/traqocontainer-com/skills/traqocontainer-com-manage-shipment.md
- name: monitor-shipments
  slug: traqocontainer-com-monitor-shipments
  url: https://artifacts.apis.io/traqocontainer-com/skills/traqocontainer-com-monitor-shipments.md
- name: port-and-vessel-intel
  slug: traqocontainer-com-port-and-vessel-intel
  url: https://artifacts.apis.io/traqocontainer-com/skills/traqocontainer-com-port-and-vessel-intel.md
- name: track-container
  slug: traqocontainer-com-track-container
  url: https://artifacts.apis.io/traqocontainer-com/skills/traqocontainer-com-track-container.md
slug: traqocontainer-com
tags:
- Company
- Container Tracking
- Ocean Freight
- Logistics
- Shipping
- Bill of Lading
- Supply Chain Visibility
- Webhook
website: https://traqocontainer.com
---
