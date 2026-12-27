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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CompanyData Agentic Access
  operation_count: 4
  slug: companydata-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://app.companydata.com
  baseurl_source: declared
  description: Company search and export
  name: CompanyData Company API
  slug: companydata-com-company-api
- baseURL: https://app.companydata.com
  baseurl_source: declared
  description: 'Parent-subsidiary relationships and worldwide corporate groups via HQ ID fields and the worldwideHeadquarterID filter. Guide: https://companydata.com/api-docs/use-cases/corporate-structure/'
  name: CompanyData Corporate Structure API
  slug: companydata-com-corporate-structure-api
- baseURL: https://app.companydata.com
  baseurl_source: declared
  description: 'Domain enrichment: download a public web page and extract the registration and VAT numbers and legal names that identify the company behind it via GET /api/website/html, then resolve them with company'
  name: CompanyData Domain Enrichment API
  slug: companydata-com-domain-enrichment-api
- baseURL: https://app.companydata.com
  baseurl_source: declared
  conformant_ops: 1
  description: City name autocomplete via GET /api/cities. Province and region names are exact-match filters on search/export (provinceName, regionName); use values as stored in the database.
  name: CompanyData Lookup API
  slug: companydata-com-lookup-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/companydata-com/capabilities/companydata-com-capability-edges.yml
  title: CompanyData Business Capability Map
  type: CapabilityMap
  url: capabilities/companydata-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/companydata-com/integrations/companydata-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/companydata-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/companydata-com/agentic-access/companydata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/companydata-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/companydata-com/rate-limits/companydata-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/companydata-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/companydata-com/plans/companydata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/companydata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/companydata-com/rules/companydata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/companydata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/companydata-com/json-ld/companydata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/companydata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/companydata-com/vocabulary/companydata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/companydata-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/companydata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/companydata-com/data-model/companydata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/companydata-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/companydata-com/conventions/companydata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/companydata-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/companydata-com/errors/companydata-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/companydata-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/companydata-com/errors/companydata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/companydata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/companydata-com/conformance/companydata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/companydata-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/companydata-com/overlays/companydata-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/companydata-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/companydata-com/llms/companydata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/companydata-com-llms.txt
- group: build
  href: https://artifacts.apis.io/companydata-com/mcp/companydata-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/companydata-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/companydata-com/mcp/companydata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/companydata-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/companydata-com/hosts/companydata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/companydata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/companydata-com/vendors/companydata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/companydata-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/companydata-com/packages/companydata-com-packages.yml
  title: ''
  type: Packages
  url: packages/companydata-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://companydata.com/world/security/
- group: company
  title: ''
  type: Newsroom
  url: https://companydata.com/world/media/
- group: auth
  href: https://artifacts.apis.io/companydata-com/authentication/companydata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/companydata-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/companydata-com/security/companydata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/companydata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://companydata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://companydata.com/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://companydata.com/api-docs/quickstart/
- group: build
  title: ''
  type: SDKs
  url: https://companydata.com/api-docs/sdks/
- group: operate
  title: ''
  type: Support
  url: https://help.companydata.com/
- group: company
  title: ''
  type: Blog
  url: https://companydata.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://companydata.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.companydata.com/signup-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/companydatacom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/companydata-official
- group: commercial
  title: ''
  type: TermsOfService
  url: https://companydata.com/bold-platform-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://companydata.com/privacy-statement/
- group: company
  title: ''
  type: AboutUs
  url: https://companydata.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://companydata.com/contact/
- group: commercial
  href: https://artifacts.apis.io/companydata-com/terms/companydata-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/companydata-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/companydata-com/privacy/companydata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/companydata-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/companydata-com/eligibility/companydata-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/companydata-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/companydata-com/data-license/companydata-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/companydata-com-data-license.yml
created: '2026-11-04'
description: CompanyData (CompanyData.com, operated by CompanyData BV in the Netherlands and built on the foundation of BoldData, founded 2009) connects company information from official public business registries worldwide. It offers a real-time Company Data API, KYC and KYB verification APIs, company enrichment and domain enrichment endpoints, bulk CSV/Parquet data downloads, B2B lead and mailing lists across 190+ countries, CRM enrichment (e.g. HubSpot), SDKs and an MCP server for AI tools covering company search and enrichment.
image: https://companydata.com/images/companydatacom-color-logo.svg
json_schemas:
- name: CompanySearchResponse
  property_count: 3
  slug: companydata-com-company-search-response
- name: ScrollCompanyExportResponse
  property_count: 2
  slug: companydata-com-scroll-company-export-response
- name: StandardCompanyListResponse
  property_count: 2
  slug: companydata-com-standard-company-list-response
jsonld:
- class_count: 9
  name: Companydata Com Context
  property_count: 30
  slug: companydata-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at companydata.com requiring an API key; 3 tools listed.
  name: CompanyData MCP server
  slug: companydata-mcp
modified: '2026-11-04'
name: CompanyData
nav: Providers
network: true
overview: 'CompanyData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Company API, Corporate Structure API, Domain Enrichment API, and 1 more. Tagged areas include Company, Company Data, Business Registry, B2B Data, and Data Enrichment.


  The CompanyData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CompanyData''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: CompanyData Plans Pricing
  plan_count: 9
  slug: companydata-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: CompanyData Rate Limits
  slug: companydata-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: CompanyData API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: companydata-com-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 58.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.6
  coverage:
    artifact_dirs: 33
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 48.3
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CompanyData Authentication
  slug: companydata-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CompanyData Domain Security
  slug: companydata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: enrich-and-export-companies
  slug: companydata-com-enrich-and-export-companies
  url: https://artifacts.apis.io/companydata-com/skills/companydata-com-enrich-and-export-companies.md
- name: resolve-website-to-company
  slug: companydata-com-resolve-website-to-company
  url: https://artifacts.apis.io/companydata-com/skills/companydata-com-resolve-website-to-company.md
- name: search-companies
  slug: companydata-com-search-companies
  url: https://artifacts.apis.io/companydata-com/skills/companydata-com-search-companies.md
slug: companydata-com
tags:
- Company
- Company Data
- Business Registry
- B2B Data
- Data Enrichment
- KYC
- KYB
- Lead Generation
- MCP
website: https://companydata.com/
---
