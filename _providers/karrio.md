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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Karrio Agentic Access
  operation_count: 80
  slug: karrio-agentic-access
  summary_line: 80 operations · 47 acting
api_count: 1
apis:
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio shipping address. You can retrieve all addresses related to your Karrio account. Address objects are linked to your shipment history, and can be used for rec
  name: Karrio Addresses API
  slug: karrio-addresses-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: API authentication resources.
  name: Karrio Auth API
  slug: karrio-auth-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio batch operation. You can retrieve all batch operations historically for your Karrio account.
  name: Karrio Batches API
  slug: karrio-batches-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio carrier extension. You can retrieve all supported carrier extensions available.
  name: Karrio Carriers API
  slug: karrio-carriers-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio carrier connections. You can retrieve all carrier connections available to your account. The `carrier_id` is a friendly name you assign to your connection.
  name: Karrio Connections API
  slug: karrio-connections-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio document upload record. A Document upload record keep traces of shipping trade documents uploaded to carriers to fast track customs and border processing.
  name: Karrio Documents API
  slug: karrio-documents-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: 'This is an object representing your Karrio manifest details. Some carriers require manifests to be created after labels are generated. A manifest is a summary of all the shipments that are being sent '
  name: Karrio Manifests API
  slug: karrio-manifests-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio order. You can create Karrio orders to organize your shipments and ship line items separately.
  name: Karrio Orders API
  slug: karrio-orders-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio shipping parcel. Parcel objects are linked to your shipment history, and can be used for recurring shipping using the same packaging.
  name: Karrio Parcels API
  slug: karrio-parcels-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio pickup booking. You can retrieve all pickup booked historically for your Karrio account shipments.
  name: Karrio Pickups API
  slug: karrio-pickups-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: In some scenarios, all we need is to send request to a carrier using the Karrio unified API. The Proxy API comes handy for that as it turn Karrio into a simple middleware that converts and validate yo
  name: Karrio Proxy API
  slug: karrio-proxy-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio shipment. A Shipment guides you through process of preparing and purchasing a label for an order. A Shipment transitions through multiple statuses throughout
  name: Karrio Shipments API
  slug: karrio-shipments-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio shipment tracker. A shipment tracker is an object attached to a shipment by it's tracking number. The tracker provide the latest tracking status and events a
  name: Karrio Trackers API
  slug: karrio-trackers-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio webhook. You can configure webhook endpoints via the API to be notified about events happen in your Karrio account.
  name: Karrio Webhooks API
  slug: karrio-webhooks-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: The Karrio API API from Karrio — 1 operation(s) for karrio api.
  name: Karrio Karrio API
  slug: karrio-karrio-api-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: The References API from Karrio — 1 operation(s) for references.
  name: Karrio References API
  slug: karrio-references-api
artifact_total: 32
asyncapis:
- description: ''
  name: Karrio Webhooks
  slug: karrio-webhooks
common:
- group: other
  href: https://artifacts.apis.io/karrio/capabilities/karrio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/karrio-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/karrio/scopes/karrio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/karrio-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://karrio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://karrio.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://karrio.io/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://karrio.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/karrioapi
- group: operate
  title: ''
  type: Support
  url: https://github.com/orgs/karrioapi/discussions
- group: commercial
  title: ''
  type: Pricing
  url: https://karrio.io/platform
- group: commercial
  title: ''
  type: TermsOfService
  url: https://karrio.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://karrio.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/karrioapi
- group: docs
  href: https://artifacts.apis.io/karrio/openapi/_original/karrio-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/karrio-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/karrio/graphql/karrio-graphql-schema.json
  title: ''
  type: GraphQL
  url: graphql/karrio-graphql-schema.json
- group: other
  href: https://artifacts.apis.io/karrio/overlays/karrio-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/karrio-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/karrio/packages/karrio-packages.yml
  title: ''
  type: Packages
  url: packages/karrio-packages.yml
- group: build
  href: https://artifacts.apis.io/karrio/packages/karrio-packages.yml
  title: ''
  type: SDKs
  url: packages/karrio-packages.yml
- group: build
  href: https://artifacts.apis.io/karrio/cli/karrio-cli.yml
  title: ''
  type: CLI
  url: cli/karrio-cli.yml
- group: design
  href: https://artifacts.apis.io/karrio/components/karrio-components.yml
  title: ''
  type: Components
  url: components/karrio-components.yml
- group: agent
  href: https://artifacts.apis.io/karrio/mcp/karrio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/karrio-mcp.yml
