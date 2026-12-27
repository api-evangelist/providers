---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Georgia Commons Agentic Access
  operation_count: 19
  slug: georgiacommons-org-agentic-access
  summary_line: 19 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The bulk API from Georgia Commons — 2 operation(s) for bulk.
  name: Georgia Commons Bulk API
  slug: georgiacommons-org-bulk-api
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The chat API from Georgia Commons — 1 operation(s) for chat.
  name: Georgia Commons Chat API
  slug: georgiacommons-org-chat-api
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The coverage API from Georgia Commons — 4 operation(s) for coverage.
  name: Georgia Commons Coverage API
  slug: georgiacommons-org-coverage-api
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The documents API from Georgia Commons — 3 operation(s) for documents.
  name: Georgia Commons Documents API
  slug: georgiacommons-org-documents-api
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The Georgia Commons API API from Georgia Commons — 1 operation(s) for georgia commons api.
  name: Georgia Commons Georgia Commons API
  slug: georgiacommons-org-georgia-commons-api-api
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The Health API from Georgia Commons — 1 operation(s) for health.
  name: Georgia Commons Health API
  slug: georgiacommons-org-health-api
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The search API from Georgia Commons — 3 operation(s) for search.
  name: Georgia Commons Search API
  slug: georgiacommons-org-search-api
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The sitemap API from Georgia Commons — 1 operation(s) for sitemap.
  name: Georgia Commons Sitemap API
  slug: georgiacommons-org-sitemap-api
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The status API from Georgia Commons — 1 operation(s) for status.
  name: Georgia Commons Status API
  slug: georgiacommons-org-status-api
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The usage API from Georgia Commons — 1 operation(s) for usage.
  name: Georgia Commons Usage API
  slug: georgiacommons-org-usage-api
- baseURL: https://api.georgiacommons.org
  baseurl_source: declared
  description: The verify API from Georgia Commons — 1 operation(s) for verify.
  name: Georgia Commons Verify API
  slug: georgiacommons-org-verify-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/georgiacommons-org/capabilities/georgiacommons-org-capability-edges.yml
  title: Georgia Commons Business Capability Map
  type: CapabilityMap
  url: capabilities/georgiacommons-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/georgiacommons-org/agentic-access/georgiacommons-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/georgiacommons-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/georgiacommons-org/rules/georgiacommons-org-rules.yml
  title: ''
  type: Spectral
  url: rules/georgiacommons-org-rules.yml
- group: design
  href: https://artifacts.apis.io/georgiacommons-org/json-ld/georgiacommons-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/georgiacommons-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/georgiacommons-org/vocabulary/georgiacommons-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/georgiacommons-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/georgiacommons-org/data-model/georgiacommons-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/georgiacommons-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/georgiacommons-org/conventions/georgiacommons-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/georgiacommons-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/georgiacommons-org/errors/georgiacommons-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/georgiacommons-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/georgiacommons-org/conformance/georgiacommons-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/georgiacommons-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/georgiacommons-org/llms/georgiacommons-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/georgiacommons-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/georgiacommons-org/mcp/georgiacommons-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/georgiacommons-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/georgiacommons-org/hosts/georgiacommons-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/georgiacommons-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/georgiacommons-org/vendors/georgiacommons-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/georgiacommons-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://georgiacommons.org/terms
- group: operate
  title: ''
  type: Support
  url: https://georgiacommons.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://georgiacommons.org/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://georgiacommons.org/api
- group: auth
  href: https://artifacts.apis.io/georgiacommons-org/authentication/georgiacommons-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/georgiacommons-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/georgiacommons-org/security/georgiacommons-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/georgiacommons-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://georgiacommons.org/
created: '2026-11-09'
description: Georgia Commons provides free, searchable access to Georgia state government documents including bills, Supreme Court opinions, the Georgia Code, and legislative transcripts. It aggregates public records with plain-language summaries, supporting open data and civic engagement across the state.
image: https://georgiacommons.org/og?v=2
json_schemas:
- name: AskRequest
  property_count: 6
  slug: georgiacommons-org-ask-request
- name: PageResponse
  property_count: 4
  slug: georgiacommons-org-page-response
- name: ResolveResponse
  property_count: 4
  slug: georgiacommons-org-resolve-response
- name: SearchResponse
  property_count: 11
  slug: georgiacommons-org-search-response
- name: VerifyBody
  property_count: 3
  slug: georgiacommons-org-verify-body
jsonld:
- class_count: 15
  name: Georgiacommons Org Context
  property_count: 89
  slug: georgiacommons-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.georgiacommons.org.
  name: Georgia Commons MCP Server
  slug: georgiacommons-org-mcp-yml
modified: '2026-11-09'
name: Georgia Commons
nav: Providers
network: true
overview: 'Georgia Commons publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Bulk API, Chat API, Coverage API, and 8 more. Tagged areas include Bills, Court Opinions, Code, Meetings, and Public Data.


  The Georgia Commons catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Georgia Commons'' developer surface includes support, API reference, authentication, and 17 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Georgia Commons API Rules
  rule_count: 47
  severity_counts:
    error: 38
    hint: 0
    info: 6
    warn: 3
  slug: georgiacommons-org-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 13.3
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.2
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/georgiacommons-org/georgiacommons-org-2026-12-08T211821.png
security:
- kind: authentication
  name: Georgia Commons Authentication
  slug: georgiacommons-org-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Georgia Commons Domain Security
  slug: georgiacommons-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: georgiacommons-org
tags:
- Bills
- Court Opinions
- Code
- Meetings
- Public Data
- Government Documents
- AI Assistant
website: https://georgiacommons.org/
---
