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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'cite42-dev API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: cite42-dev API
  slug: cite42-dev-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/cite42-dev/rate-limits/cite42-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cite42-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cite42-dev/rules/cite42-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/cite42-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/cite42-dev/json-ld/cite42-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cite42-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/cite42-dev/vocabulary/cite42-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cite42-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cite42-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cite42-dev/data-model/cite42-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cite42-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cite42-dev/authentication/cite42-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cite42-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/cite42-dev/errors/cite42-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cite42-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cite42-dev/conformance/cite42-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cite42-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cite42-dev/llms/cite42-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cite42-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/cite42-dev/mcp/cite42-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cite42-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cite42-dev/well-known/cite42-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cite42-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/cite42-dev/hosts/cite42-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cite42-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/cite42-dev/vendors/cite42-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cite42-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/cite42-dev/packages/cite42-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/cite42-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/cite42-dev/packages/cite42-dev-packages.yml
  title: ''
  type: Packages
  url: packages/cite42-dev-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.cite42.dev/login
- group: auth
  href: https://artifacts.apis.io/cite42-dev/security/cite42-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cite42-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cite42.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cite42.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.cite42.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cite42.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://www.cite42.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cite42.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cite42.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cite42.dev/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cite42-dev/terms/cite42-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cite42-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cite42-dev/privacy/cite42-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cite42-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cite42-dev/eligibility/cite42-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cite42-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cite42-dev/ai-preferences/cite42-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cite42-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cite42-dev/data-license/cite42-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cite42-dev-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cite42.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.cite42.dev/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://cite42.dev/mcp
  - status: 401
    url: https://www.cite42.dev/mcp
  - status: 200
    url: https://cite42.dev/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Cite42 provides a pay‑per‑call MCP (Machine‑Callable‑Procedure) server and API that delivers AI agents real‑time visibility, citation, SEO keyword and trend data. It supports integration with Claude, ChatGPT, Codex, Cursor and other LLMs, offering searchable geographic (GEO) data and trend analytics for AI‑driven applications.
image: https://www.cite42.dev/logo.svg
json_schemas:
- name: PostApiV1CompareResponse
  property_count: 8
  slug: cite42-dev-post-api-v1-compare-response
- name: PostApiV1RankingsResponse
  property_count: 6
  slug: cite42-dev-post-api-v1-rankings-response
- name: PostApiV1RedditTrendsResponse
  property_count: 19
  slug: cite42-dev-post-api-v1-reddit-trends-response
- name: PostApiV1SentimentResponse
  property_count: 8
  slug: cite42-dev-post-api-v1-sentiment-response
- name: PostApiV1WorkflowsContentBriefResponse
  property_count: 5
  slug: cite42-dev-post-api-v1-workflows-content-brief-response
- name: PostApiV1YoutubeTrendsResponse
  property_count: 14
  slug: cite42-dev-post-api-v1-youtube-trends-response
jsonld:
- class_count: 36
  name: Cite42 Dev Context
  property_count: 78
  slug: cite42-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at cite42.dev.
  name: cite42-dev MCP Server
  slug: cite42-dev-mcp-yml
modified: '2026-10-30'
name: cite42-dev
nav: Providers
network: true
overview: 'cite42-dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, SEO, MCP, and Data.


  The cite42-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  cite42-dev''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: cite42-dev Plans Pricing
  plan_count: 0
  slug: cite42-dev-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: cite42-dev Rate Limits
  slug: cite42-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: cite42-dev API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: cite42-dev-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 40.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.74
  coverage:
    artifact_dirs: 32
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.1
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/cite42-dev/cite42-dev-2026-11-03T124234.png
security:
- kind: authentication
  name: cite42-dev Authentication
  slug: cite42-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: cite42-dev Domain Security
  slug: cite42-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cite42-dev
tags:
- Company
- Artificial Intelligence
- SEO
- MCP
- Data
- Visibility
website: https://cite42.dev/
---
