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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Alkax Agentic Access
  operation_count: 34
  slug: alkax-io-agentic-access
  summary_line: 34 operations · 23 acting
api_count: 2
apis:
- baseURL: https://api.alkax.io
  baseurl_source: declared
  description: The Alkax.Api API from Alkax, for alkax.api.
  name: Alkax Alkax.Api API
  slug: alkax-io-alkax-api-api
- baseURL: https://api.alkax.io
  baseurl_source: declared
  description: The Delivery Developer API API from Alkax, for delivery developer api.
  name: Alkax Delivery Developer API
  slug: alkax-io-delivery-developer-api-api
- baseURL: https://api.alkax.io
  baseurl_source: declared
  description: The Delivery Intelligence - Merchant API API from Alkax, for delivery intelligence - merchant api.
  name: Alkax Delivery Intelligence - Merchant API
  slug: alkax-io-delivery-intelligence-merchant-api-api
- baseURL: https://api.alkax.io
  baseurl_source: declared
  description: The Delivery Returns API API from Alkax, for delivery returns api.
  name: Alkax Delivery Returns API
  slug: alkax-io-delivery-returns-api-api
- baseURL: https://api.alkax.io
  baseurl_source: declared
  description: The Developer Sandbox API from Alkax, for developer sandbox.
  name: Alkax Developer Sandbox API
  slug: alkax-io-developer-sandbox-api
- baseURL: https://api.alkax.io
  baseurl_source: declared
  description: The Digital Address Network API from Alkax, for digital address network.
  name: Alkax Digital Address Network API
  slug: alkax-io-digital-address-network-api
- baseURL: https://api.alkax.io
  baseurl_source: declared
  description: The ReturnProofAssetEndpoints API from Alkax, for returnproofassetendpoints.
  name: Alkax Return Proof Asset Endpoints API
  slug: alkax-io-returnproofassetendpoints-api
artifact_total: 24
asyncapis:
- description: ''
  name: Alkax Io Webhooks
  slug: alkax-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/alkax-io/agentic-access/alkax-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alkax-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/alkax-io/rate-limits/alkax-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alkax-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alkax-io/plans/alkax-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alkax-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alkax-io/rules/alkax-io-rules.yml
  title: ''
  type: Spectral
  url: rules/alkax-io-rules.yml
- group: design
  href: https://artifacts.apis.io/alkax-io/json-ld/alkax-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alkax-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/alkax-io/vocabulary/alkax-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alkax-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alkax-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alkax-io/asyncapi/alkax-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alkax-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/alkax-io/data-model/alkax-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alkax-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/alkax-io/conventions/alkax-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alkax-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/alkax-io/conventions/alkax-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alkax-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/alkax-io/sandbox/alkax-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alkax-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/alkax-io/lifecycle/alkax-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alkax-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alkax-io/errors/alkax-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/alkax-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/alkax-io/errors/alkax-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alkax-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alkax-io/conformance/alkax-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alkax-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/alkax-io/overlays/alkax-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alkax-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/alkax-io/mcp/alkax-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alkax-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alkax-io/mcp/alkax-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alkax-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/alkax-io/hosts/alkax-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alkax-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/alkax-io/integrations/alkax-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alkax-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alkax-io/vendors/alkax-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alkax-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/alkax-io/packages/alkax-io-packages.yml
  title: ''
  type: SDKs
  url: packages/alkax-io-packages.yml
- group: build
  href: https://artifacts.apis.io/alkax-io/packages/alkax-io-packages.yml
  title: ''
  type: Packages
  url: packages/alkax-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/alkax-io/authentication/alkax-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alkax-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alkax-io/security/alkax-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alkax-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alkax.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://alkax.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alkax.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alkax.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alkax.io/getting-started/overview
- group: start
  title: ''
  type: Quickstart
  url: https://docs.alkax.io/getting-started/api-quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://alkax.io/plans
- group: operate
  title: ''
  type: Support
  url: https://alkax.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alkax.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alkax.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://alkax.io/privacy
created: '2026-12-24'
description: Alkax is a digital addressing network for places that are difficult to describe with street names alone, combining precise coordinates and Plus Codes with local knowledge such as names, landmarks, photos and trust signals. Its Developer Platform exposes server-to-server APIs for digital address search, verification and Address Passports, Alkax Grid encode/decode, Delivery Intelligence address confirmations, delivery and return lifecycle events, and a deterministic Sandbox, with SDKs for .NET, Python and Node.js and a local read-only MCP server.
image: https://alkax.io/og-image.svg
json_schemas:
- name: DeliveryProofResponse
  property_count: 13
  slug: alkax-io-delivery-proof-response
- name: DeliveryResponse
  property_count: 15
  slug: alkax-io-delivery-response
- name: MerchantConfirmationResponse
  property_count: 18
  slug: alkax-io-merchant-confirmation-response
- name: RecipientReturnRequestView
  property_count: 13
  slug: alkax-io-recipient-return-request-view
- name: ReturnResponse
  property_count: 17
  slug: alkax-io-return-response
- name: SubmitReturnProofRequest
  property_count: 12
  slug: alkax-io-submit-return-proof-request
jsonld:
- class_count: 67
  name: Alkax Io Context
  property_count: 138
  slug: alkax-io-context
layout: provider
mcp_servers:
- description: Official local, read-only Model Context Protocol server for Alkax digital addresses -- search addresses, verify Plus Codes, retrieve public Address Passports, encode/decode Alkax Grid references and r
  name: Alkax MCP server
  slug: alkax-mcp-server
modified: '2026-12-24'
name: Alkax
nav: Providers
network: true
overview: 'Alkax publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Alkax.Api API, Delivery Developer API, Delivery Intelligence - Merchant API, and 4 more. Tagged areas include Addressing, Geocoding, Plus Codes, Delivery, and Logistics.


  The Alkax catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Alkax''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, quickstart, pricing, and 30 more developer resources.'
plans:
- name: Alkax Plans Pricing
  plan_count: 5
  slug: alkax-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Alkax Rate Limits
  slug: alkax-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Alkax API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 4
  slug: alkax-io-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.52
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 69.2
    discoverability: 65.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Alkax Authentication
  slug: alkax-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Alkax Domain Security
  slug: alkax-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: alkax-confirm-delivery-address
  slug: alkax-io-confirm-delivery-address
  url: https://artifacts.apis.io/alkax-io/skills/alkax-io-confirm-delivery-address.md
- name: alkax-find-and-verify-address
  slug: alkax-io-find-and-verify-address
  url: https://artifacts.apis.io/alkax-io/skills/alkax-io-find-and-verify-address.md
slug: alkax-io
tags:
- Addressing
- Geocoding
- Plus Codes
- Delivery
- Logistics
- Returns
- Africa
- MCP
website: https://alkax.io/
---
