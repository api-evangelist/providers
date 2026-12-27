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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Ezel REST API and MCP server: matters, documents, cited Q&A over your files, U.S. case law search, and review tables.'
  name: Ezel API
  slug: ezel-api
- baseURL: https://app.ezel.ai
  baseurl_source: declared
  conformant_ops: 0
  description: 'Ezel API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Ezel API
  slug: ezel-ai-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/ezel-ai/rate-limits/ezel-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ezel-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ezel-ai/plans/ezel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ezel-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ezel-ai/rules/ezel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ezel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ezel-ai/json-ld/ezel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ezel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ezel-ai/vocabulary/ezel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ezel-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ezel-ai/data-model/ezel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ezel-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ezel-ai/authentication/ezel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ezel-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ezel-ai/scopes/ezel-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ezel-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/ezel-ai/errors/ezel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ezel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ezel-ai/conformance/ezel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ezel-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ezel-ai/llms/ezel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/ezel-ai/mcp/ezel-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ezel-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ezel-ai/well-known/ezel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ezel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ezel-ai/hosts/ezel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ezel-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ezel-ai/vendors/ezel-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ezel-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ezel.ai/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ezel.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ezel.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://ezel.ai/press
- group: auth
  href: https://artifacts.apis.io/ezel-ai/security/ezel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ezel.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ezel.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://ezel.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ezel.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://ezel.ai/docs#introduction
- group: company
  title: ''
  type: Blog
  url: https://ezel.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ezel.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ezel.ai/signup
- group: commercial
  href: https://artifacts.apis.io/ezel-ai/terms/ezel-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ezel-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ezel-ai/privacy/ezel-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ezel-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ezel-ai/eligibility/ezel-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ezel-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ezel-ai/ai-preferences/ezel-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ezel-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ezel-ai/data-license/ezel-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ezel-ai-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: Documentation at https://ezel.ai/docs describes the API but provides no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://ezel.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Ezel is an AI-powered legal platform that helps users draft documents, research cases, and handle legal matters with confidence. It offers a REST API and MCP for integration, with comprehensive documentation, pricing details, and a blog. The service aims to streamline legal workflows using artificial intelligence, targeting both individuals and enterprises.
image: https://ezel.ai/static/images/og-default.png
json_schemas:
- name: GetApiV1ReviewTablesTableidResponse
  property_count: 4
  slug: ezel-ai-get-api-v1-review-tables-tableid-response
- name: GetApiV1UsageResponse
  property_count: 9
  slug: ezel-ai-get-api-v1-usage-response
- name: GetUsageResponse
  property_count: 9
  slug: ezel-ai-get-usage-response
- name: PostApiV1MattersMatteridFilesResponse
  property_count: 4
  slug: ezel-ai-post-api-v1-matters-matterid-files-response
- name: PostMattersMatteridReviewTablesRequest
  property_count: 5
  slug: ezel-ai-post-matters-matterid-review-tables-request
- name: PostMattersMatteridSearchRequest
  property_count: 5
  slug: ezel-ai-post-matters-matterid-search-request
jsonld:
- class_count: 29
  name: Ezel Ai Context
  property_count: 64
  slug: ezel-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.ezel.ai.
  name: Ezel MCP Server
  slug: ezel-ai-mcp-yml
modified: '2026-11-07'
name: Ezel
nav: Providers
network: true
overview: 'Ezel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Legal Tech, Software-as-a-Service, Platform, and Company.


  The Ezel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ezel''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Ezel Plans Pricing
  plan_count: 2
  slug: ezel-ai-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Ezel Rate Limits
  slug: ezel-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Ezel API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: ezel-ai-rules
scopes:
- name: Ezel Scopes
  scope_count: 2
  slug: ezel-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    base: 47.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.67
  coverage:
    artifact_dirs: 35
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 51.2
    discoverability: 86.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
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
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ezel Authentication
  slug: ezel-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ezel Domain Security
  slug: ezel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ezel-ai
tags:
- Artificial Intelligence
- Legal Tech
- Software-as-a-Service
- Platform
- Company
website: https://ezel.ai/
---
