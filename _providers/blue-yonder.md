---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Blue Yonder Agentic Access
  operation_count: 7
  slug: blue-yonder-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- description: The Blue Yonder Demand Planning API enables access to demand forecasting models, statistical baselines, and demand signals for retail and manufacturing supply chains. REST APIs support integration wit
  name: Blue Yonder Demand Planning API
  slug: blue-yonder-demand-planning-api
- description: 'The Blue Yonder Transportation Management API enables access to transportation planning, carrier management, load optimization, and freight audit capabilities. REST APIs support carrier connectivity, '
  name: Blue Yonder Transportation Management API
  slug: blue-yonder-transportation-management-api
- description: Blue Yonder Connect - API & Expansion Pack provides an advanced integration suite with pre-built MuleSoft connectors, enhanced API management tools, and higher throughput capacity. Supports REST, SOAP
  name: Blue Yonder Connect API & Expansion Pack
  slug: blue-yonder-connect-api
- baseURL: https://api.blueyonder.example.com
  baseurl_source: declared
  description: Inventory positions and stock management
  name: blue-yonder Inventory API
  slug: blue-yonder-inventory-api
- baseURL: https://api.blueyonder.example.com
  baseurl_source: declared
  description: Outbound order management and picking
  name: blue-yonder Orders API
  slug: blue-yonder-orders-api
- baseURL: https://api.blueyonder.example.com
  baseurl_source: declared
  description: Inbound receiving and putaway
  name: blue-yonder Receipts API
  slug: blue-yonder-receipts-api
- baseURL: https://api.blueyonder.example.com
  baseurl_source: declared
  description: Warehouse task management
  name: blue-yonder Tasks API
  slug: blue-yonder-tasks-api
artifact_total: 33
collections:
- collection_type: open
  name: Blue Yonder Warehouse Management Inventory API
  slug: open-blue-yonder-inventory-api
- collection_type: open
  name: Blue Yonder Warehouse Management Inventory Orders API
  slug: open-blue-yonder-orders-api
- collection_type: open
  name: Blue Yonder Warehouse Management Inventory Receipts API
  slug: open-blue-yonder-receipts-api
- collection_type: open
  name: Blue Yonder Warehouse Management Inventory Tasks API
  slug: open-blue-yonder-tasks-api
- collection_type: open
  name: Blue Yonder Warehouse Management API
  slug: open-blue-yonder-warehouse-management
common:
- group: agent
  href: https://artifacts.apis.io/blue-yonder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/blue-yonder/well-known/blue-yonder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blue-yonder-well-known.yml
- group: design
  href: https://artifacts.apis.io/blue-yonder/rules/blue-yonder-rules.yml
  title: ''
  type: Spectral
  url: rules/blue-yonder-rules.yml
- group: design
  href: https://artifacts.apis.io/blue-yonder/rules/blue-yonder-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/blue-yonder-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/blue-yonder/json-ld/blue-yonder-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blue-yonder-context.jsonld
- group: design
  href: https://artifacts.apis.io/blue-yonder/vocabulary/blue-yonder-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blue-yonder-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blue-yonder/data-model/blue-yonder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blue-yonder-data-model.yml
- group: design
  href: https://artifacts.apis.io/blue-yonder/errors/blue-yonder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blue-yonder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blue-yonder/conformance/blue-yonder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blue-yonder-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blue-yonder/llms/blue-yonder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blue-yonder-llms.txt
- group: other
  href: https://artifacts.apis.io/blue-yonder/hosts/blue-yonder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blue-yonder-hosts.yml
- group: build
  href: https://artifacts.apis.io/blue-yonder/integrations/blue-yonder-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/blue-yonder-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/blue-yonder/vendors/blue-yonder-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blue-yonder-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blueyonder.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://blueyonder.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blueyonder.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://blueyonder.com/media
- group: start
  title: ''
  type: Login
  url: https://success.blueyonder.com/s/login/?language=en_US&startURL=%2Fs%2F
- group: other
  title: ''
  type: Leadership
  url: https://blueyonder.com/about/leadership
- group: commercial
  href: https://artifacts.apis.io/blue-yonder/plans/blue-yonder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blue-yonder-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blue-yonder/rate-limits/blue-yonder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blue-yonder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blue-yonder/finops/blue-yonder-finops.yml
  title: ''
  type: FinOps
  url: finops/blue-yonder-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blueyonder.com/blog
