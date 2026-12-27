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
  - scopes
  - rate-limits
  - security
  - sandbox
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Valo.Data Agentic Access
  operation_count: 20
  slug: valotcg-agentic-access
  summary_line: 20 operations · 2 acting
api_count: 3
apis:
- baseURL: https://api.valotcg.com
  baseurl_source: declared
  description: 'Ready-to-display answers: identification, recommended price and changes, top movers, most valuable products, comparison, edition overview.'
  name: Valo.Data Analysis API
  slug: valotcg-analysis-api
- baseURL: https://api.valotcg.com
  baseurl_source: declared
  description: Card search, card sheets, current prices, batches and price history.
  name: Valo.Data Cards API
  slug: valotcg-cards-api
- baseURL: https://api.valotcg.com
  baseurl_source: declared
  description: Sets and expansions of a game.
  name: Valo.Data Editions API
  slug: valotcg-editions-api
- baseURL: https://api.valotcg.com
  baseurl_source: declared
  description: Games, card languages, per source coverage and rarity codes. Free.
  name: Valo.Data Games API
  slug: valotcg-games-api
- baseURL: https://api.valotcg.com
  baseurl_source: declared
  description: Sealed products (boosters, displays, ETB…), prices and history.
  name: Valo.Data Sealed API
  slug: valotcg-sealed-api
- baseURL: https://api.valotcg.com
  baseurl_source: declared
  description: Credits used in the current month. Free; accepts an API key.
  name: Valo.Data Usage API
  slug: valotcg-usage-api
- baseURL: https://api.valotcg.com
  baseurl_source: declared
  description: Questions answered with Valo.Data blocks. Billed per question, data included.
  name: Valo.Data Answers API
  slug: valotcg-answers-api
- baseURL: https://api.valotcg.com
  baseurl_source: declared
  description: Card recognition from a photo. One scan per valid analysis; per page, one per card answered.
  name: Valo.Data Scans API
  slug: valotcg-scans-api
- description: 'Remote Streamable HTTP MCP server listed in the official MCP registry as com.valotcg/valo-ia: read-only tools to identify cards, search the catalogue and read prices, histories, top movers and photo r'
  name: Valo.IA MCP Server
  slug: valotcg-mcp
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/valotcg/capabilities/valotcg-capability-edges.yml
  title: Valo.Data Business Capability Map
  type: CapabilityMap
  url: capabilities/valotcg-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/valotcg/rate-limits/valotcg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/valotcg-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/valotcg/changelog/valotcg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/valotcg-changelog.yml
- group: design
  href: https://artifacts.apis.io/valotcg/conventions/valotcg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/valotcg-conventions.yml
- group: start
  href: https://artifacts.apis.io/valotcg/sandbox/valotcg-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/valotcg-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/valotcg/scopes/valotcg-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/valotcg-scopes.yml
- group: design
  href: https://artifacts.apis.io/valotcg/errors/valotcg-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/valotcg-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/valotcg/well-known/valotcg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valotcg-well-known.yml
- group: build
  href: https://artifacts.apis.io/valotcg/integrations/valotcg-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/valotcg-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/valotcg/packages/valotcg-packages.yml
  title: ''
  type: SDKs
  url: packages/valotcg-packages.yml
- group: build
  href: https://artifacts.apis.io/valotcg/packages/valotcg-packages.yml
  title: ''
  type: Packages
  url: packages/valotcg-packages.yml
- group: agent
  href: https://artifacts.apis.io/valotcg/agentic-access/valotcg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/valotcg-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/valotcg/plans/valotcg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/valotcg-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/valotcg/rules/valotcg-rules.yml
  title: ''
  type: Spectral
  url: rules/valotcg-rules.yml
- group: design
  href: https://artifacts.apis.io/valotcg/json-ld/valotcg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/valotcg-context.jsonld
- group: design
  href: https://artifacts.apis.io/valotcg/vocabulary/valotcg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/valotcg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/valotcg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/valotcg/data-model/valotcg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/valotcg-data-model.yml
- group: design
  href: https://artifacts.apis.io/valotcg/errors/valotcg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/valotcg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/valotcg/conformance/valotcg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valotcg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/valotcg/llms/valotcg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valotcg-llms.txt
- group: other
  href: https://artifacts.apis.io/valotcg/hosts/valotcg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/valotcg-hosts.yml
- group: other
  href: https://artifacts.apis.io/valotcg/vendors/valotcg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/valotcg-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valotcg.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valotcg.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://valotcg.com/developers/pricing
- group: company
  title: ''
  type: Blog
  url: https://valotcg.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://valotcg.com/developers
- group: auth
  href: https://artifacts.apis.io/valotcg/authentication/valotcg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valotcg-authentication.yml
