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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Rithum Agentic Access
  operation_count: 18
  slug: rithum-agentic-access
  summary_line: 18 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.dsco.io/api/v3
  baseurl_source: declared
  description: OAuth2 token management
  name: Rithum Authentication API
  slug: rithum-authentication-api
- baseURL: https://api.dsco.io/api/v3
  baseurl_source: declared
  description: Product catalog synchronization
  name: Rithum Catalog API
  slug: rithum-catalog-api
- baseURL: https://api.dsco.io/api/v3
  baseurl_source: declared
  description: Inventory level management
  name: Rithum Inventory API
  slug: rithum-inventory-api
- baseURL: https://api.dsco.io/api/v3
  baseurl_source: declared
  description: Invoice processing
  name: Rithum Invoices API
  slug: rithum-invoices-api
- baseURL: https://api.dsco.io/api/v3
  baseurl_source: declared
  description: Retailer and supplier order operations
  name: Rithum Orders API
  slug: rithum-orders-api
- baseURL: https://api.dsco.io/api/v3
  baseurl_source: declared
  description: Return and refund management
  name: Rithum Returns API
  slug: rithum-returns-api
- baseURL: https://api.dsco.io/api/v3
  baseurl_source: declared
  description: Shipment creation and tracking
  name: Rithum Shipments API
  slug: rithum-shipments-api
- baseURL: https://api.dsco.io/api/v3
  baseurl_source: declared
  description: Event stream management for real-time data
  name: Rithum Streams API
  slug: rithum-streams-api
artifact_total: 43
collections:
- collection_type: postman
  name: Dsco Platform Authentication API
  slug: postman-rithum-authentication-api
- collection_type: postman
  name: Dsco Platform Authentication Catalog API
  slug: postman-rithum-catalog-api
- collection_type: postman
  name: Dsco Platform Authentication Inventory API
  slug: postman-rithum-inventory-api
- collection_type: postman
  name: Dsco Platform Authentication Invoices API
  slug: postman-rithum-invoices-api
- collection_type: postman
  name: Dsco Platform Authentication Orders API
  slug: postman-rithum-orders-api
- collection_type: postman
  name: Dsco Platform Authentication Returns API
  slug: postman-rithum-returns-api
- collection_type: postman
  name: Dsco Platform Authentication Shipments API
  slug: postman-rithum-shipments-api
- collection_type: postman
  name: Dsco Platform Authentication Streams API
  slug: postman-rithum-streams-api
- collection_type: open
  name: Dsco Platform API
  slug: open-dsco-platform
- collection_type: open
  name: Dsco Platform Authentication API
  slug: open-rithum-authentication-api
- collection_type: open
  name: Dsco Platform Authentication Catalog API
  slug: open-rithum-catalog-api
- collection_type: open
  name: Dsco Platform Authentication Inventory API
  slug: open-rithum-inventory-api
- collection_type: open
  name: Dsco Platform Authentication Invoices API
  slug: open-rithum-invoices-api
- collection_type: open
  name: Dsco Platform Authentication Orders API
  slug: open-rithum-orders-api
- collection_type: open
  name: Dsco Platform Authentication Returns API
  slug: open-rithum-returns-api
- collection_type: open
  name: Dsco Platform Authentication Shipments API
  slug: open-rithum-shipments-api
- collection_type: open
  name: Dsco Platform Authentication Streams API
  slug: open-rithum-streams-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://api.dsco.io/doc/v3/reference/#section/Getting-Started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rithum.com/terms-of-use/
- group: design
  href: https://artifacts.apis.io/rithum/rules/rithum-rules.yml
  title: ''
  type: Spectral
  url: rules/rithum-rules.yml
- group: design
  href: https://artifacts.apis.io/rithum/rules/rithum-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rithum-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/rithum/rules/dsco-platform-rules.yml
  title: ''
  type: Spectral
  url: rules/dsco-platform-rules.yml
- group: design
  href: https://artifacts.apis.io/rithum/json-ld/rithum-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rithum-context.jsonld
- group: design
  href: https://artifacts.apis.io/rithum/vocabulary/rithum-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rithum-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rithum/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rithum/data-model/rithum-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rithum-data-model.yml
- group: design
  href: https://artifacts.apis.io/rithum/errors/rithum-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rithum-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rithum/conformance/rithum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rithum-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rithum/well-known/rithum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rithum-well-known.yml
- group: other
  href: https://artifacts.apis.io/rithum/hosts/rithum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rithum-hosts.yml