- group: other
  href: https://artifacts.apis.io/blue-yonder/capabilities/blue-yonder-capability-edges.yml
  title: blue-yonder Business Capability Map
  type: CapabilityMap
  url: capabilities/blue-yonder-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blue-yonder/agentic-access/blue-yonder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blue-yonder-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blue-yonder/security/blue-yonder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-yonder-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blue-yonder/authentication/blue-yonder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blue-yonder-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blue-yonder/scopes/blue-yonder-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blue-yonder-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blue-yonder
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blueyonder
- group: company
  title: ''
  type: Website
  url: https://blueyonder.com
- group: start
  title: ''
  type: Portal
  url: https://blueyonder.com/solutions/blue-yonder-platform
- group: docs
  title: ''
  type: Documentation
  url: https://blueyonder.com/solutions/blue-yonder-platform
- group: start
  title: ''
  type: GettingStarted
  url: https://info.blueyonder.com/blue-yonder-platform/what-is-blue-yonder-connect-api-expansion-pack
- group: company
  title: ''
  type: Blog
  url: https://blog.blueyonder.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/blue-yonder/refs/heads/main/openapi/blue-yonder-warehouse-management-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/blue-yonder/refs/heads/main/json-schema/blue-yonder-inventory-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/blue-yonder/refs/heads/main/json-ld/blue-yonder-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://blueyonder.com/partners
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found despite probing API hosts and documentation pages.
  evidence:
  - status: 200
    url: https://blueyonder.com/solutions/blue-yonder-platform
  - status: 0
    url: https://api.blueyonder.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
description: Blue Yonder provides a comprehensive, AI‑driven supply chain platform that enables end‑to‑end planning, execution, commerce and returns management. Its solutions integrate demand forecasting, inventory optimization, transportation management, order fulfillment and warehouse operations across retail and manufacturing sectors, helping enterprises improve efficiency, reduce costs and accelerate digital transformation.
finops:
- has_sources: true
  method: generated
  name: Blue Yonder Finops
  primary_unit: ''
  service_category: Supply Chain SaaS
  slug: blue-yonder-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blue-yonder.png
json_schemas:
- name: InventoryList
  property_count: 2
  slug: blue-yonder-inventory-list
- name: Blue Yonder Inventory Position
  property_count: 15
  slug: blue-yonder-inventory
- name: ItemInventory
  property_count: 6
  slug: blue-yonder-item-inventory
- name: OrderList
  property_count: 2
  slug: blue-yonder-order-list
- name: OrderRequest
  property_count: 5
  slug: blue-yonder-order-request
- name: Order
  property_count: 8
  slug: blue-yonder-order
- name: ReceiptList
  property_count: 2
  slug: blue-yonder-receipt-list
- name: ReceiptRequest
  property_count: 4
  slug: blue-yonder-receipt-request
- name: Receipt
  property_count: 8
  slug: blue-yonder-receipt
- name: TaskList
  property_count: 2
  slug: blue-yonder-task-list
jsonld:
- class_count: 0
  name: Blue Yonder Context
  property_count: 4
  slug: blue-yonder-context
layout: provider
modified: '2026-10-06'
name: Blue Yonder
nav: Providers
network: true
overview: 'Blue Yonder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including blue-yonder Inventory API, blue-yonder Orders API, blue-yonder Receipts API, and 4 more. Tagged areas include Supply Chain, Forecasting, Retail, Logistics, and API Management.


  The Blue Yonder catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Blue Yonder''s developer surface includes engineering blog, authentication, developer portal, documentation, getting-started guide, and 34 more developer resources.'
plans:
- name: Blue Yonder Plans Pricing
  plan_count: 1
  slug: blue-yonder-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Blue Yonder Rate Limits
  slug: blue-yonder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Blue Yonder — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: blue-yonder-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Blue Yonder API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: blue-yonder-rules
scopes:
- name: Blue Yonder Scopes
  scope_count: 2
  slug: blue-yonder-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.86
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 45.9
    discoverability: 76.8
    operational_transparency: 19.0
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blue-yonder/blue-yonder-2026-06-20T173532.png
security:
- kind: authentication
  name: Blue Yonder Authentication
  slug: blue-yonder-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Blue Yonder Domain Security
  slug: blue-yonder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: blue-yonder-receipts-create-and-list
  slug: blue-yonder-receipts-create-and-list
  url: https://artifacts.apis.io/blue-yonder/skills/blue-yonder-receipts-create-and-list.md
slug: blue-yonder
tags:
- Supply Chain
- Forecasting
- Retail
- Logistics
- API Management
website: https://blueyonder.com
---
