---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Fulfil Agentic Access
  operation_count: 31
  slug: fulfil-io-agentic-access
  summary_line: 31 operations · 17 acting
api_count: 1
apis:
- baseURL: https://{merchant_id}.fulfil.io/api/v2
  baseurl_source: declared
  description: Verify API credentials.
  name: Fulfil Authentication API
  slug: fulfil-io-authentication-api
- baseURL: https://{merchant_id}.fulfil.io/api/v2
  baseurl_source: declared
  description: Customers, suppliers, and contacts via the party.party model.
  name: Fulfil Customers API
  slug: fulfil-io-customers-api
- baseURL: https://{merchant_id}.fulfil.io/api/v2
  baseurl_source: declared
  description: Inventory via stock.move and stock.location models.
  name: Fulfil Inventory & Stock API
  slug: fulfil-io-inventory-stock-api
- baseURL: https://{merchant_id}.fulfil.io/api/v2
  baseurl_source: declared
  description: Production orders via the production model.
  name: Fulfil Manufacturing API
  slug: fulfil-io-manufacturing-api
- baseURL: https://{merchant_id}.fulfil.io/api/v2
  baseurl_source: declared
  description: The generic model interface applicable to any Fulfil model.
  name: Fulfil Model Interface API
  slug: fulfil-io-model-interface-api
- baseURL: https://{merchant_id}.fulfil.io/api/v2
  baseurl_source: declared
  description: Catalog via product.template and product.product models.
  name: Fulfil Products & Variants API
  slug: fulfil-io-products-variants-api
- baseURL: https://{merchant_id}.fulfil.io/api/v2
  baseurl_source: declared
  description: Purchase orders via the purchase.purchase model.
  name: Fulfil Purchases API
  slug: fulfil-io-purchases-api
- baseURL: https://{merchant_id}.fulfil.io/api/v2
  baseurl_source: declared
  description: Sales orders via the sale.sale model.
  name: Fulfil Sales Orders API
  slug: fulfil-io-sales-orders-api
- baseURL: https://{merchant_id}.fulfil.io/api/v2
  baseurl_source: declared
  description: Fulfillment via stock.shipment.out and stock.shipment.in models.
  name: Fulfil Shipments API
  slug: fulfil-io-shipments-api
- baseURL: https://{merchant_id}.fulfil.io/api/v2
  baseurl_source: declared
  description: Webhook subscriptions for real-time ERP events.
  name: Fulfil Webhooks API
  slug: fulfil-io-webhooks-api
artifact_total: 37
collections:
- collection_type: open
  name: Fulfil REST API (v2) Authentication API
  slug: open-fulfil-io-authentication-api
- collection_type: open
  name: Fulfil REST API (v2) Authentication Customers API
  slug: open-fulfil-io-customers-api
- collection_type: open
  name: Fulfil REST API (v2) Authentication Inventory & Stock API
  slug: open-fulfil-io-inventory-stock-api
- collection_type: open
  name: Fulfil REST API (v2) Authentication Manufacturing API
  slug: open-fulfil-io-manufacturing-api
- collection_type: open
  name: Fulfil REST API (v2) Authentication Model Interface API
  slug: open-fulfil-io-model-interface-api
- collection_type: open
  name: Fulfil REST API (v2) Authentication Products & Variants API
  slug: open-fulfil-io-products-variants-api
- collection_type: open
  name: Fulfil REST API (v2) Authentication Purchases API
  slug: open-fulfil-io-purchases-api
- collection_type: open
  name: Fulfil REST API (v2) Authentication Sales Orders API
  slug: open-fulfil-io-sales-orders-api
- collection_type: open
  name: Fulfil REST API (v2) Authentication Shipments API
  slug: open-fulfil-io-shipments-api
- collection_type: open
  name: Fulfil REST API (v2) Authentication Webhooks API
  slug: open-fulfil-io-webhooks-api
- collection_type: open
  name: Fulfil REST API (v2)
  slug: open-fulfil-io
common:
- group: design
  href: https://artifacts.apis.io/fulfil-io/rules/fulfil-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fulfil-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fulfil-io/json-ld/fulfil-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fulfil-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fulfil-io/vocabulary/fulfil-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fulfil-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fulfil-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fulfil-io/data-model/fulfil-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fulfil-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.fulfil.io/security/
- group: design
  href: https://artifacts.apis.io/fulfil-io/errors/fulfil-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fulfil-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fulfil-io/conformance/fulfil-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fulfil-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fulfil-io/llms/fulfil-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fulfil-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/fulfil-io/well-known/fulfil-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fulfil-io-security.txt
- group: agent
  href: https://artifacts.apis.io/fulfil-io/well-known/fulfil-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fulfil-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fulfil-io/hosts/fulfil-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fulfil-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fulfil-io/integrations/fulfil-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fulfil-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fulfil-io/vendors/fulfil-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fulfil-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fulfil-io/packages/fulfil-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fulfil-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fulfil-io/packages/fulfil-io-packages.yml
  title: ''
  type: Packages
  url: packages/fulfil-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fulfil.io/terms-service/
