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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://jsonlink.io/api
  baseurl_source: declared
  description: JsonLink web data REST API (base URL https://jsonlink.io/api, api_key query parameter) with five endpoints - GET /api/extract (link metadata), POST /api/markdown (page content as Markdown), GET /api/s
  name: JsonLink API
  slug: jsonlink-io-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/jsonlink-io/rate-limits/jsonlink-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jsonlink-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jsonlink-io/plans/jsonlink-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jsonlink-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jsonlink-io/rules/jsonlink-io-rules.yml
  title: ''
  type: Spectral
  url: rules/jsonlink-io-rules.yml
- group: design
  href: https://artifacts.apis.io/jsonlink-io/json-ld/jsonlink-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jsonlink-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/jsonlink-io/vocabulary/jsonlink-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jsonlink-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jsonlink-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jsonlink-io/data-model/jsonlink-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jsonlink-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/jsonlink-io/conventions/jsonlink-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jsonlink-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jsonlink-io/authentication/jsonlink-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jsonlink-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/jsonlink-io/errors/jsonlink-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/jsonlink-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/jsonlink-io/conformance/jsonlink-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jsonlink-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/jsonlink-io/overlays/jsonlink-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jsonlink-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/jsonlink-io/llms/jsonlink-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jsonlink-io-llms.txt
- group: build
  href: https://artifacts.apis.io/jsonlink-io/mcp/jsonlink-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/jsonlink-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jsonlink-io/mcp/jsonlink-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jsonlink-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/jsonlink-io/hosts/jsonlink-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jsonlink-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/jsonlink-io/vendors/jsonlink-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jsonlink-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/jsonlink-io/packages/jsonlink-io-packages.yml
  title: ''
  type: SDKs
  url: packages/jsonlink-io-packages.yml
- group: build
  href: https://artifacts.apis.io/jsonlink-io/packages/jsonlink-io-packages.yml
  title: ''
  type: Packages
  url: packages/jsonlink-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/jsonlink-io/security/jsonlink-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jsonlink-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jsonlink.io/
- group: docs
  title: ''
  type: Documentation
  url: https://jsonlink.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://jsonlink.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://jsonlink.io/docs/extract
- group: auth
  title: ''
  type: Authentication
  url: https://jsonlink.io/docs/authentication
- group: company
  title: ''
  type: Blog
  url: https://jsonlink.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://jsonlink.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://jsonlink.io/signup
- group: start
  title: ''
  type: Login
  url: https://jsonlink.io/login
- group: operate
  title: ''
  type: Support
  url: https://jsonlink.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jsonlink.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jsonlink.io/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/mauriblint/jsonlink-mcp
created: '2026-12-25'
description: JsonLink is a web data API for developers and AI agents. A single API key and shared credit pool give access to a Metadata API (title, description, images and favicon of any URL for rich link previews), a URL to Markdown API that returns clean page content for LLMs and RAG, a Screenshot API for desktop, mobile and full-page captures, a Links API and an Images API. Endpoints are simple REST calls that take a URL and an API key and return JSON, and JsonLink also publishes an MCP server giving Claude, Cursor and other agents web access. A free plan includes monthly credits with no credit card required.
image: https://jsonlink.io/og/home.png
json_schemas:
- name: GetApiExtractResponse
  property_count: 8
  slug: jsonlink-io-get-api-extract-response
- name: GetApiImagesResponse
  property_count: 1
  slug: jsonlink-io-get-api-images-response
- name: GetApiLinksResponse
  property_count: 1
  slug: jsonlink-io-get-api-links-response
- name: GetApiScreenshotResponse
  property_count: 3
  slug: jsonlink-io-get-api-screenshot-response
- name: PostApiMarkdownRequest
  property_count: 2
  slug: jsonlink-io-post-api-markdown-request
- name: PostApiMarkdownResponse
  property_count: 5
  slug: jsonlink-io-post-api-markdown-response
jsonld:
- class_count: 6
  name: Jsonlink Io Context
  property_count: 15
  slug: jsonlink-io-context
layout: provider
mcp_servers:
- description: Official open-source JsonLink MCP server (linked from jsonlink.io/docs/mcp and llms.txt), published on npm as jsonlink-mcp and in the MCP Registry as io.github.mauriblint/jsonlink-mcp. Runs locally ov
  name: JsonLink MCP Server
  slug: jsonlink-mcp-server
modified: '2026-12-25'
name: JsonLink
nav: Providers
network: true
overview: 'JsonLink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Scraping, Metadata, Link Previews, and Markdown.


  The JsonLink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JsonLink''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: JsonLink Plans Pricing
  plan_count: 5
  slug: jsonlink-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 8
  name: JsonLink Rate Limits
  slug: jsonlink-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: JsonLink API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: jsonlink-io-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 44.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.45
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.2
    discoverability: 71.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: JsonLink Authentication
  slug: jsonlink-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JsonLink Domain Security
  slug: jsonlink-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: audit-page-assets
  slug: jsonlink-io-audit-page-assets
  url: https://artifacts.apis.io/jsonlink-io/skills/jsonlink-io-audit-page-assets.md
- name: link-preview
  slug: jsonlink-io-link-preview
  url: https://artifacts.apis.io/jsonlink-io/skills/jsonlink-io-link-preview.md
- name: read-page-for-llm
  slug: jsonlink-io-read-page-for-llm
  url: https://artifacts.apis.io/jsonlink-io/skills/jsonlink-io-read-page-for-llm.md
slug: jsonlink-io
tags:
- Company
- Web Scraping
- Metadata
- Link Previews
- Markdown
- Screenshots
- AI Agents
- MCP
website: https://jsonlink.io/
---
