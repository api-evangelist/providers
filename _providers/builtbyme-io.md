---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BuiltByMe Agentic Access
  operation_count: 6
  slug: builtbyme-io-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Remote MCP server (JSON-RPC over Streamable HTTP, no authentication) exposing directory search, product, leaderboard, category and maker read tools, plus tools that prepare a pre-filled product submis
  name: BuiltByMe MCP Server
  slug: builtbyme-mcp-server
- baseURL: https://builtbyme.io
  baseurl_source: declared
  description: The Categories API from BuiltByMe, for categories.
  name: BuiltByMe Categories API
  slug: builtbyme-io-categories-api
- baseURL: https://builtbyme.io
  baseurl_source: declared
  description: The Discovery API from BuiltByMe, for discovery.
  name: BuiltByMe Discovery API
  slug: builtbyme-io-discovery-api
- baseURL: https://builtbyme.io
  baseurl_source: declared
  description: The Leaderboard API from BuiltByMe, for leaderboard.
  name: BuiltByMe Leaderboard API
  slug: builtbyme-io-leaderboard-api
- baseURL: https://builtbyme.io
  baseurl_source: declared
  description: The Makers API from BuiltByMe, for makers.
  name: BuiltByMe Makers API
  slug: builtbyme-io-makers-api
- baseURL: https://builtbyme.io
  baseurl_source: declared
  description: The Products API from BuiltByMe, for products.
  name: BuiltByMe Products API
  slug: builtbyme-io-products-api
artifact_total: 17
common:
- group: auth
  title: ''
  type: Security
  url: https://builtbyme.io/best/security
- group: operate
  title: ''
  type: Roadmap
  url: https://builtbyme.io/tagged/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://builtbyme.io/tagged/news
- group: docs
  title: ''
  type: APIReference
  url: https://builtbyme.io/blog/category/guides
- group: agent
  href: https://artifacts.apis.io/builtbyme-io/agentic-access/builtbyme-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/builtbyme-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/builtbyme-io/rate-limits/builtbyme-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/builtbyme-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/builtbyme-io/plans/builtbyme-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/builtbyme-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/builtbyme-io/rules/builtbyme-io-rules.yml
  title: ''
  type: Spectral
  url: rules/builtbyme-io-rules.yml
- group: design
  href: https://artifacts.apis.io/builtbyme-io/json-ld/builtbyme-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/builtbyme-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/builtbyme-io/vocabulary/builtbyme-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/builtbyme-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/builtbyme-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/builtbyme-io/data-model/builtbyme-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/builtbyme-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/builtbyme-io/conventions/builtbyme-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/builtbyme-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/builtbyme-io/authentication/builtbyme-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/builtbyme-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/builtbyme-io/lifecycle/builtbyme-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/builtbyme-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/builtbyme-io/errors/builtbyme-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/builtbyme-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/builtbyme-io/conformance/builtbyme-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/builtbyme-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/builtbyme-io/llms/builtbyme-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/builtbyme-io-llms.txt
- group: build
  href: https://artifacts.apis.io/builtbyme-io/mcp/builtbyme-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/builtbyme-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/builtbyme-io/well-known/builtbyme-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/builtbyme-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/builtbyme-io/hosts/builtbyme-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/builtbyme-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/builtbyme-io/vendors/builtbyme-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/builtbyme-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/builtbyme-io/security/builtbyme-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/builtbyme-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://builtbyme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://builtbyme.io/ai.txt
- group: company
  title: ''
  type: Blog
  url: https://builtbyme.io/blog
- group: start
  title: ''
  type: Login
  url: https://builtbyme.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://builtbyme.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://builtbyme.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://builtbyme.io/terms
- group: operate
  title: ''
  type: Support
  url: https://builtbyme.io/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://builtbyme.io/mcp
- group: start
  title: ''
  type: SignUp
  url: https://builtbyme.io/submit
- group: other
  title: ''
  type: X
  url: https://x.com/built_by_me_io
- group: other
  title: ''
  type: APICatalog
  url: https://builtbyme.io/.well-known/api-catalog
- group: company
  title: ''
  type: About
  url: https://builtbyme.io/about
- group: company
  title: ''
  type: BlogRSS
  url: https://builtbyme.io/blog/feed.xml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://builtbyme.io/privacy
created: '2026-12-24'
description: BuiltByMe (builtbyme.io) is a curated product directory for indie makers and solo founders, where independently built software products and bootstrapped teams get listed, earn backlinks and compete on a weekly upvote leaderboard. It publishes a read-only, unauthenticated public REST API over approved listings, categories, the leaderboard and maker profiles, described by an OpenAPI 3.1 document, plus a remote Streamable HTTP MCP server that lets AI assistants search the directory and prepare a product submission for a maker to finish on the website.
image: https://builtbyme.io/favicon.ico
json_schemas:
- name: Envelope
  property_count: 1
  slug: builtbyme-io-envelope
jsonld:
- class_count: 2
  name: Builtbyme Io Context
  property_count: 2
  slug: builtbyme-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at builtbyme.io over streamable HTTP; 9 tools listed.
  name: BuiltByMe MCP Server
  slug: builtbyme
modified: '2026-12-24'
name: BuiltByMe
nav: Providers
network: true
overview: 'BuiltByMe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Categories API, Discovery API, Leaderboard API, and 3 more. Tagged areas include Company, Product Directory, Indie Makers, Startups, and Leaderboards.


  The BuiltByMe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BuiltByMe''s developer surface includes API reference, authentication, documentation, engineering blog, pricing, support, getting-started guide, and 31 more developer resources.'
plans:
- name: BuiltByMe Plans Pricing
  plan_count: 8
  slug: builtbyme-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: BuiltByMe Rate Limits
  slug: builtbyme-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: BuiltByMe API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: builtbyme-io-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 53.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 48.3
    discoverability: 86.7
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: BuiltByMe Authentication
  slug: builtbyme-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BuiltByMe Domain Security
  slug: builtbyme-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: find-indie-products
  slug: builtbyme-io-find-indie-products
  url: https://artifacts.apis.io/builtbyme-io/skills/builtbyme-io-find-indie-products.md
- name: weekly-leaderboard
  slug: builtbyme-io-weekly-leaderboard
  url: https://artifacts.apis.io/builtbyme-io/skills/builtbyme-io-weekly-leaderboard.md
slug: builtbyme-io
tags:
- Company
- Product Directory
- Indie Makers
- Startups
- Leaderboards
- MCP
- Public APIs
- Read Only
website: https://builtbyme.io/
---
