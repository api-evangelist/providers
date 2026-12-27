---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Canix Agentic Access
  operation_count: 85
  slug: canix-agentic-access
  summary_line: 85 operations · 20 acting
api_count: 1
apis:
- description: Canix's hosted Model Context Protocol server, announced 2026-07-09, connects Canix account data to AI assistants such as Claude and ChatGPT. It is published as an OAuth 2.1 protected resource at https
  name: Canix MCP Server
  slug: canix-mcp
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Audited Actions API from Canix — 1 operation(s) for audited actions.
  name: Canix Audited Actions API
  slug: canix-audited-actions-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Bill of Materials API from Canix — 2 operation(s) for bill of materials.
  name: Canix Bill of Materials API
  slug: canix-bill-of-materials-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Brands API from Canix — 1 operation(s) for brands.
  name: Canix Brands API
  slug: canix-brands-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Company API from Canix — 1 operation(s) for company.
  name: Canix Company API
  slug: canix-company-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Customers API from Canix — 3 operation(s) for customers.
  name: Canix Customers API
  slug: canix-customers-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Facilities API from Canix — 2 operation(s) for facilities.
  name: Canix Facilities API
  slug: canix-facilities-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Harvests API from Canix — 2 operation(s) for harvests.
  name: Canix Harvests API
  slug: canix-harvests-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Item Sub-Types API from Canix — 1 operation(s) for item sub-types.
  name: Canix Item Sub-Types API
  slug: canix-item-sub-types-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Item Types API from Canix — 1 operation(s) for item types.
  name: Canix Item Types API
  slug: canix-item-types-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Items API from Canix — 5 operation(s) for items.
  name: Canix Items API
  slug: canix-items-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Locations API from Canix — 3 operation(s) for locations.
  name: Canix Locations API
  slug: canix-locations-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Manufacturing Batch API from Canix — 2 operation(s) for manufacturing batch.
  name: Canix Manufacturing Batch API
  slug: canix-manufacturing-batch-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Manufacturing Run API from Canix — 2 operation(s) for manufacturing run.
  name: Canix Manufacturing Run API
  slug: canix-manufacturing-run-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Non-Cannabis Products API from Canix — 3 operation(s) for non-cannabis products.
  name: Canix Non-Cannabis Products API
  slug: canix-non-cannabis-products-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Packages API from Canix — 2 operation(s) for packages.
  name: Canix Packages API
  slug: canix-packages-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Plant Batches API from Canix — 2 operation(s) for plant batches.
  name: Canix Plant Batches API
  slug: canix-plant-batches-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Plants API from Canix — 3 operation(s) for plants.
  name: Canix Plants API
  slug: canix-plants-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Products API from Canix — 2 operation(s) for products.
  name: Canix Products API
  slug: canix-products-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Purchase Orders API from Canix — 4 operation(s) for purchase orders.
  name: Canix Purchase Orders API
  slug: canix-purchase-orders-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Sales Orders API from Canix — 7 operation(s) for sales orders.
  name: Canix Sales Orders API
  slug: canix-sales-orders-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Standard Costs API from Canix — 1 operation(s) for standard costs.
  name: Canix Standard Costs API
  slug: canix-standard-costs-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Strains API from Canix — 2 operation(s) for strains.
  name: Canix Strains API
  slug: canix-strains-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Submissions API from Canix — 1 operation(s) for submissions.
  name: Canix Submissions API
  slug: canix-submissions-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Transfer Destinations API from Canix — 2 operation(s) for transfer destinations.
  name: Canix Transfer Destinations API
  slug: canix-transfer-destinations-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Transfers API from Canix — 2 operation(s) for transfers.
  name: Canix Transfers API
  slug: canix-transfers-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The Vendors API from Canix — 2 operation(s) for vendors.
  name: Canix Vendors API
  slug: canix-vendors-api
- baseURL: https://api.canix.com/api/v1
  baseurl_source: declared
  description: The WeightUnits API from Canix — 1 operation(s) for weightunits.
  name: Canix Weight Units API
  slug: canix-weightunits-api
