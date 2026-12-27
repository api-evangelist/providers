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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Instadram Agentic Access
  operation_count: 24
  slug: instadram-me-agentic-access
  summary_line: 24 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.instadram.me/v1
  baseurl_source: declared
  description: User activity operations
  name: Instadram Activity API
  slug: instadram-me-activity-api
- baseURL: https://api.instadram.me/v1
  baseurl_source: declared
  description: Bottle management operations
  name: Instadram Bottles API
  slug: instadram-me-bottles-api
- baseURL: https://api.instadram.me/v1
  baseurl_source: declared
  description: Cocktail recipe operations
  name: Instadram Cocktails API
  slug: instadram-me-cocktails-api
- baseURL: https://api.instadram.me/v1
  baseurl_source: declared
  description: Collection management operations
  name: Instadram Collections API
  slug: instadram-me-collections-api
- baseURL: https://api.instadram.me/v1
  baseurl_source: declared
  description: Bourbon expression operations
  name: Instadram Expressions API
  slug: instadram-me-expressions-api
- baseURL: https://api.instadram.me/v1
  baseurl_source: declared
  description: Search operations
  name: Instadram Search API
  slug: instadram-me-search-api
- baseURL: https://api.instadram.me/v1
  baseurl_source: declared
  description: User profile and collection operations
  name: Instadram Users API
  slug: instadram-me-users-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/instadram-me/capabilities/instadram-me-capability-edges.yml
  title: Instadram Business Capability Map
  type: CapabilityMap
  url: capabilities/instadram-me-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/instadram-me/agentic-access/instadram-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instadram-me-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/instadram-me/rules/instadram-me-rules.yml
  title: ''
  type: Spectral
  url: rules/instadram-me-rules.yml
- group: design
  href: https://artifacts.apis.io/instadram-me/json-ld/instadram-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/instadram-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/instadram-me/vocabulary/instadram-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instadram-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/instadram-me/data-model/instadram-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instadram-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/instadram-me/conformance/instadram-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instadram-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/instadram-me/llms/instadram-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instadram-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/instadram-me/mcp/instadram-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/instadram-me-mcp.yml
- group: agent
  href: https://artifacts.apis.io/instadram-me/well-known/instadram-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instadram-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/instadram-me/hosts/instadram-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instadram-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/instadram-me/vendors/instadram-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instadram-me-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://instadram.me/sign-in
- group: auth
  href: https://artifacts.apis.io/instadram-me/authentication/instadram-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instadram-me-authentication.yml
- group: auth
  href: https://artifacts.apis.io/instadram-me/security/instadram-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instadram-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instadram.me/
- group: operate
  title: ''
  type: Support
  url: https://instadram.me/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instadram.me/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instadram.me/terms
created: '2026-11-12'
description: 'instadram-me is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://instadram.me/og-bottle-scan.jpg
json_schemas:
- name: Activity
  property_count: 10
  slug: instadram-me-activity
- name: AddBottleRequest
  property_count: 13
  slug: instadram-me-add-bottle-request
- name: Bottle
  property_count: 22
  slug: instadram-me-bottle
- name: Cocktail
  property_count: 11
  slug: instadram-me-cocktail
- name: Expression
  property_count: 21
  slug: instadram-me-expression
- name: UpdateBottleRequest
  property_count: 11
  slug: instadram-me-update-bottle-request
jsonld:
- class_count: 18
  name: Instadram Me Context
  property_count: 74
  slug: instadram-me-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.instadram.me.
  name: Instadram MCP Server
  slug: instadram-me-mcp-yml
modified: '2026-11-12'
name: Instadram
nav: Providers
network: true
overview: 'Instadram publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Activity API, Bottles API, Cocktails API, and 4 more. Tagged areas include Whiskey inventory, Bottle scanner, and Tasting journal.


  The Instadram catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Instadram''s developer surface includes authentication, support, and 17 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Instadram API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 6
  slug: instadram-me-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/instadram-me/instadram-me-2026-12-08T220804.png
security:
- kind: authentication
  name: Instadram Authentication
  slug: instadram-me-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Instadram Domain Security
  slug: instadram-me-domain-security
  summary_line: TLSv1.3 · HSTS
slug: instadram-me
tags:
- Whiskey inventory
- Bottle scanner
- Tasting journal
website: https://instadram.me/
---
