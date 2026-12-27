---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Rastro Agentic Access
  operation_count: 49
  slug: rastro-agentic-access
  summary_line: 49 operations · 31 acting
api_count: 1
apis:
- description: Local stdio MCP server (PyPI package rastro.ai, run with uvx rastro.ai) for Claude Code, Claude Desktop, Cursor and Codex. It calls only the Rastro Public API with an API key or browser-login token; c
  name: Rastro MCP Server
  slug: rastro-mcp-server
- baseURL: https://catalogapi.rastro.ai/api
  baseurl_source: declared
  description: The Activities API from Rastro, for activities.
  name: Rastro Activities API
  slug: rastro-activities-api
- baseURL: https://catalogapi.rastro.ai/api
  baseurl_source: declared
  description: The Catalog Activities API from Rastro, for catalog activities.
  name: Rastro Catalog Activities API
  slug: rastro-catalog-activities-api
- baseURL: https://catalogapi.rastro.ai/api
  baseurl_source: declared
  description: The Catalog Schemas API from Rastro, for catalog schemas.
  name: Rastro Catalog Schemas API
  slug: rastro-catalog-schemas-api
- baseURL: https://catalogapi.rastro.ai/api
  baseurl_source: declared
  description: The Catalog Snapshots API from Rastro, for catalog snapshots.
  name: Rastro Catalog Snapshots API
  slug: rastro-catalog-snapshots-api
- baseURL: https://catalogapi.rastro.ai/api
  baseurl_source: declared
  description: The Catalog Taxonomies API from Rastro, for catalog taxonomies.
  name: Rastro Catalog Taxonomies API
  slug: rastro-catalog-taxonomies-api
- baseURL: https://catalogapi.rastro.ai/api
  baseurl_source: declared
  description: The Catalogs API from Rastro, for catalogs.
  name: Rastro Catalogs API
  slug: rastro-catalogs-api
- baseURL: https://catalogapi.rastro.ai/api
  baseurl_source: declared
  description: The Enrich API from Rastro, for enrich.
  name: Rastro Enrich API
  slug: rastro-enrich-api
- baseURL: https://catalogapi.rastro.ai/api
  baseurl_source: declared
  description: The Flows API from Rastro, for flows.
  name: Rastro Flows API
  slug: rastro-flows-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/rastro/agentic-access/rastro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rastro-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rastro/plans/rastro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rastro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rastro/rules/rastro-rules.yml
  title: ''
  type: Spectral
  url: rules/rastro-rules.yml
- group: design
  href: https://artifacts.apis.io/rastro/json-ld/rastro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rastro-context.jsonld
- group: design
  href: https://artifacts.apis.io/rastro/vocabulary/rastro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rastro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rastro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rastro/data-model/rastro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rastro-data-model.yml
- group: design
  href: https://artifacts.apis.io/rastro/conventions/rastro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rastro-conventions.yml
- group: design
  href: https://artifacts.apis.io/rastro/errors/rastro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rastro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rastro/conformance/rastro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rastro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rastro/llms/rastro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rastro-llms.txt
- group: other
  href: https://artifacts.apis.io/rastro/a2a/rastro-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rastro-a2a.yml
- group: build
  href: https://artifacts.apis.io/rastro/mcp/rastro-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rastro-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rastro/mcp/rastro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rastro-mcp.yml
- group: auth
  href: https://artifacts.apis.io/rastro/well-known/rastro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rastro-security.txt
- group: auth
  href: https://artifacts.apis.io/rastro/well-known/rastro-rastro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rastro-rastro-security.txt
- group: agent
  href: https://artifacts.apis.io/rastro/well-known/rastro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rastro-well-known.yml
- group: other
  href: https://artifacts.apis.io/rastro/hosts/rastro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rastro-hosts.yml
- group: build
  href: https://artifacts.apis.io/rastro/integrations/rastro-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rastro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rastro/vendors/rastro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rastro-vendors.yml
- group: build
  href: https://artifacts.apis.io/rastro/packages/rastro-packages.yml
  title: ''
  type: SDKs
  url: packages/rastro-packages.yml
