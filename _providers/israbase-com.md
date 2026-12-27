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
    consent_identity: signal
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IsraBase Agentic Access
  operation_count: 10
  slug: israbase-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://israbase.com
  baseurl_source: declared
  description: The Companies API from IsraBase — 4 operation(s) for companies.
  name: IsraBase Companies API
  slug: israbase-com-companies-api
- baseURL: https://israbase.com
  baseurl_source: declared
  description: The Company API from IsraBase — 1 operation(s) for company.
  name: IsraBase Company API
  slug: israbase-com-company-api
- baseURL: https://israbase.com
  baseurl_source: declared
  description: The Marketplace API from IsraBase — 1 operation(s) for marketplace.
  name: IsraBase Marketplace API
  slug: israbase-com-marketplace-api
- baseURL: https://israbase.com
  baseurl_source: declared
  description: The Nonprofit API from IsraBase — 1 operation(s) for nonprofit.
  name: IsraBase Nonprofit API
  slug: israbase-com-nonprofit-api
- baseURL: https://israbase.com
  baseurl_source: declared
  description: The Partnership API from IsraBase — 1 operation(s) for partnership.
  name: IsraBase Partnership API
  slug: israbase-com-partnership-api
- baseURL: https://israbase.com
  baseurl_source: declared
  description: The Search API from IsraBase — 1 operation(s) for search.
  name: IsraBase Search API
  slug: israbase-com-search-api
- baseURL: https://israbase.com
  baseurl_source: declared
  description: The Stats API from IsraBase — 1 operation(s) for stats.
  name: IsraBase Stats API
  slug: israbase-com-stats-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/israbase-com/agentic-access/israbase-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/israbase-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/israbase-com/rate-limits/israbase-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/israbase-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/israbase-com/rules/israbase-com-rules.yml
  title: ''
  type: Spectral
  url: rules/israbase-com-rules.yml
- group: design
  href: https://artifacts.apis.io/israbase-com/json-ld/israbase-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/israbase-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/israbase-com/vocabulary/israbase-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/israbase-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/israbase-com/data-model/israbase-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/israbase-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/israbase-com/errors/israbase-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/israbase-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/israbase-com/conformance/israbase-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/israbase-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/israbase-com/mcp/israbase-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/israbase-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/israbase-com/mcp/israbase-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/israbase-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/israbase-com/well-known/israbase-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/israbase-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/israbase-com/hosts/israbase-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/israbase-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/israbase-com/vendors/israbase-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/israbase-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.israbase.com/sign-in
- group: auth
  href: https://artifacts.apis.io/israbase-com/authentication/israbase-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/israbase-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/israbase-com/security/israbase-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/israbase-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://israbase.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://israbase.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://israbase.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://israbase.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://israbase.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://israbase.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://israbase.com/blog
- group: operate
  title: ''
  type: Support
  url: https://israbase.com/contact
created: '2026-11-12'
description: IsraBase provides an open data platform that aggregates public company registration information from the Israeli Companies Registry (רשם החברות). It offers searchable details such as company name, registration number, status, address, and purpose, sourced from data.gov.il. The service presents this information in Hebrew without requiring a government account, and includes an API and MCP server for developers to access the data programmatically.
image: https://israbase.com/favicon.ico
jsonld:
- class_count: 2
  name: Israbase Com Context
  property_count: 1
  slug: israbase-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at israbase.com.
  name: IsraBase MCP Server
  slug: israbase-com-mcp-yml
modified: '2026-11-12'
name: IsraBase
nav: Providers
network: true
overview: 'IsraBase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Companies API, Company API, Marketplace API, and 4 more. Tagged areas include Data, Israel, Companies, Registry, and Open Data.


  The IsraBase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IsraBase''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 19 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 4
  name: IsraBase Rate Limits
  slug: israbase-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: IsraBase API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: israbase-com-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    base: 43.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 60.9
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/israbase-com/israbase-com-2026-12-08T221402.png
security:
- kind: authentication
  name: IsraBase Authentication
  slug: israbase-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: IsraBase Domain Security
  slug: israbase-com-domain-security
  summary_line: TLSv1.3
slug: israbase-com
tags:
- Data
- Israel
- Companies
- Registry
- Open Data
website: https://israbase.com/
---