- group: operate
  title: ''
  type: Support
  url: https://www.fulfil.io/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fulfil.io/
- group: auth
  title: ''
  type: Security
  url: https://www.fulfil.io/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fulfil.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fulfil.io/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.fulfil.io/client/
- group: company
  title: ''
  type: Blog
  url: https://www.fulfil.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.fulfil.io/rss/
- group: other
  href: https://artifacts.apis.io/fulfil-io/capabilities/fulfil-io-capability-edges.yml
  title: Fulfil Business Capability Map
  type: X-CapabilityMap
  url: capabilities/fulfil-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fulfil-io/agentic-access/fulfil-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fulfil-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fulfil-io/security/fulfil-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fulfil-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fulfil-io/security/fulfil-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fulfil-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fulfil-io/security/fulfil-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fulfil-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fulfil-io/authentication/fulfil-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fulfil-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fulfil-io/scopes/fulfil-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fulfil-io-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fulfilio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fulfil-io
- group: company
  title: ''
  type: Website
  url: https://www.fulfil.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.fulfil.io/
- group: commercial
  href: https://artifacts.apis.io/fulfil-io/plans/fulfil-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fulfil-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fulfil-io/rate-limits/fulfil-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fulfil-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fulfil-io/finops/fulfil-io-finops.yml
  title: ''
  type: FinOps
  url: finops/fulfil-io-finops.yml
- group: other
  href: https://artifacts.apis.io/fulfil-io/compliance/fulfil-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fulfil-io-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fulfilio/dtc-claude-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fulfilio/agent-plugins
created: '2026-07-04'
description: Fulfil is a cloud ERP and operations platform for e-commerce, DTC, and wholesale merchants - unifying order management, inventory, warehouse operations (WMS), manufacturing and production (MRP), purchasing, and accounting in one system, purpose-built for Shopify Plus and high-volume DTC brands. The Fulfil REST API (v2) exposes every ERP model through a single uniform model interface at https://{merchant_id}.fulfil.io/api/v2, advertising 6,000+ endpoints with full create/read/update/delete access, action calls, reports, and wizards across all models. Authentication is via OAuth 2.0 for public apps or personal access tokens (X-API-KEY / HTTP Basic) for private integrations, and outbound webhooks (with a Google Pub/Sub option) deliver real-time ERP events such as order and shipment changes.
finops:
- has_sources: true
  method: generated
  name: Fulfil Finops
  primary_unit: ''
  service_category: Business Applications (ERP)
  slug: fulfil-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fulfil-io.png
json_schemas:
- name: Domain
  property_count: 0
  slug: fulfil-io-domain
- name: SearchReadRequest
  property_count: 5
  slug: fulfil-io-search-read-request
jsonld:
- class_count: 3
  name: Fulfil Io Context
  property_count: 9
  slug: fulfil-io-context
layout: provider
modified: '2026-10-06'
name: Fulfil
nav: Providers
network: true
overview: 'Fulfil publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Customers API, Inventory & Stock API, and 7 more. Tagged areas include ERP, E-Commerce, Order Management, Inventory, and Warehouse Management.


  The Fulfil catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fulfil''s developer surface includes support, pricing, engineering blog, authentication, documentation, and 37 more developer resources.'
plans:
- name: Fulfil Plans Pricing
  plan_count: 4
  slug: fulfil-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Fulfil Rate Limits
  slug: fulfil-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Fulfil API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: fulfil-io-rules
scopes:
- name: Fulfil Scopes
  scope_count: 2
  slug: fulfil-io-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.25
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 15.5
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fulfil-io/fulfil-io-2026-07-25T215253.png
security:
- kind: authentication
  name: Fulfil Authentication
  slug: fulfil-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Fulfil Domain Security
  slug: fulfil-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fulfil Vulnerability Disclosure
  slug: fulfil-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fulfil Trust Center
  slug: fulfil-io-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: fulfil-io-create-and-search-product-variants
  slug: fulfil-io-create-and-search-product-variants
  url: https://artifacts.apis.io/fulfil-io/skills/fulfil-io-create-and-search-product-variants.md
- name: fulfil-io-crud-model-records
  slug: fulfil-io-crud-model-records
  url: https://artifacts.apis.io/fulfil-io/skills/fulfil-io-crud-model-records.md
- name: fulfil-io-manage-webhooks
  slug: fulfil-io-manage-webhooks
  url: https://artifacts.apis.io/fulfil-io/skills/fulfil-io-manage-webhooks.md
slug: fulfil-io
tags:
- ERP
- E-Commerce
- Order Management
- Inventory
- Warehouse Management
- Manufacturing
website: https://www.fulfil.io
---
