---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: LawDiver Agentic Access
  operation_count: 12
  slug: lawdiver-com-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://lawdiver.com/api/v1
  baseurl_source: declared
  description: LawDiver REST API v1 (published OpenAPI 3.1 at lawdiver.com/openapi.json) for searching, retrieving and cite-checking U.S. case law and statutes, plus product-scoped tax, trademark and immigration end
  name: LawDiver API
  slug: lawdiver-api
- description: LawDiver API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider's own document.
  name: LawDiver API
  slug: lawdiver-com-api
- description: Hosted remote MCP servers (Streamable HTTP) giving AI assistants search, opinion retrieval and cite-check over the LawDiver caselaw corpus at /mcp, with separate tax, trademark and immigration servers
  name: LawDiver MCP Server
  slug: lawdiver-mcp
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/lawdiver-com/rate-limits/lawdiver-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lawdiver-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lawdiver-com/plans/lawdiver-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lawdiver-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lawdiver-com/json-ld/lawdiver-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lawdiver-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lawdiver-com/vocabulary/lawdiver-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lawdiver-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lawdiver-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lawdiver-com/data-model/lawdiver-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lawdiver-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/lawdiver-com/agentic-access/lawdiver-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lawdiver-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lawdiver-com/rules/lawdiver-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lawdiver-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/lawdiver-com/authentication/lawdiver-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lawdiver-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lawdiver-com/errors/lawdiver-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lawdiver-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lawdiver-com/conformance/lawdiver-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lawdiver-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lawdiver-com/llms/lawdiver-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lawdiver-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lawdiver-com/mcp/lawdiver-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lawdiver-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lawdiver-com/well-known/lawdiver-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lawdiver-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lawdiver-com/hosts/lawdiver-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lawdiver-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lawdiver-com/vendors/lawdiver-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lawdiver-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://lawdiver.com/security
- group: start
  title: ''
  type: Login
  url: https://lawdiver.com/login
- group: auth
  href: https://artifacts.apis.io/lawdiver-com/security/lawdiver-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawdiver-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lawdiver.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lawdiver.com/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://lawdiver.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://lawdiver.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://lawdiver.com/docs/api#getting-started
- group: operate
  title: ''
  type: Support
  url: https://lawdiver.com/support
- group: company
  title: ''
  type: Blog
  url: https://lawdiver.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lawdiver.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lawdiver.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lawdiver.com/privacy
- group: commercial
  href: https://artifacts.apis.io/lawdiver-com/terms/lawdiver-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lawdiver-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lawdiver-com/privacy/lawdiver-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lawdiver-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lawdiver-com/eligibility/lawdiver-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lawdiver-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lawdiver-com/ai-preferences/lawdiver-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lawdiver-com-ai-preferences.yml
created: '2026-10-29'
description: LawDiver is a free legal research platform offering a Westlaw and Lexis alternative, with search, retrieval and cite-check over U.S. court opinions, statutes, regulations, court rules, treaties and specialty tax, trademark and immigration corpora. It offers a REST API under /api/v1 with product-scoped keys (ld_live_, ld_tax_, ld_tm_, ld_imm_) licensed for commercial use, and hosts remote MCP servers over Streamable HTTP at lawdiver.com/mcp (plus /tax, /trademark and /immigration). The caselaw connector is listed in the Claude directory and is an approved ChatGPT app, connected via OAuth sign-in.
image: https://lawdiver.com/logo.png
json_schemas:
- name: GetApiV1CasesIdGoodlawCheckResponse
  property_count: 7
  slug: lawdiver-com-get-api-v1-cases-id-goodlaw-check-response
- name: GetApiV1CasesIdResponse
  property_count: 9
  slug: lawdiver-com-get-api-v1-cases-id-response
- name: GetApiV1CitecheckJobsIdResponse
  property_count: 16
  slug: lawdiver-com-get-api-v1-citecheck-jobs-id-response
- name: PostApiV1CitationsResolveResponse
  property_count: 6
  slug: lawdiver-com-post-api-v1-citations-resolve-response
- name: PostApiV1CitecheckDocumentResponse
  property_count: 11
  slug: lawdiver-com-post-api-v1-citecheck-document-response
- name: PostSearchRequest
  property_count: 5
  slug: lawdiver-com-post-search-request
jsonld:
- class_count: 36
  name: Lawdiver Com Context
  property_count: 63
  slug: lawdiver-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at lawdiver.com requiring OAuth.
  name: LawDiver MCP servers
  slug: lawdiver-mcp-servers
modified: '2026-12-06'
name: LawDiver
nav: Providers
network: true
overview: 'LawDiver publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs. Tagged areas include Company, Legal Tech, Legal Research, Free, and Case Law.


  The LawDiver catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LawDiver''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: LawDiver Plans Pricing
  plan_count: 1
  slug: lawdiver-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: LawDiver Rate Limits
  slug: lawdiver-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: LawDiver API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: lawdiver-com-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.44
  coverage:
    artifact_dirs: 36
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 50.2
    developer_ergonomics: 62.1
    discoverability: 66.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lawdiver-com/lawdiver-com-2026-11-03T134717.png
security:
- kind: authentication
  name: LawDiver Authentication
  slug: lawdiver-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: LawDiver Domain Security
  slug: lawdiver-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lawdiver-com
tags:
- Company
- Legal Tech
- Legal Research
- Free
- Case Law
- Citations
- MCP
website: https://lawdiver.com
---
