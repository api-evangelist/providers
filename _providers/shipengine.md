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
    auth_clarity: bearer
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 1
  name: ShipEngine Agentic Access
  operation_count: 143
  slug: shipengine-agentic-access
  summary_line: 143 operations · 82 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: For additional information about the ShipEngine account.
  name: ShipEngine Account API
  slug: shipengine-account-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: No matter your shipping volume, failed deliveries and address change surcharges cut into your bottom line and damage perception with customers. Our address validation services ensure your packages mak
  name: ShipEngine Addresses API
  slug: shipengine-addresses-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: batches
  name: ShipEngine Batches API
  slug: shipengine-batches-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: 'A carrier account is a connection to a shipping carrier that allows you to create labels, track packages, and more. You can connect your own carrier accounts to ShipEngine, or use one of our built-in '
  name: ShipEngine Carrier Accounts API
  slug: shipengine-carrier-accounts-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: carriers
  name: ShipEngine Carriers API
  slug: shipengine-carriers-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Configure the shipping options your buyers see at checkout and calculate live shipping rates for a cart. A **checkout rates configuration** groups one or more **delivery options** (for example, `live_
  name: ShipEngine Checkout Rates API
  slug: shipengine-checkout-rates-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Predict delivery dates for carrier and service combinations on a lane, using ShipStation's delivery prediction model instead of the estimate quoted by the carrier.
  name: ShipEngine Delivery Predictions API
  slug: shipengine-delivery-predictions-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Document Upload lets you submit self-prepared customs paperwork — such as Pro Forma Invoices, USMCA forms (for example, the USMCA Certification of Origin), and other supporting documents — directly to
  name: ShipEngine Documents API
  slug: shipengine-documents-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: downloads
  name: ShipEngine Downloads API
  slug: shipengine-downloads-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Quote, book, track, and manage less-than-truckload (LTL) freight shipments through a freight provider connected to your account.
  name: ShipEngine Freight API
  slug: shipengine-freight-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: insurance
  name: ShipEngine Insurance API
  slug: shipengine-insurance-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Print shipping labels for any of the top global carriers in minutes—instead of weeks. Simply connect your existing carrier accounts in the API dashboard, and then begin creating labels.
  name: ShipEngine Labels API
  slug: shipengine-labels-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Create mailing labels for USPS including NetStamps, mail labels, and envelopes.
  name: ShipEngine Mailing API
  slug: shipengine-mailing-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: manifests
  name: ShipEngine Manifests API
  slug: shipengine-manifests-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Scheduled package pickups
  name: ShipEngine Package Pickups API
  slug: shipengine-package-pickups-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: custom package types
  name: ShipEngine Package Types API
  slug: shipengine-package-types-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Manage rate shoppers. Rate shoppers define carrier service collections and rules for automatic rate selection when purchasing labels. Includes both default strategies (cheapest, fastest, best_value) a
  name: ShipEngine Rate Shoppers API
  slug: shipengine-rate-shoppers-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Make sure you ship as cost-effectively as possible by quickly comparing rates using the ShipEngine Rates API. As long as you have the carrier connected to your account, you'll be able to see and compa
  name: ShipEngine Rates API
  slug: shipengine-rates-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Service points allow customers to pick up their packages at convenient locations.
  name: ShipEngine Service Points API
  slug: shipengine-service-points-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Shipments are at the center of the ShipEngine API. A shipment is the first step in creating a shipping label, or creating a manifest. It's also essential for getting shipping rates.
  name: ShipEngine Shipments API
  slug: shipengine-shipments-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: tags
  name: ShipEngine Tags API
  slug: shipengine-tags-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Manage authentication tokens for secure API access.
  name: ShipEngine Tokens API
  slug: shipengine-tokens-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Track packages across any of our 20+ supported carrier accounts and create tracking events to keep your customers up-to-date. Easily integrate real-time tracking information for shipments into your ap
  name: ShipEngine Tracking API
  slug: shipengine-tracking-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: warehouses
  name: ShipEngine Warehouses API
  slug: shipengine-warehouses-api
- baseURL: https://api.shipengine.com
  baseurl_source: declared
  description: Webhooks are a powerful feature of ShipEngine that can save you from sending repeated polling requests to check on the state of something. With webhooks, ShipEngine will automatically contact your ser
  name: ShipEngine Webhooks API
  slug: shipengine-webhooks-api
artifact_total: 40
asyncapis:
- description: ''
  name: Shipengine Webhooks
  slug: shipengine-webhooks
common:
- group: other
  href: https://artifacts.apis.io/shipengine/capabilities/shipengine-capability-edges.yml
  title: ShipEngine Business Capability Map
  type: CapabilityMap
  url: capabilities/shipengine-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shipengine/agentic-access/shipengine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipengine-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/shipengine/rules/shipengine-rules.yml
  title: ''
  type: Spectral
  url: rules/shipengine-rules.yml
- group: design
  href: https://artifacts.apis.io/shipengine/json-ld/shipengine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shipengine-context.jsonld
- group: design
  href: https://artifacts.apis.io/shipengine/vocabulary/shipengine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipengine-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shipengine/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shipengine/asyncapi/shipengine-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shipengine-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shipengine/data-model/shipengine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipengine-data-model.yml
- group: design
  href: https://artifacts.apis.io/shipengine/components/shipengine-components.yml
  title: ''
  type: Components
  url: components/shipengine-components.yml
- group: operate
  href: https://artifacts.apis.io/shipengine/changelog/shipengine-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shipengine-changelog.yml
- group: design
  href: https://artifacts.apis.io/shipengine/conventions/shipengine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shipengine-conventions.yml
- group: start
  href: https://artifacts.apis.io/shipengine/sandbox/shipengine-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shipengine-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/shipengine/authentication/shipengine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipengine-authentication.yml
- group: operate
  href: https://artifacts.apis.io/shipengine/lifecycle/shipengine-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/shipengine-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shipengine/lifecycle/shipengine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shipengine-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shipengine/errors/shipengine-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipengine-error-codes.yml
- group: design
  href: https://artifacts.apis.io/shipengine/errors/shipengine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipengine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shipengine/conformance/shipengine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipengine-conformance.yml
- group: other
  href: https://artifacts.apis.io/shipengine/overlays/shipengine-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shipengine-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/shipengine/llms/shipengine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipengine-llms.txt
- group: build
  href: https://artifacts.apis.io/shipengine/mcp/shipengine-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/shipengine-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shipengine/mcp/shipengine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shipengine-mcp.yml
- group: other
  href: https://artifacts.apis.io/shipengine/hosts/shipengine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipengine-hosts.yml
- group: build
  href: https://artifacts.apis.io/shipengine/integrations/shipengine-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/shipengine-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shipengine/vendors/shipengine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipengine-vendors.yml
- group: build
  href: https://artifacts.apis.io/shipengine/packages/shipengine-packages.yml
  title: ''
  type: Packages
  url: packages/shipengine-packages.yml
- group: auth
  href: https://artifacts.apis.io/shipengine/security/shipengine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipengine-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShipEngine
- group: company
  title: ''
  type: Website
  url: https://www.shipengine.com/
- group: commercial
  href: https://artifacts.apis.io/shipengine/plans/shipengine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipengine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shipengine/rate-limits/shipengine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipengine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shipengine/finops/shipengine-finops.yml
  title: ''
  type: FinOps
  url: finops/shipengine-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.shipengine.com/integrations/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.shipstation.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shipstation.com/apis/shipengine/docs/getting-started/get-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shipstation.com/apis/shipengine/docs/getting-started/get-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shipstation.com/apis/shipengine/openapi
- group: start
  title: ''
  type: Sandbox
  url: https://docs.shipstation.com/apis/shipengine/docs/getting-started/sandbox
- group: build
  title: ''
  type: SDKs
  url: https://docs.shipstation.com/apis/shipengine/docs/getting-started/tools
- group: build
  title: ''
  type: Postman
  url: https://docs.shipstation.com/apis/shipengine/docs/reference/postman
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.shipstation.com/apis/release-notes
- group: operate
  title: ''
  type: Support
  url: https://help.shipengine.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shipengine.com/
- group: company
  title: ''
  type: Blog
  url: https://www.shipstation.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shipengine.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.shipengine.com/signup/
- group: start
  title: ''
  type: Login
  url: https://dashboard.shipengine.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shipstation.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shipstation.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.shipstation.com/press/
created: '2026-05-08'
description: ShipEngine, an Auctane company now documented as the ShipStation API (formerly ShipEngine), is a REST shipping API for rate shopping, label generation, package tracking, address validation, batches, manifests and order-source connections across major carriers such as USPS, UPS and FedEx. Its base URL is https://api.shipengine.com/v1, with a sandbox environment, SDKs, Postman collections and webhooks documented at docs.shipstation.com; www.shipengine.com now redirects to shipstation.com.
finops:
- has_sources: true
  method: generated
  name: ShipEngine Finops
  primary_unit: ''
  service_category: Shipping
  slug: shipengine-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shipengine.png
json_schemas:
- name: Index
  property_count: 0
  slug: index
jsonld:
- class_count: 120
  name: Shipengine Context
  property_count: 279
  slug: shipengine-context
layout: provider
mcp_servers:
- description: ShipEngine documentation is published on docs.shipstation.com (ShipEngine is part of ShipStation/Auctane). The provider documents a remote "ShipStation Documentation MCP" server at https://docs.shipst
  name: ShipEngine MCP
  slug: shipengine-mcp
modified: '2026-11-12'
name: ShipEngine
nav: Providers
network: true
overview: 'ShipEngine publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Addresses API, Batches API, and 22 more. Tagged areas include Shipping, Logistics, Multi-Carrier, Labels, and ShipStation.


  The ShipEngine catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ShipEngine''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, API reference, support, and 43 more developer resources.'
plans:
- name: ShipEngine Plans Pricing
  plan_count: 3
  slug: shipengine-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: ShipEngine Rate Limits
  slug: shipengine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: ShipEngine API Rules
  rule_count: 73
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 14
  slug: shipengine-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.19
  coverage:
    artifact_dirs: 36
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 76.2
    discoverability: 76.7
    operational_transparency: 66.7
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 64.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shipengine/shipengine-2026-06-20T193812.png
security:
- kind: authentication
  name: ShipEngine Authentication
  slug: shipengine-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ShipEngine Domain Security
  slug: shipengine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: shipengine-batch-labels
  slug: shipengine-batch-labels
  url: https://artifacts.apis.io/shipengine/skills/shipengine-batch-labels.md
- name: shipengine-ship-a-package
  slug: shipengine-ship-a-package
  url: https://artifacts.apis.io/shipengine/skills/shipengine-ship-a-package.md
- name: shipengine-tracking-webhooks
  slug: shipengine-tracking-webhooks
  url: https://artifacts.apis.io/shipengine/skills/shipengine-tracking-webhooks.md
- name: shipengine-void-a-label
  slug: shipengine-void-a-label
  url: https://artifacts.apis.io/shipengine/skills/shipengine-void-a-label.md
slug: shipengine
tags:
- Shipping
- Logistics
- Multi-Carrier
- Labels
- ShipStation
- Shipping API
- Rate Shopping
- Address Validation
- Package Tracking
- Auctane
website: https://www.shipengine.com/
---