- group: build
  href: https://artifacts.apis.io/rithum/integrations/rithum-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rithum-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rithum/vendors/rithum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rithum-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rithum.com/blog/pricing-best-practices-on-e-commerce-marketplaces/
- group: company
  title: ''
  type: Newsroom
  url: https://www.rithum.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://www.rithum.com/company/leadership/
- group: commercial
  href: https://artifacts.apis.io/rithum/plans/rithum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rithum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rithum/rate-limits/rithum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rithum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rithum/finops/rithum-finops.yml
  title: ''
  type: FinOps
  url: finops/rithum-finops.yml
- group: other
  href: https://artifacts.apis.io/rithum/capabilities/rithum-capability-edges.yml
  title: Rithum Business Capability Map
  type: CapabilityMap
  url: capabilities/rithum-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/rithum/overview
- group: agent
  href: https://artifacts.apis.io/rithum/agentic-access/rithum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rithum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rithum/security/rithum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rithum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rithum/authentication/rithum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rithum-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rithumcommerce
- group: company
  title: ''
  type: Website
  url: https://www.rithum.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.dsco.io/doc/v3/reference/
- group: operate
  title: ''
  type: Support
  url: https://knowledge.rithum.com
- group: company
  title: ''
  type: Blog
  url: https://www.rithum.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rithum.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rithum.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/rithum
- group: build
  title: ''
  type: Integrations
  url: https://www.rithum.com/partners/
- group: start
  title: ''
  type: DeveloperPortal
  url: http://dev.rithum.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.rithum.com/
- group: other
  href: https://artifacts.apis.io/rithum/privacy/rithum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rithum-privacy-policy.yml
created: '2025-02-12'
description: Rithum is a commerce operations platform providing dropship, marketplace, and supply chain integration solutions for retailers, brands, and suppliers. Formerly known as CommerceHub and ChannelAdvisor, Rithum connects brands and retailers to manage product listings, inventory, order workflows, and performance across ecommerce channels. The platform powers the Dsco API for dropship and marketplace integrations. In 2025, Rithum launched RithumIQ, an AI engine for automated commerce recommendations and operational insights.
examples:
- key_count: 2
  name: Dsco Supplier Create Shipment Example
  slug: dsco-supplier-create-shipment-example
- key_count: 2
  name: Dsco Supplier List Orders Example
  slug: dsco-supplier-list-orders-example
finops:
- has_sources: false
  method: generated
  name: Rithum Finops
  primary_unit: request
  service_category: API
  slug: rithum-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rithum.png
json_schemas:
- name: Dsco Catalog Item
  property_count: 6
  slug: dsco-catalog-item
- name: Dsco Order
  property_count: 9
  slug: dsco-order
json_structures:
- name: Dsco Order Structure
  property_count: 0
  slug: dsco-order-structure
jsonld:
- class_count: 35
  name: Rithum Context
  property_count: 0
  slug: rithum-context
layout: provider
modified: '2026-05-19'
name: Rithum
nav: Providers
network: true
overview: 'Rithum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Catalog API, Inventory API, and 5 more. Tagged areas include Commerce, Dropship, Marketplace, E-Commerce, and Supply Chain.


  The Rithum catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Rithum''s developer surface includes getting-started guide, pricing, authentication, documentation, support, engineering blog, GitHub presence, and 31 more developer resources.'
plans:
- name: Rithum Plans Pricing
  plan_count: 3
  slug: rithum-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Rithum Rate Limits
  slug: rithum-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Rithum — dsco platform rules
  rule_count: 11
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 7
  slug: dsco-platform-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rithum — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rithum-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Rithum API Rules
  rule_count: 68
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 2
  slug: rithum-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.68
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 0.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 68.1
    developer_ergonomics: 51.7
    discoverability: 69.6
    operational_transparency: 19.0
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rithum/rithum-2026-06-20T193131.png
security:
- kind: authentication
  name: Rithum Authentication
  slug: rithum-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rithum Domain Security
  slug: rithum-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: rithum-create-retailer-order
  slug: rithum-create-retailer-order
  url: https://artifacts.apis.io/rithum/skills/rithum-create-retailer-order.md
- name: rithum-create-return
  slug: rithum-create-return
  url: https://artifacts.apis.io/rithum/skills/rithum-create-return.md
- name: rithum-stream-management
  slug: rithum-stream-management
  url: https://artifacts.apis.io/rithum/skills/rithum-stream-management.md
slug: rithum
tags:
- Commerce
- Dropship
- Marketplace
- E-Commerce
- Supply Chain
- Retail
- B2B
- Platform
website: https://www.rithum.com
---