- group: build
  href: https://artifacts.apis.io/rastro/packages/rastro-packages.yml
  title: ''
  type: Packages
  url: packages/rastro-packages.yml
- group: auth
  href: https://artifacts.apis.io/rastro/authentication/rastro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rastro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rastro/security/rastro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rastro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rastro/security/rastro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rastro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rastro.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.rastro.ai/solutions/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rastro.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rastro.ai/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rastro.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.rastro.ai/help
- group: company
  title: ''
  type: Blog
  url: https://blog.rastro.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rastro-AI
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rastro.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.rastro.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rastro.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rastro.ai/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.rastro.ai/security
- group: build
  title: ''
  type: Integrations
  url: https://www.rastro.ai/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://www.rastro.ai/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rastro.ai/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.rastro.ai/security
created: '2026-12-23'
description: 'Rastro (Rastro AI, a Y Combinator-backed company) builds AI for catalog operations for manufacturers, distributors and retailers: it onboards supplier feeds, PDFs and sites, extracts and normalizes product attributes, maps SKUs to taxonomies such as ETIM, enriches and quality-checks product data, and exports channel-ready catalogs to PIMs and marketplaces. Developers reach it through the Rastro Public API (enrichment, catalogs, flows, activities, snapshots, taxonomy) and a local MCP server for agent-driven catalog workflows.'
image: https://www.rastro.ai/opengraph-image?415d8e4ebd745ca2
json_schemas:
- name: AddSchemaFieldRequest
  property_count: 11
  slug: rastro-add-schema-field-request
- name: CreateTransformActivityRequest
  property_count: 11
  slug: rastro-create-transform-activity-request
- name: EnrichRequest
  property_count: 40
  slug: rastro-enrich-request
- name: EnrichResponse
  property_count: 15
  slug: rastro-enrich-response
- name: JudgeCatalogRowsRequest
  property_count: 7
  slug: rastro-judge-catalog-rows-request
- name: PublicCreateCatalogRequest
  property_count: 12
  slug: rastro-public-create-catalog-request
jsonld:
- class_count: 51
  name: Rastro Context
  property_count: 228
  slug: rastro-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 23 tools listed.
  name: Rastro MCP Server
  slug: rastro
modified: '2026-12-23'
name: Rastro
nav: Providers
network: true
overview: 'Rastro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Activities API, Catalog Activities API, Catalog Schemas API, and 6 more. Tagged areas include Company, Product Data, Catalog Management, Data Enrichment, and Artificial Intelligence.


  The Rastro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rastro''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Rastro Plans Pricing
  plan_count: 2
  slug: rastro-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Rastro Rate Limits
  slug: rastro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Rastro API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 6
  slug: rastro-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.37
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 80.2
    developer_ergonomics: 64.5
    discoverability: 81.7
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Rastro Authentication
  slug: rastro-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rastro Domain Security
  slug: rastro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rastro Vulnerability Disclosure
  slug: rastro-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: rastro-create-and-save-activity
  slug: rastro-create-and-save-activity
  url: https://artifacts.apis.io/rastro/skills/rastro-create-and-save-activity.md
- name: rastro-enrich-products
  slug: rastro-enrich-products
  url: https://artifacts.apis.io/rastro/skills/rastro-enrich-products.md
- name: rastro-list-catalog-items
  slug: rastro-list-catalog-items
  url: https://artifacts.apis.io/rastro/skills/rastro-list-catalog-items.md
- name: rastro-run-flow
  slug: rastro-run-flow
  url: https://artifacts.apis.io/rastro/skills/rastro-run-flow.md
- name: rastro-stage-catalog-changes
  slug: rastro-stage-catalog-changes
  url: https://artifacts.apis.io/rastro/skills/rastro-stage-catalog-changes.md
slug: rastro
tags:
- Company
- Product Data
- Catalog Management
- Data Enrichment
- Artificial Intelligence
- Product Information Management
- E-Commerce
- MCP
website: https://www.rastro.ai/
---