- group: auth
  href: https://artifacts.apis.io/valotcg/security/valotcg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valotcg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valotcg.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://valotcg.com/developers/docs
- group: commercial
  href: https://artifacts.apis.io/valotcg/terms/valotcg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/valotcg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/valotcg/privacy/valotcg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valotcg-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valotcg/eligibility/valotcg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/valotcg-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/valotcg/ai-preferences/valotcg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/valotcg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/valotcg/data-license/valotcg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/valotcg-data-license.yml
- group: docs
  title: ''
  type: APIReference
  url: https://valotcg.com/developers/docs/reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://valotcg.com/developers/docs/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/valotcg
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/valotcg/valotcg
- group: start
  title: ''
  type: SignUp
  url: https://valotcg.com/developers/account
- group: operate
  title: ''
  type: Support
  url: mailto:contact@valotcg.com
created: '2026-11-03'
description: 'Valo.Data is the developer API of ValoTCG, a French trading card app: catalogue, current and historical prices (Cardmarket, US market, eBay sold, graded quotes) and listing prices for Pokemon, One Piece, Lorcana, Yu-Gi-Oh! and other TCGs, plus Valo.Vision card recognition from photos and Valo.IA price answers. All published contracts are read-only pricing-data APIs authenticated with Bearer API keys and billed in credits; a remote MCP server at api.valotcg.com/mcp exposes the same catalogue to agents. ValoTCG moves no money through the API; subscriptions are billed through Stripe outside it.'
image: https://valotcg.com/og-valotcg.png
json_schemas:
- name: Body_create_page_scan_vision_v1_scans_multi_post
  property_count: 3
  slug: valotcg-body-create-page-scan-vision-v1-scans-multi-post
- name: Body_create_scan_vision_v1_scans_post
  property_count: 3
  slug: valotcg-body-create-scan-vision-v1-scans-post
- name: CardDetail
  property_count: 19
  slug: valotcg-card-detail
- name: GameRarities
  property_count: 2
  slug: valotcg-game-rarities
- name: GamesResponse
  property_count: 1
  slug: valotcg-games-response
- name: IaAnswerRequest
  property_count: 5
  slug: valotcg-ia-answer-request
- name: IaAnswer
  property_count: 8
  slug: valotcg-ia-answer
- name: Page[EditionSummary]
  property_count: 2
  slug: valotcg-page-edition-summary
- name: PageScanResult
  property_count: 5
  slug: valotcg-page-scan-result
- name: PriceSummary
  property_count: 9
  slug: valotcg-price-summary
- name: ScanResult
  property_count: 8
  slug: valotcg-scan-result
- name: SealedDetail
  property_count: 15
  slug: valotcg-sealed-detail
- name: SealedPriceHistory
  property_count: 7
  slug: valotcg-sealed-price-history
- name: TopPriced
  property_count: 7
  slug: valotcg-top-priced
- name: UsageResponse
  property_count: 12
  slug: valotcg-usage-response
jsonld:
- class_count: 48
  name: Valotcg Context
  property_count: 121
  slug: valotcg-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.valotcg.com over streamable HTTP requiring an API key; 19 tools listed.
  name: Valo.IA MCP server
  slug: valo-ia-mcp-server
modified: '2026-12-07'
name: Valo.Data
nav: Providers
network: true
overview: 'Valo.Data publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Analysis API, Cards API, Editions API, and 6 more. Tagged areas include Trading Card Games, Pricing Data, Vision, MCP, and Card Recognition.


  The Valo.Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Valo.Data''s developer surface includes changelog, sandbox, pricing, engineering blog, authentication, documentation, API reference, and 36 more developer resources.'
plans:
- name: Valo.Data Plans Pricing
  plan_count: 4
  slug: valotcg-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 6
  name: Valo.Data Rate Limits
  slug: valotcg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Valo.Data API Rules
  rule_count: 76
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 5
  slug: valotcg-rules
scopes:
- name: Valo.Data Scopes
  scope_count: 3
  slug: valotcg-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.87
  coverage:
    artifact_dirs: 36
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 84.2
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Valo.Data Authentication
  slug: valotcg-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Valo.Data Domain Security
  slug: valotcg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: valotcg-analyze-card-price
  slug: valotcg-analyze-card-price
  url: https://artifacts.apis.io/valotcg/skills/valotcg-analyze-card-price.md
- name: valotcg-get-card-price-history
  slug: valotcg-get-card-price-history
  url: https://artifacts.apis.io/valotcg/skills/valotcg-get-card-price-history.md
slug: valotcg
tags:
- Trading Card Games
- Pricing Data
- Vision
- MCP
- Card Recognition
- Collectibles
website: https://valotcg.com/developers
---