- baseURL: https://api.canix.com/mcp
  baseurl_source: declared
  description: The Incoming Transfers API from Canix — 2 operation(s) for incoming transfers.
  name: Canix Incoming Transfers API
  slug: canix-incoming-transfers-api
artifact_total: 65
collections:
- collection_type: open
  name: Canix Audited Actions API
  slug: open-canix-audited-actions-api
- collection_type: open
  name: Canix Bill of Materials API
  slug: open-canix-bill-of-materials-api
- collection_type: open
  name: Canix Brands API
  slug: open-canix-brands-api
- collection_type: open
  name: Canix Company API
  slug: open-canix-company-api
- collection_type: open
  name: Canix Customers API
  slug: open-canix-customers-api
- collection_type: open
  name: Canix Facilities API
  slug: open-canix-facilities-api
- collection_type: open
  name: Canix Harvests API
  slug: open-canix-harvests-api
- collection_type: open
  name: Canix Item Sub-Types API
  slug: open-canix-item-sub-types-api
- collection_type: open
  name: Canix Item Types API
  slug: open-canix-item-types-api
- collection_type: open
  name: Canix Items API
  slug: open-canix-items-api
- collection_type: open
  name: Canix Locations API
  slug: open-canix-locations-api
- collection_type: open
  name: Canix Manufacturing Batch API
  slug: open-canix-manufacturing-batch-api
- collection_type: open
  name: Canix Manufacturing Run API
  slug: open-canix-manufacturing-run-api
- collection_type: open
  name: Canix Non-Cannabis Products API
  slug: open-canix-non-cannabis-products-api
- collection_type: open
  name: Canix Packages API
  slug: open-canix-packages-api
- collection_type: open
  name: Canix Plant Batches API
  slug: open-canix-plant-batches-api
- collection_type: open
  name: Canix Plants API
  slug: open-canix-plants-api
- collection_type: open
  name: Canix Products API
  slug: open-canix-products-api
- collection_type: open
  name: Canix Purchase Orders API
  slug: open-canix-purchase-orders-api
- collection_type: open
  name: Canix Sales Orders API
  slug: open-canix-sales-orders-api
- collection_type: open
  name: Canix Standard Costs API
  slug: open-canix-standard-costs-api
- collection_type: open
  name: Canix Strains API
  slug: open-canix-strains-api
- collection_type: open
  name: Canix Submissions API
  slug: open-canix-submissions-api
- collection_type: open
  name: Canix Transfer Destinations API
  slug: open-canix-transfer-destinations-api
- collection_type: open
  name: Canix Transfers API
  slug: open-canix-transfers-api
- collection_type: open
  name: Canix Vendors API
  slug: open-canix-vendors-api
- collection_type: open
  name: Canix Weight Units API
  slug: open-canix-weightunits-api
common:
- group: other
  href: https://artifacts.apis.io/canix/capabilities/canix-capability-edges.yml
  title: Canix Business Capability Map
  type: CapabilityMap
  url: capabilities/canix-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/canix/agentic-access/canix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/canix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/canix/security/canix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.canix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.canix.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://api.canix.com/api-docs-swagger/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.canix.com/api-docs-swagger/index.html
- group: operate
  title: ''
  type: Support
  url: https://help.canix.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.canix.com/blog
- group: build
  title: ''
  type: Integrations
  url: https://www.canix.com/integrations
- group: start
  title: Schedule a demo / get started
  type: SignUp
  url: https://www.canix.com/campaign/schedule-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.canix.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.canix.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.canix.com/
- group: agent
  href: https://artifacts.apis.io/canix/mcp/canix-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/canix-mcp.yml
- group: build
  href: https://artifacts.apis.io/canix/mcp/canix-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/canix-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/canix/well-known/canix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/canix-well-known.yml
- group: auth
  href: https://artifacts.apis.io/canix/authentication/canix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/canix-authentication.yml
- group: auth
  href: https://artifacts.apis.io/canix/scopes/canix-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/canix-scopes.yml
- group: design
  href: https://artifacts.apis.io/canix/conventions/canix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/canix-conventions.yml
- group: design
  href: https://artifacts.apis.io/canix/errors/canix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/canix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/canix/lifecycle/canix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/canix-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/canix/conformance/canix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/canix-conformance.yml
