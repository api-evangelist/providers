---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Contact database API for AI agents
  name: LeadMCP API
  slug: leadmcp-api
- baseURL: https://api.leadmcp.ai
  baseurl_source: declared
  description: 'LeadMCP API as documented publicly: 32 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: LeadMCP API
  slug: leadmcp-ai-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/leadmcp-ai/capabilities/leadmcp-ai-capability-edges.yml
  title: LeadMCP Business Capability Map
  type: CapabilityMap
  url: capabilities/leadmcp-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/leadmcp-ai/plans/leadmcp-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadmcp-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadmcp-ai/rules/leadmcp-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/leadmcp-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/leadmcp-ai/json-ld/leadmcp-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadmcp-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadmcp-ai/vocabulary/leadmcp-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadmcp-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadmcp-ai/data-model/leadmcp-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadmcp-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/leadmcp-ai/changelog/leadmcp-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leadmcp-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/leadmcp-ai/authentication/leadmcp-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadmcp-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadmcp-ai/errors/leadmcp-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadmcp-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leadmcp-ai/conformance/leadmcp-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadmcp-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadmcp-ai/llms/leadmcp-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadmcp-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/leadmcp-ai/mcp/leadmcp-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadmcp-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leadmcp-ai/well-known/leadmcp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadmcp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadmcp-ai/hosts/leadmcp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadmcp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadmcp-ai/vendors/leadmcp-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadmcp-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://leadmcp.ai/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.leadmcp.ai/docs/v1/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.leadmcp.ai/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.leadmcp.ai\
- group: auth
  href: https://artifacts.apis.io/leadmcp-ai/security/leadmcp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadmcp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadmcp.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leadmcp.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.leadmcp.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://leadmcp.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadmcp.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadmcp.ai/terms
coverage:
  checked: '2026-11-15'
  detail: Documentation provides HTML reference but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.leadmcp.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LeadMCP provides a sales stack built for AI agents, offering a contact database with over 375M contacts, 64M verified work emails, and 45M phone numbers. The platform delivers unlimited B2B leads, free counting, and flat‑rate pricing, enabling AI agents to query, enrich, and export contact data via a simple MCP interface.
json_schemas:
- name: GetV1AccountResponse
  property_count: 6
  slug: leadmcp-ai-get-v1-account-response
- name: GetV1ExportsResponse
  property_count: 20
  slug: leadmcp-ai-get-v1-exports-response
- name: GetV1HealthResponse
  property_count: 6
  slug: leadmcp-ai-get-v1-health-response
- name: PostCompaniesSearchRequest
  property_count: 32
  slug: leadmcp-ai-post-companies-search-request
- name: PostV1ContactsCountResponse
  property_count: 6
  slug: leadmcp-ai-post-v1-contacts-count-response
- name: PostV1ContactsSearchResponse
  property_count: 7
  slug: leadmcp-ai-post-v1-contacts-search-response
- name: PostV1EnrichmentsResponse
  property_count: 6
  slug: leadmcp-ai-post-v1-enrichments-response
- name: PostV1ExportsResponse
  property_count: 6
  slug: leadmcp-ai-post-v1-exports-response
jsonld:
- class_count: 11
  name: Leadmcp Ai Context
  property_count: 61
  slug: leadmcp-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.leadmcp.ai requiring an API key.
  name: LeadMCP MCP Server
  slug: leadmcp-ai-mcp-yml
modified: '2026-11-15'
name: LeadMCP
nav: Providers
network: true
overview: 'LeadMCP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Contacts, B2B, and Lead Generation.


  The LeadMCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LeadMCP''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, and 20 more developer resources.'
plans:
- name: LeadMCP Plans Pricing
  plan_count: 2
  slug: leadmcp-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: LeadMCP API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: leadmcp-ai-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 37.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.03
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 63.3
    operational_transparency: 14.3
  previous_composite: 38.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadmcp-ai/leadmcp-ai-2026-12-08T224130.png
security:
- kind: authentication
  name: LeadMCP Authentication
  slug: leadmcp-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LeadMCP Domain Security
  slug: leadmcp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leadmcp-ai
tags:
- Artificial Intelligence
- Sales
- Contacts
- B2B
- Lead Generation
website: https://leadmcp.ai/
---
