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
  - rate-limits
  - security
  - sandbox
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 0
  name: Ply Agentic Access
  operation_count: 120
  slug: ply-agentic-access
  summary_line: 120 operations · 65 acting
api_count: 1
apis:
- description: Remote MCP server published on the Ply API documentation site (Fern docs MCP) that lets AI clients such as Claude Code and Cursor search and read the Ply API documentation; it exposes documentation se
  name: Ply Docs MCP Server
  slug: ply-docs-mcp
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The categories API from Ply, for categories.
  name: Ply Categories API
  slug: ply-categories-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The custom-fields API from Ply, for custom-fields.
  name: Ply Custom Fields API
  slug: ply-custom-fields-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The equipment API from Ply, for equipment.
  name: Ply Equipment API
  slug: ply-equipment-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The field-requests API from Ply, for field-requests.
  name: Ply Field Requests API
  slug: ply-field-requests-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The inventory-counts API from Ply, for inventory-counts.
  name: Ply Inventory Counts API
  slug: ply-inventory-counts-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The inventory-history API from Ply, for inventory-history.
  name: Ply Inventory History API
  slug: ply-inventory-history-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The jobs API from Ply, for jobs.
  name: Ply Jobs API
  slug: ply-jobs-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The kits API from Ply, for kits.
  name: Ply Kits API
  slug: ply-kits-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The locations API from Ply, for locations.
  name: Ply Locations API
  slug: ply-locations-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The materials API from Ply, for materials.
  name: Ply Materials API
  slug: ply-materials-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The pick-lists API from Ply, for pick-lists.
  name: Ply Pick Lists API
  slug: ply-pick-lists-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The purchase-orders API from Ply, for purchase-orders.
  name: Ply Purchase Orders API
  slug: ply-purchase-orders-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The reports API from Ply, for reports.
  name: Ply Reports API
  slug: ply-reports-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The returns API from Ply, for returns.
  name: Ply Returns API
  slug: ply-returns-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The rfqs API from Ply, for rfqs.
  name: Ply Rfqs API
  slug: ply-rfqs-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The suppliers API from Ply, for suppliers.
  name: Ply Suppliers API
  slug: ply-suppliers-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The tags API from Ply, for tags.
  name: Ply Tags API
  slug: ply-tags-api
- baseURL: https://api.getply.com
  baseurl_source: declared
  description: The users API from Ply, for users.
  name: Ply Users API
  slug: ply-users-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/ply/agentic-access/ply-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ply-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ply/rate-limits/ply-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ply-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ply/plans/ply-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ply-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ply/rules/ply-rules.yml
  title: ''
  type: Spectral
  url: rules/ply-rules.yml
- group: design
  href: https://artifacts.apis.io/ply/json-ld/ply-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ply-context.jsonld
- group: design
  href: https://artifacts.apis.io/ply/vocabulary/ply-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ply-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ply/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ply/data-model/ply-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ply-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ply/changelog/ply-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ply-changelog.yml
- group: design
  href: https://artifacts.apis.io/ply/conventions/ply-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ply-conventions.yml
- group: start
  href: https://artifacts.apis.io/ply/sandbox/ply-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ply-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getply.com/
- group: auth
  href: https://artifacts.apis.io/ply/security/ply-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ply-trust-center.yml
- group: design
  href: https://artifacts.apis.io/ply/lifecycle/ply-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ply-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ply/errors/ply-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ply-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ply/conformance/ply-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ply-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ply/llms/ply-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ply-llms.txt
- group: build
  href: https://artifacts.apis.io/ply/mcp/ply-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ply-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/ply/well-known/ply-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ply-help-security.txt
- group: auth
  href: https://artifacts.apis.io/ply/well-known/ply-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ply-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/ply/well-known/ply-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ply-well-known.yml
- group: other
  href: https://artifacts.apis.io/ply/hosts/ply-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ply-hosts.yml
- group: build
  href: https://artifacts.apis.io/ply/integrations/ply-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ply-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ply/vendors/ply-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ply-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getply.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getply.com/
- group: auth
  href: https://artifacts.apis.io/ply/authentication/ply-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ply-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ply/security/ply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ply-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getply.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getply.com/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getply.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getply.com/welcome
- group: company
  title: ''
  type: Blog
  url: https://www.getply.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getply.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.getply.com
- group: start
  title: ''
  type: SignUp
  url: https://app.getply.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://help.getply.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getply.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getply.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getply
- group: build
  title: ''
  type: Integrations
  url: https://www.getply.com/integrations/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.getply.com/product-update/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getply.com/privacy-policy/
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.getply.com/
created: '2026-12-23'
description: Ply (Ply Financial, Inc.) builds AI-powered inventory, procurement and payments software for trade contractors (HVAC, plumbing, electrical, roofing and more), tracking stock across trucks, warehouses and job sites and running purchase orders, RFQs, 3-way match and supplier catalogs. Its Ply Public API, sold as an add-on, gives scoped API-key access to materials, kits, purchase orders, suppliers, jobs, inventory, field requests, pick lists, returns, RFQs and reports.
image: https://www.getply.com/images/og-default.png
json_schemas:
- name: FieldRequest
  property_count: 14
  slug: ply-field-requests-field-request
- name: TransferJobMaterialRequest
  property_count: 8
  slug: ply-jobs-transfer-job-material-request
- name: MaterialAvailability
  property_count: 10
  slug: ply-materials-material-availability
- name: Material
  property_count: 19
  slug: ply-materials-material
- name: PurchaseOrder
  property_count: 18
  slug: ply-purchase-orders-purchase-order
- name: Return
  property_count: 15
  slug: ply-returns-return
jsonld:
- class_count: 120
  name: Ply Context
  property_count: 165
  slug: ply-context
layout: provider
mcp_servers:
- description: ''
  name: Ply MCP Server
  slug: server
modified: '2026-12-23'
name: Ply
nav: Providers
network: true
overview: 'Ply publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Categories API, Custom Fields API, Equipment API, and 16 more. Tagged areas include Company, Inventory, Procurement, Purchase Orders, and Field Service Management.


  The Ply catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ply''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 37 more developer resources.'
plans:
- name: Ply Plans Pricing
  plan_count: 3
  slug: ply-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Ply Rate Limits
  slug: ply-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Ply API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 6
  slug: ply-rules
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.68
      facet: regulatory
      mean: 15.1
      score: 39.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.65
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 82.2
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ply Authentication
  slug: ply-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ply Domain Security
  slug: ply-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ply Trust Center
  slug: ply-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: ply-create-and-receive-purchase-order
  slug: ply-create-and-receive-purchase-order
  url: https://artifacts.apis.io/ply/skills/ply-create-and-receive-purchase-order.md
- name: ply-field-request-to-pick-list
  slug: ply-field-request-to-pick-list
  url: https://artifacts.apis.io/ply/skills/ply-field-request-to-pick-list.md
- name: ply-low-stock-replenishment
  slug: ply-low-stock-replenishment
  url: https://artifacts.apis.io/ply/skills/ply-low-stock-replenishment.md
slug: ply
tags:
- Company
- Inventory
- Procurement
- Purchase Orders
- Field Service Management
- Construction
- Trade
- Supply Chain
website: https://www.getply.com/
---
