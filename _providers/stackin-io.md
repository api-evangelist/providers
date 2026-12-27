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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Stackin Agentic Access
  operation_count: 44
  slug: stackin-io-agentic-access
  summary_line: 44 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.stackin.io/api/v1
  baseurl_source: declared
  description: REST API for Brazilian fiscal documents - issue, consult, cancel and correct NF-e (goods) and NFS-e (services), manage clients and items, look up taxpayers and fiscal reference codes, calculate IBS/CB
  name: Stackin API
  slug: stackin-io-api
- description: Hosted remote MCP server (streamable HTTP, OAuth) exposing Stackin fiscal-document tools - issuing, consulting, cancelling and correcting NF-e and NFS-e, received invoices, fiscal code lookups, client
  name: Stackin MCP Server
  slug: stackin-io-mcp
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/stackin-io/agentic-access/stackin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stackin-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stackin-io/finops/stackin-io-finops.yml
  title: ''
  type: FinOps
  url: finops/stackin-io-finops.yml
- group: agent
  href: https://artifacts.apis.io/stackin-io/llms/stackin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackin-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/stackin-io/well-known/stackin-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stackin-io-app-security.txt
- group: build
  href: https://artifacts.apis.io/stackin-io/integrations/stackin-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/stackin-io-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://app.stackin.io/status
- group: operate
  href: https://artifacts.apis.io/stackin-io/rate-limits/stackin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stackin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stackin-io/plans/stackin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stackin-io/rules/stackin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/stackin-io-rules.yml
- group: design
  href: https://artifacts.apis.io/stackin-io/json-ld/stackin-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stackin-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/stackin-io/vocabulary/stackin-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackin-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stackin-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stackin-io/data-model/stackin-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stackin-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/stackin-io/conventions/stackin-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stackin-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/stackin-io/conventions/stackin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stackin-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/stackin-io/sandbox/stackin-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stackin-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/stackin-io/authentication/stackin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackin-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/stackin-io/errors/stackin-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stackin-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stackin-io/conformance/stackin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackin-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/stackin-io/mcp/stackin-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/stackin-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/stackin-io/mcp/stackin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stackin-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stackin-io/well-known/stackin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stackin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/stackin-io/hosts/stackin-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackin-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackin-io/vendors/stackin-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackin-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/stackin-io/packages/stackin-io-packages.yml
  title: ''
  type: SDKs
  url: packages/stackin-io-packages.yml
- group: build
  href: https://artifacts.apis.io/stackin-io/packages/stackin-io-packages.yml
  title: ''
  type: Packages
  url: packages/stackin-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stackin.io/blog/quickstart
- group: auth
  href: https://artifacts.apis.io/stackin-io/security/stackin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackin.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stackin.io
- group: commercial
  title: ''
  type: Pricing
  url: https://app.stackin.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.stackin.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.stackin.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://wa.me/554888135243
- group: start
  title: ''
  type: SignUp
  url: https://app.stackin.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.stackin.io/login
- group: company
  title: ''
  type: Blog
  url: https://docs.stackin.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stackin.io/en/api
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.stackin.io/llms.txt
- group: build
  title: ''
  type: Postman
  url: https://docs.stackin.io/stackin.postman_collection.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stackin-io
- group: commercial
  href: https://artifacts.apis.io/stackin-io/terms/stackin-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stackin-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stackin-io/privacy/stackin-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stackin-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stackin-io/eligibility/stackin-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stackin-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stackin-io/ai-preferences/stackin-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stackin-io-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackin-io/stackin-mcp-plugin
created: '2026-10-31'
description: Stackin provides a Brazilian fiscal API platform that enables developers to issue electronic invoices (NF-e) and service invoices (NFS-e) via a simple REST interface. The service handles document generation, tax calculation, and submission to government tax authorities, offering both sandbox (free) and production environments with dashboards for tracking. It aims to simplify compliance for SaaS, e‑commerce, and ERP solutions in Brazil.
finops:
- has_sources: true
  method: derived
  name: Stackin Finops
  primary_unit: ''
  service_category: ''
  slug: stackin-io-finops
  template: true
image: https://app.stackin.io/logo.svg
json_schemas:
- name: CatalogItem
  property_count: 30
  slug: stackin-io-catalog-item
- name: CatalogItemUpdate
  property_count: 23
  slug: stackin-io-catalog-item-update
- name: CatalogItemUpsert
  property_count: 23
  slug: stackin-io-catalog-item-upsert
- name: CompanyReadiness
  property_count: 16
  slug: stackin-io-company-readiness
- name: IssueRequest
  property_count: 35
  slug: stackin-io-issue-request
- name: PostStackinRequest
  property_count: 4
  slug: stackin-io-post-stackin-request
- name: UpdatedCompany
  property_count: 18
  slug: stackin-io-updated-company
jsonld:
- class_count: 1
  name: Stackin Io Context
  property_count: 4
  slug: stackin-io-context
layout: provider
mcp_servers:
- description: Stackin hosted remote MCP server (serverInfo stackin 0.24.0) for issuing, consulting and cancelling Brazilian NF-e and NFS-e fiscal documents.
  name: Stackin MCP server
  slug: stackin
modified: '2026-12-07'
name: Stackin
nav: Providers
network: true
overview: 'Stackin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Finance, Tax, Brazil, Invoicing, and Software-as-a-Service.


  The Stackin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stackin''s developer surface includes sandbox, authentication, getting-started guide, documentation, pricing, support, signup flow, and 39 more developer resources.'
plans:
- name: Stackin Plans Pricing
  plan_count: 4
  slug: stackin-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Stackin Rate Limits
  slug: stackin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Stackin API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 10
  slug: stackin-io-rules
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.1
  coverage:
    artifact_dirs: 41
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 79.7
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stackin-io/stackin-io-2026-11-03T143710.png
security:
- kind: authentication
  name: Stackin Authentication
  slug: stackin-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stackin Domain Security
  slug: stackin-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: stackin-io-cancel-or-correct-invoice
  slug: stackin-io-cancel-or-correct-invoice
  url: https://artifacts.apis.io/stackin-io/skills/stackin-io-cancel-or-correct-invoice.md
- name: invoice
  slug: stackin-io-invoice
  url: https://artifacts.apis.io/stackin-io/skills/stackin-io-invoice.md
- name: stackin-io-issue-invoice
  slug: stackin-io-issue-invoice
  url: https://artifacts.apis.io/stackin-io/skills/stackin-io-issue-invoice.md
- name: stackin-io-received-invoices
  slug: stackin-io-received-invoices
  url: https://artifacts.apis.io/stackin-io/skills/stackin-io-received-invoices.md
slug: stackin-io
tags:
- Finance
- Tax
- Brazil
- Invoicing
- Software-as-a-Service
website: https://stackin.io/
---
