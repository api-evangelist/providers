---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API under /api/v1/* for web search, image search, page reading, map, crawl, extract, verify, answer and transcript, authenticated with Bearer srz_live_* keys; documented at https://srezai.ru/docs
  name: срезAI REST API
  slug: srezai-api
- baseURL: https://srezai.ru/api/v1
  baseurl_source: declared
  description: срезAI REST API contract generated from the public documentation by API Evangelist (2026-10-31); not the provider's own document.
  name: srezai-ru API
  slug: srezai-ru-api
- description: Remote Model Context Protocol server (Streamable HTTP) exposing web_search, image_search, read_url, read_urls, fetch_page, extract, verify_claim, answer_search, deep_research, get_usage, map, crawl an
  name: срезAI MCP Server
  slug: srezai-mcp
artifact_total: 17
common:
- group: design
  href: https://artifacts.apis.io/srezai-ru/errors/srezai-ru-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/srezai-ru-error-codes.yml
- group: design
  href: https://artifacts.apis.io/srezai-ru/errors/srezai-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/srezai-ru-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/srezai-ru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/srezai-ru/integrations/srezai-ru-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/srezai-ru-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/srezai-ru/capabilities/srezai-ru-capability-edges.yml
  title: srezai-ru Business Capability Map
  type: CapabilityMap
  url: capabilities/srezai-ru-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/srezai-ru/rate-limits/srezai-ru-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/srezai-ru-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/srezai-ru/plans/srezai-ru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/srezai-ru-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/srezai-ru/rules/srezai-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/srezai-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/srezai-ru/json-ld/srezai-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/srezai-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/srezai-ru/vocabulary/srezai-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/srezai-ru-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/srezai-ru/data-model/srezai-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/srezai-ru-data-model.yml
- group: build
  href: https://artifacts.apis.io/srezai-ru/cli/srezai-ru-cli.yml
  title: ''
  type: CLI
  url: cli/srezai-ru-cli.yml
- group: auth
  href: https://artifacts.apis.io/srezai-ru/authentication/srezai-ru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/srezai-ru-authentication.yml
- group: design
  href: https://artifacts.apis.io/srezai-ru/conformance/srezai-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/srezai-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/srezai-ru/llms/srezai-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/srezai-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/srezai-ru/mcp/srezai-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/srezai-ru-mcp.yml
- group: agent
  href: https://artifacts.apis.io/srezai-ru/well-known/srezai-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/srezai-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/srezai-ru/hosts/srezai-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/srezai-ru-hosts.yml
- group: build
  href: https://artifacts.apis.io/srezai-ru/packages/srezai-ru-packages.yml
  title: ''
  type: SDKs
  url: packages/srezai-ru-packages.yml
- group: build
  href: https://artifacts.apis.io/srezai-ru/packages/srezai-ru-packages.yml
  title: ''
  type: Packages
  url: packages/srezai-ru-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://srezai.ru/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/srezai-ru/security/srezai-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/srezai-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://srezai.ru/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://srezai.ru/docs
- group: docs
  title: ''
  type: Documentation
  url: https://srezai.ru/docs
- group: docs
  title: ''
  type: APIReference
  url: https://srezai.ru/docs
- group: company
  title: ''
  type: Blog
  url: https://srezai.ru/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://srezai.ru/pricing
- group: operate
  title: ''
  type: Support
  url: https://srezai.ru/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://srezai.ru/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://srezai.ru/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/srezai-team
- group: commercial
  href: https://artifacts.apis.io/srezai-ru/terms/srezai-ru-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/srezai-ru-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/srezai-ru/privacy/srezai-ru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/srezai-ru-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/srezai-ru/eligibility/srezai-ru-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/srezai-ru-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/srezai-team/srezai-web-search-pro-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/srezai-team/selfhost-lan-vps-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/srezai-team/skills
- group: docs
  title: English documentation
  type: Documentation
  url: https://srezai.ru/en
- group: build
  title: MCP server source and registry server.json
  type: SourceCode
  url: https://github.com/srezai-team/srezai-mcp-web-search
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://srezai.ru/api/mcp
  - status: 200
    url: https://srezai.ru/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: 'срезAI (srezAI) is a Russian web-access API for AI agents: live web search with deep Runet coverage, image search, browser-rendered page reading, site maps and section crawling, schema-based extraction, claim verification, cited answers, deep research and video subtitle text, returned as clean Markdown/JSON for RAG and LLM pipelines. It is offered as a REST API (Bearer srz_live_* keys), a remote Streamable HTTP MCP server at https://srezai.ru/api/mcp listed in the MCP registry as ru.srezai/search, a CLI, official Python and JavaScript SDKs and agent skills, with infrastructure and billing in Russia (rubles) and an English surface at https://srezai.ru/en.'
image: https://srezai.ru/opengraph-image?0f4e312b94d88b9c
json_schemas:
- name: GetApiV1PartnerResponse
  property_count: 3
  slug: srezai-ru-get-api-v1-partner-response
- name: PostApiV1CrawlRequest
  property_count: 4
  slug: srezai-ru-post-api-v1-crawl-request
- name: PostApiV1ExtractRequest
  property_count: 2
  slug: srezai-ru-post-api-v1-extract-request
- name: PostApiV1MapRequest
  property_count: 4
  slug: srezai-ru-post-api-v1-map-request
- name: PostApiV1MediaRequest
  property_count: 4
  slug: srezai-ru-post-api-v1-media-request
- name: PostApiV1TranscriptRequest
  property_count: 3
  slug: srezai-ru-post-api-v1-transcript-request
jsonld:
- class_count: 13
  name: Srezai Ru Context
  property_count: 22
  slug: srezai-ru-context
layout: provider
mcp_servers:
- description: Remote MCP server at srezai.ru requiring an API key; 14 tools listed.
  name: srezAI MCP server
  slug: srezai-mcp-server
modified: '2026-12-19'
name: срезAI
nav: Providers
network: true
overview: 'срезAI is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including srezai-ru API, and 2 more. Tagged areas include Company, Search, Artificial Intelligence, Russia, and MCP.


  The срезAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  срезAI''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: срезAI Plans Pricing
  plan_count: 5
  slug: srezai-ru-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 7
  name: срезAI Rate Limits
  slug: srezai-ru-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: срезAI API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 1
  slug: srezai-ru-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    base: 48.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.31
  coverage:
    artifact_dirs: 37
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 73.8
    discoverability: 80.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: срезAI Authentication
  slug: srezai-ru-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: срезAI Domain Security
  slug: srezai-ru-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: srezai-ru-oauth-register-and-token
  slug: srezai-ru-oauth-register-and-token
  url: https://artifacts.apis.io/srezai-ru/skills/srezai-ru-oauth-register-and-token.md
slug: srezai-ru
tags:
- Company
- Search
- Artificial Intelligence
- Russia
- MCP
- Web Search
- RAG
- Web Scraping
website: https://srezai.ru/
---
