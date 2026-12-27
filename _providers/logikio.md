---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://www.logik.io'', ''status'': 301, ''note'': ''declared website redirects to https://www.servicenow.com/products/cpq.html/ — a different registrable domain (logik.io -> servicenow.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Logik.io Agentic Access
  operation_count: 36
  slug: logikio-agentic-access
  summary_line: 36 operations · 16 acting
api_count: 4
apis:
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: Export Blueprints
  name: Logik.io Blueprint > Export API
  slug: logikio-blueprint-export-api
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: Import Blueprints
  name: Logik.io Blueprint > Import API
  slug: logikio-blueprint-import-api
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: APIs to retrieve BOM information
  name: Logik.io BOM API
  slug: logikio-bom-api
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: APIs to operate on Configuration blueprint to generate BOM
  name: Logik.io Configuration API
  slug: logikio-configuration-api
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: Creating new configurations, reconfiguring existing configurations, making updates to a configuration and saving changes.
  name: Logik.io Configuration (V2) API
  slug: logikio-configuration-v2-api
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: Export and Download Tables
  name: Logik.io Managed Tables > Export Tables API
  slug: logikio-managed-tables-export-tables-api
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: Import and Replace Tables
  name: Logik.io Managed Tables > Import Tables API
  slug: logikio-managed-tables-import-tables-api
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: Working with Table Metadata
  name: Logik.io Managed Tables > Metadata API
  slug: logikio-managed-tables-metadata-api
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: Working with individual Table Rows
  name: Logik.io Managed Tables > Table Rows API
  slug: logikio-managed-tables-table-rows-api
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: Listing all Tables and working with indiviudal Tables
  name: Logik.io Managed Tables > Tables API
  slug: logikio-managed-tables-tables-api
- baseURL: https://{tenant}.{sector}.logik.io
  baseurl_source: declared
  description: Get Bill of Materials (BOM) information for a given configuration UUID.
  name: Logik.io Runtime - Bill of Materials API
  slug: logikio-runtime-bill-of-materials-api
artifact_total: 31
collections:
- collection_type: postman
  name: Logik Configurator Runtime APIs
  slug: postman-logikio-runtime
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export API
  slug: open-logikio-blueprint-export-api
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export Blueprint > Import API
  slug: open-logikio-blueprint-import-api
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export BOM API
  slug: open-logikio-bom-api
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export Configuration API
  slug: open-logikio-configuration-api
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export Configuration (V2) API
  slug: open-logikio-configuration-v2-api
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export Managed Tables > Export Tables API
  slug: open-logikio-managed-tables-export-tables-api
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export Managed Tables > Import Tables API
  slug: open-logikio-managed-tables-import-tables-api
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export Managed Tables > Metadata API
  slug: open-logikio-managed-tables-metadata-api
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export Managed Tables > Table Rows API
  slug: open-logikio-managed-tables-table-rows-api
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export Managed Tables > Tables API
  slug: open-logikio-managed-tables-tables-api
- collection_type: open
  name: Logik.io Admin API - Blueprint Import/Export Blueprint > Export Runtime - Bill of Materials API
  slug: open-logikio-runtime-bill-of-materials-api
common:
- group: other
  href: https://artifacts.apis.io/logikio/capabilities/logikio-capability-edges.yml
  title: Logik.io Business Capability Map
  type: CapabilityMap
  url: capabilities/logikio-capability-edges.yml
- group: other
  title: ServiceNow
  type: ParentCompany
  url: https://apis.io/providers/servicenow/
- group: other
  href: https://artifacts.apis.io/logikio/overlays/logikio-admin-blueprint-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/logikio-admin-blueprint-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.logik.io
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.logik.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.logik.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logikioopensource
- group: build
  href: https://artifacts.apis.io/logikio/postman/logikio-runtime.postman_collection.json
  title: ''
  type: Postman
  url: postman/logikio-runtime.postman_collection.json
- group: auth
  href: https://artifacts.apis.io/logikio/authentication/logikio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logikio-authentication.yml
- group: design
  href: https://artifacts.apis.io/logikio/conventions/logikio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/logikio-conventions.yml
- group: design
  href: https://artifacts.apis.io/logikio/errors/logikio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/logikio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/logikio/lifecycle/logikio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/logikio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/logikio/conformance/logikio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logikio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/logikio/conformance/logikio-conformance.yml
  title: ''
  type: Compliance
  url: conformance/logikio-conformance.yml
- group: design
  href: https://artifacts.apis.io/logikio/data-model/logikio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/logikio-data-model.yml
- group: start
  href: https://artifacts.apis.io/logikio/sandbox/logikio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/logikio-sandbox.yml
- group: build
  href: https://artifacts.apis.io/logikio/packages/logikio-packages.yml
  title: ''
  type: Packages
  url: packages/logikio-packages.yml
- group: agent
  href: https://artifacts.apis.io/logikio/mcp/logikio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/logikio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/logikio/llms/logikio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logikio-llms.txt
- group: agent
  href: https://artifacts.apis.io/logikio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/logikio/agentic-access/logikio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/logikio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/logikio/security/logikio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logikio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/logikio/plans/logikio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logikio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/logikio/rate-limits/logikio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logikio-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: https://support.logik.io/
created: '2026-07-17'
description: Logik.io is a headless, composable, API-first CPQ (Configure, Price, Quote) and product-configuration engine. It powers guided configuration, pricing, and quoting for complex products across Salesforce CPQ/Commerce and any headless front end, and computes Sales, Manufacturing, and Custom Bills of Materials. The platform exposes versioned Runtime APIs (start/update/save configurations, access Sets, retrieve BOMs) and Admin APIs (blueprints, fields, rules, managed data tables, jobs), authenticated with HTTP Bearer Runtime and Admin tokens. Logik.io was acquired by ServiceNow and is now also marketed as ServiceNow CPQ / Logik.ai; the developer surface at api-docs.logik.io and github.com/logikioopensource remains live and independent.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/logikio.png
layout: provider
modified: '2026-08-13'
name: Logik.io
nav: Providers
network: true
overview: 'Logik.io publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Blueprint > Export API, Blueprint > Import API, BOM API, and 8 more. Tagged areas include Company, Sales Tech, CPQ, Product Configuration, and Bill of Materials.


  The Logik.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Logik.io''s developer surface includes documentation, API reference, authentication, sandbox, support, and 20 more developer resources.'
plans:
- name: Logik.io Plans Pricing
  plan_count: 0
  slug: logikio-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Logik.io Rate Limits
  slug: logikio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Logik.io API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 6
  slug: logikio-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.98
  coverage:
    artifact_dirs: 28
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 42.4
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/logikio/logikio-2026-07-25T225503.png
security:
- kind: authentication
  name: Logik.io Authentication
  slug: logikio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Logik.io Domain Security
  slug: logikio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: Configure a product and retrieve its BOM (Runtime v2)
  slug: logikio-configure-and-get-bom
  url: https://artifacts.apis.io/logikio/skills/logikio-configure-and-get-bom.md
- name: Manage a Logik.io managed data table (Admin API)
  slug: logikio-manage-tables
  url: https://artifacts.apis.io/logikio/skills/logikio-manage-tables.md
slug: logikio
tags:
- Company
- Sales Tech
- CPQ
- Product Configuration
- Bill of Materials
- E-Commerce
- Salesforce
- API-First
website: https://www.logik.io
---