- group: design
  href: https://artifacts.apis.io/canix/data-model/canix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/canix-data-model.yml
- group: other
  href: https://artifacts.apis.io/canix/overlays/canix-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/canix-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/canix/llms/canix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canix-llms.txt
- group: agent
  href: https://artifacts.apis.io/canix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/canix/skills/canix-create-and-fulfill-sales-order.md
  title: Create and fulfill a Canix sales order
  type: AgentSkill
  url: skills/canix-create-and-fulfill-sales-order.md
- group: agent
  href: https://artifacts.apis.io/canix/skills/canix-sync-inventory-and-compliance.md
  title: Sync Canix inventory and compliance records
  type: AgentSkill
  url: skills/canix-sync-inventory-and-compliance.md
- group: agent
  href: https://artifacts.apis.io/canix/skills/canix-purchasing-and-manufacturing-costs.md
  title: Run Canix purchasing and roll up manufacturing costs
  type: AgentSkill
  url: skills/canix-purchasing-and-manufacturing-costs.md
- group: commercial
  href: https://artifacts.apis.io/canix/terms/canix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/canix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/canix/privacy/canix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/canix/eligibility/canix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/canix-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/canix/data-license/canix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/canix-data-license.yml
created: '2026-08-09'
description: Canix is a cannabis enterprise resource planning (ERP) and seed-to-sale platform used by licensed cultivators, manufacturers and distributors to run cultivation, processing, inventory, sales and compliance operations. The product covers plant and plant-batch tracking, harvests, packages, bills of materials, manufacturing batches and runs, purchase orders, sales orders, customers, vendors, standard costing and business intelligence reporting, with deep Metrc and BioTrack track-and-trace synchronization plus RFID and scale hardware support. Canix publishes a public OpenAPI 3.0.3 contract for its REST API at api.canix.com, and in July 2026 launched a hosted Model Context Protocol (MCP) server that lets AI assistants query Canix sales and inventory data in natural language.
image: https://assets.website-files.com/5ee52a0f4be6ffc2aaeb52cd/5ee52a0f4be6ff20e7eb534f_canix-logo.svg
layout: provider
mcp_servers:
- description: Canix operates a first-party hosted MCP server, announced 2026-07-09, that connects a Canix account to AI assistants such as Claude and ChatGPT. The endpoint was not published in the announcement post
  name: Canix MCP Server
  slug: canix
modified: '2026-08-09'
name: Canix
nav: Providers
network: true
overview: 'Canix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Audited Actions API, Bill of Materials API, Brands API, and 26 more. Tagged areas include Cannabis, ERP, Seed-to-Sale, Compliance, and Inventory.


  The Canix catalog on APIs.io includes 1 Spectral governance ruleset.


  Canix''s developer surface includes documentation, API reference, support, engineering blog, signup flow, authentication, and 28 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Canix API Rules
  rule_count: 66
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 18
  slug: canix-rules
scopes:
- name: Canix Scopes
  scope_count: 1
  slug: canix-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.91
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 68.2
    developer_ergonomics: 45.9
    discoverability: 68.3
    operational_transparency: 14.3
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/canix/canix-2026-08-17T080801.png
security:
- kind: authentication
  name: Canix Authentication
  slug: canix-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Canix Domain Security
  slug: canix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Create and fulfill a Canix sales order
  slug: canix-create-and-fulfill-sales-order
  url: https://artifacts.apis.io/canix/skills/canix-create-and-fulfill-sales-order.md
- name: Run Canix purchasing and roll up manufacturing costs
  slug: canix-purchasing-and-manufacturing-costs
  url: https://artifacts.apis.io/canix/skills/canix-purchasing-and-manufacturing-costs.md
- name: Sync Canix inventory and compliance records
  slug: canix-sync-inventory-and-compliance
  url: https://artifacts.apis.io/canix/skills/canix-sync-inventory-and-compliance.md
slug: canix
tags:
- Cannabis
- ERP
- Seed-to-Sale
- Compliance
- Inventory
- Supply Chain
- Track and Trace
- Manufacturing
- Agriculture
- Metrc
- Cultivation
- Distribution
website: https://www.canix.com/
---