- group: build
  href: https://artifacts.apis.io/karrio/mcp/karrio-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/karrio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/karrio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/karrio/llms/karrio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karrio-llms.txt
- group: design
  href: https://artifacts.apis.io/karrio/asyncapi/karrio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/karrio-webhooks.yml
- group: design
  href: https://artifacts.apis.io/karrio/conventions/karrio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/karrio-conventions.yml
- group: design
  href: https://artifacts.apis.io/karrio/data-model/karrio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/karrio-data-model.yml
- group: design
  href: https://artifacts.apis.io/karrio/errors/karrio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/karrio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/karrio/lifecycle/karrio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/karrio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/karrio/changelog/karrio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/karrio-changelog.yml
- group: start
  href: https://artifacts.apis.io/karrio/sandbox/karrio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/karrio-sandbox.yml
- group: design
  href: https://artifacts.apis.io/karrio/conformance/karrio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/karrio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/karrio/security/karrio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/karrio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/karrio/security/karrio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/karrio-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/karrio/plans/karrio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/karrio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/karrio/rate-limits/karrio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/karrio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/karrio/finops/karrio-finops.yml
  title: ''
  type: FinOps
  url: finops/karrio-finops.yml
- group: agent
  href: https://artifacts.apis.io/karrio/agentic-access/karrio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/karrio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/karrio/security/karrio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karrio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/karrio/authentication/karrio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/karrio-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/karrio/terms/karrio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/karrio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/karrio/privacy/karrio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/karrio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/karrio/eligibility/karrio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/karrio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/karrio/data-license/karrio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/karrio-data-license.yml
created: '2024-03-30'
description: Karrio is an open-source, headless multi-carrier shipping platform for developers and logistics teams. Its unified REST API and GraphQL management API abstract more than thirty carrier integrations behind one resource-oriented interface covering live rating, label generation and purchase, package tracking, pickups, manifests, orders, customs documents and webhooks. Karrio can be self-hosted from the Apache-2.0 source, run as the managed Karrio Platform, or embedded and white-labelled under a commercial license.
finops:
- has_sources: true
  method: derived
  name: Karrio Finops
  primary_unit: subscription
  service_category: ''
  slug: karrio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/karrio.png
layout: provider
mcp_servers:
- description: 'Karrio ships a first-party MCP server, @karrio/mcp, that exposes its multi-carrier shipping surface to MCP clients. It is a local server: it runs on the operator''s machine (stdio) or as a self-run Str'
  name: Karrio MCP Server
  slug: karrio-mcp-server
modified: '2026-09-16'
name: Karrio
nav: Providers
network: true
overview: 'Karrio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Addresses API, Auth API, Batches API, and 13 more. Tagged areas include Shipping, Logistics, Label Generation, Package Tracking, and Carrier.


  The Karrio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Karrio''s developer surface includes documentation, API reference, engineering blog, support, pricing, CLI, changelog, and 36 more developer resources.'
plans:
- name: Karrio Plans Pricing
  plan_count: 3
  slug: karrio-plans-pricing
- name: Karrio Price Estimates
  plan_count: 0
  slug: karrio-price-estimates
random_paper: 4
rate_limits:
- limit_count: 0
  name: Karrio Rate Limits
  slug: karrio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Karrio API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 12
  slug: karrio-rules
scopes:
- name: Karrio Scopes
  scope_count: 3
  slug: karrio-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 20.4
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.78
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -9.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 60.1
    developer_ergonomics: 41.3
    discoverability: 65.0
    operational_transparency: 35.7
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 33.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: falling
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/karrio/karrio-2026-06-20T183922.png
security:
- kind: authentication
  name: Karrio Authentication
  slug: karrio-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Karrio Domain Security
  slug: karrio-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Karrio Vulnerability Disclosure
  slug: karrio-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: karrio-quote-and-buy-a-label
  slug: karrio-quote-and-buy-a-label
- name: karrio-schedule-pickup-and-close-the-day
  slug: karrio-schedule-pickup-and-close-the-day
- name: karrio-subscribe-to-shipping-events
  slug: karrio-subscribe-to-shipping-events
- name: karrio-track-a-package
  slug: karrio-track-a-package
slug: karrio
tags:
- Shipping
- Logistics
- Label Generation
- Package Tracking
- Carrier
- Fulfillment
- Open Source
- Multi-Carrier
- Ratings
- Webhook
website: https://karrio.io/
---
