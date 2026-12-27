---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CompanyRegistryAPI.com (Coragrid) Agentic Access
  operation_count: 2
  slug: companyregistryapi-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.companyregistryapi.com
  baseurl_source: declared
  description: 'Free, keyless, read-only JSON API at api.companyregistryapi.com to search official company registers by name prefix or business ID, read a company by permanent ID, and list its current officers. Rate '
  name: Company Registry API
  slug: company-registry-api
- description: Remote MCP server over streamable HTTP, no authentication, exposing search_companies and get_company tools that read the same company records as the free JSON API.
  name: Company Registry API MCP Server
  slug: company-registry-api-mcp-server
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/companyregistryapi-com/conventions/companyregistryapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/companyregistryapi-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/companyregistryapi-com/rate-limits/companyregistryapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/companyregistryapi-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/companyregistryapi-com/json-ld/companyregistryapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/companyregistryapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/companyregistryapi-com/vocabulary/companyregistryapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/companyregistryapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/companyregistryapi-com/data-model/companyregistryapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/companyregistryapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/companyregistryapi-com/errors/companyregistryapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/companyregistryapi-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/companyregistryapi-com/mcp/companyregistryapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/companyregistryapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/companyregistryapi-com/mcp/companyregistryapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/companyregistryapi-com-mcp.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.companyregistryapi.com`
- group: agent
  href: https://artifacts.apis.io/companyregistryapi-com/agentic-access/companyregistryapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/companyregistryapi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/companyregistryapi-com/rules/companyregistryapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/companyregistryapi-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/companyregistryapi-com/authentication/companyregistryapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/companyregistryapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/companyregistryapi-com/conformance/companyregistryapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/companyregistryapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/companyregistryapi-com/llms/companyregistryapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/companyregistryapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/companyregistryapi-com/hosts/companyregistryapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/companyregistryapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/companyregistryapi-com/vendors/companyregistryapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/companyregistryapi-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/companyregistryapi-com/security/companyregistryapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/companyregistryapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://companyregistryapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://companyregistryapi.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://companyregistryapi.com/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://companyregistryapi.com/api.md
- group: operate
  title: ''
  type: Support
  url: https://companyregistryapi.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://companyregistryapi.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://companyregistryapi.com/terms-of-service
created: '2026-12-02'
description: CompanyRegistryAPI.com (Coragrid) offers a free, read‑only company registry API that provides searchable company data by name or identifier without requiring an API key. The service mirrors Coragrid’s public data, delivering consistent field names and permanent IDs across its three endpoints for company search, officer lookup, and basic company details. It is intended for developers needing quick access to corporate information for research, compliance, or integration purposes, with optional upgrade paths for full Coragrid credentials.
image: https://companyregistryapi.com/assets/social-card.png?v=735315ae99ef27fd
json_schemas:
- name: CompanyEnvelope
  property_count: 2
  slug: companyregistryapi-com-company-envelope
- name: OfficerPage
  property_count: 6
  slug: companyregistryapi-com-officer-page
- name: SearchPage
  property_count: 7
  slug: companyregistryapi-com-search-page
jsonld:
- class_count: 12
  name: Companyregistryapi Com Context
  property_count: 57
  slug: companyregistryapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.companyregistryapi.com; 2 tools listed.
  name: CompanyRegistryAPI.com MCP server
  slug: companyregistryapi-com-mcp-server
modified: '2026-12-16'
name: CompanyRegistryAPI.com (Coragrid)
nav: Providers
network: true
overview: 'CompanyRegistryAPI.com (Coragrid) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Company Registry API, and 1 more. Tagged areas include Company Data, Search, Registry, Free Tier, and International.


  The CompanyRegistryAPI.com (Coragrid) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CompanyRegistryAPI.com (Coragrid)''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 19 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 1
  name: CompanyRegistryAPI.com (Coragrid) Rate Limits
  slug: companyregistryapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: CompanyRegistryAPI.com (Coragrid) API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: companyregistryapi-com-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 48.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 83.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CompanyRegistryAPI.com (Coragrid) Authentication
  slug: companyregistryapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CompanyRegistryAPI.com (Coragrid) Domain Security
  slug: companyregistryapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: companyregistryapi-com
tags:
- Company Data
- Search
- Registry
- Free Tier
- International
- JSON
- Coragrid
website: https://companyregistryapi.com/
---
