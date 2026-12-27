---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BaliRent Agentic Access
  operation_count: 4
  slug: balirent-io-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that lets AI assistants search scooter and car offers in Bali, book an offer in a person's name, check a booking's status and cancel it. Sign-in is OAuth 2.1 with P
  name: BaliRent MCP Server
  slug: balirent-mcp
- baseURL: https://balirent.io/api/v1
  baseurl_source: declared
  description: The Areas API from BaliRent, for areas.
  name: BaliRent Areas API
  slug: balirent-io-areas-api
- baseURL: https://balirent.io/api/v1
  baseurl_source: declared
  description: The Models API from BaliRent, for models.
  name: BaliRent Models API
  slug: balirent-io-models-api
- baseURL: https://balirent.io/api/v1
  baseurl_source: declared
  description: The Offers API from BaliRent, for offers.
  name: BaliRent Offers API
  slug: balirent-io-offers-api
- baseURL: https://balirent.io/api/v1
  baseurl_source: declared
  description: The Variants API from BaliRent, for variants.
  name: BaliRent Variants API
  slug: balirent-io-variants-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/balirent-io/agentic-access/balirent-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/balirent-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/balirent-io/rate-limits/balirent-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/balirent-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/balirent-io/plans/balirent-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/balirent-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/balirent-io/rules/balirent-io-rules.yml
  title: ''
  type: Spectral
  url: rules/balirent-io-rules.yml
- group: design
  href: https://artifacts.apis.io/balirent-io/json-ld/balirent-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/balirent-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/balirent-io/vocabulary/balirent-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/balirent-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/balirent-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/balirent-io/data-model/balirent-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/balirent-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/balirent-io/cli/balirent-io-cli.yml
  title: ''
  type: CLI
  url: cli/balirent-io-cli.yml
- group: design
  href: https://artifacts.apis.io/balirent-io/conventions/balirent-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/balirent-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/balirent-io/lifecycle/balirent-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/balirent-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/balirent-io/errors/balirent-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/balirent-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/balirent-io/errors/balirent-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/balirent-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/balirent-io/conformance/balirent-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/balirent-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/balirent-io/llms/balirent-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/balirent-io-llms.txt
- group: build
  href: https://artifacts.apis.io/balirent-io/mcp/balirent-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/balirent-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/balirent-io/mcp/balirent-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/balirent-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/balirent-io/well-known/balirent-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/balirent-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/balirent-io/hosts/balirent-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/balirent-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/balirent-io/packages/balirent-io-packages.yml
  title: ''
  type: SDKs
  url: packages/balirent-io-packages.yml
- group: build
  href: https://artifacts.apis.io/balirent-io/packages/balirent-io-packages.yml
  title: ''
  type: Packages
  url: packages/balirent-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/balirent-io/scopes/balirent-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/balirent-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/balirent-io/authentication/balirent-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/balirent-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://balirent.io/
- group: auth
  href: https://artifacts.apis.io/balirent-io/security/balirent-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/balirent-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://balirent.io/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://balirent.io/en/pricing
- group: start
  title: ''
  type: Login
  url: https://balirent.io/en/partner/login
- group: other
  title: ''
  type: Sitemap
  url: https://balirent.io/sitemap.xml
created: '2026-12-24'
description: BaliRent (balirent.io, operated by FCBC LTD) is a marketplace for scooter and car rental in Bali that lists offers from local rental shops across Canggu, Seminyak, Kuta, Jimbaran, Uluwatu, Nusa Dua, Sanur, Denpasar, Ubud and Ngurah Rai airport. It publishes a public read-only JSON API with no key (areas, models, offers with trip totals in IDR), an OpenAPI 3.1 description, an RFC 9727 API catalog, an llms.txt, a remote MCP server with OAuth 2.1 sign-in that can search, book and cancel rentals, and the balirent-mcp npm package (JavaScript SDK, CLI and local read-only stdio MCP server).
image: https://balirent.io/og/en.jpg
json_schemas:
- name: AreaList
  property_count: 1
  slug: balirent-io-area-list
- name: ModelList
  property_count: 1
  slug: balirent-io-model-list
- name: OfferSearch
  property_count: 4
  slug: balirent-io-offer-search
- name: VariantOffers
  property_count: 4
  slug: balirent-io-variant-offers
jsonld:
- class_count: 11
  name: Balirent Io Context
  property_count: 47
  slug: balirent-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at balirent.io requiring OAuth; 7 tools listed.
  name: BaliRent MCP server
  slug: balirent-mcp-server
modified: '2026-12-24'
name: BaliRent
nav: Providers
network: true
overview: 'BaliRent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Areas API, Models API, Offers API, and 2 more. Tagged areas include Company, Travel, Vehicle Rental, Scooter Rental, and Car Rental.


  The BaliRent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BaliRent''s developer surface includes CLI, authentication, documentation, pricing, and 25 more developer resources.'
plans:
- name: BaliRent Plans Pricing
  plan_count: 1
  slug: balirent-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: BaliRent Rate Limits
  slug: balirent-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: BaliRent API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: balirent-io-rules
scopes:
- name: BaliRent Scopes
  scope_count: 3
  slug: balirent-io-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 49.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.7
  coverage:
    artifact_dirs: 27
    catalog_earned: 75.2
    catalog_earned_first_party: 16.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 77.7
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: BaliRent Authentication
  slug: balirent-io-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: BaliRent Domain Security
  slug: balirent-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: find-a-rental
  slug: balirent-io-find-a-rental
  url: https://artifacts.apis.io/balirent-io/skills/balirent-io-find-a-rental.md
slug: balirent-io
tags:
- Company
- Travel
- Vehicle Rental
- Scooter Rental
- Car Rental
- Marketplace
- Bali
- Indonesia
- MCP
- Agents
website: https://balirent.io/
---
