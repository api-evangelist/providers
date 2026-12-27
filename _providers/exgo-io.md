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
    idempotency: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: EX & GO Agentic Access
  operation_count: 34
  slug: exgo-io-agentic-access
  summary_line: 34 operations · 20 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server (streamable HTTP) that lets AI assistants search and open listings, list categories and live shows without signing in, and, with OAuth 2.1 consent, post, edit and delete the user's l
  name: EX & GO MCP Server
  slug: exgo-mcp-server
- baseURL: https://exgo.io
  baseurl_source: declared
  description: The Ai API from EX & GO, for ai.
  name: EX & GO AI API
  slug: exgo-io-ai-api
- baseURL: https://exgo.io
  baseurl_source: declared
  description: The Categories API from EX & GO, for categories.
  name: EX & GO Categories API
  slug: exgo-io-categories-api
- baseURL: https://exgo.io
  baseurl_source: declared
  description: The Listings API from EX & GO, for listings.
  name: EX & GO Listings API
  slug: exgo-io-listings-api
- baseURL: https://exgo.io
  baseurl_source: declared
  description: The Live API from EX & GO, for live.
  name: EX & GO Live API
  slug: exgo-io-live-api
- baseURL: https://exgo.io
  baseurl_source: declared
  description: The Me API from EX & GO, for me.
  name: EX & GO Me API
  slug: exgo-io-me-api
- baseURL: https://exgo.io
  baseurl_source: declared
  description: The Partner API from EX & GO, for partner.
  name: EX & GO Partner API
  slug: exgo-io-partner-api
- baseURL: https://exgo.io
  baseurl_source: declared
  description: The Suggest API from EX & GO, for suggest.
  name: EX & GO Suggest API
  slug: exgo-io-suggest-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/exgo-io/agentic-access/exgo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exgo-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/exgo-io/rate-limits/exgo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exgo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/exgo-io/plans/exgo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exgo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/exgo-io/rules/exgo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/exgo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/exgo-io/json-ld/exgo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/exgo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/exgo-io/vocabulary/exgo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exgo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exgo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exgo-io/data-model/exgo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exgo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/exgo-io/conventions/exgo-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/exgo-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/exgo-io/conventions/exgo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exgo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/exgo-io/security/exgo-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/exgo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exgo-io/scopes/exgo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/exgo-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/exgo-io/lifecycle/exgo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exgo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exgo-io/errors/exgo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exgo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exgo-io/conformance/exgo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exgo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exgo-io/llms/exgo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exgo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/exgo-io/mcp/exgo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/exgo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/exgo-io/mcp/exgo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exgo-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-zvirata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-zvirata-security.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-sluzby-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-sluzby-security.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-security.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-reality-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-reality-security.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-prace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-prace-security.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-moda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-moda-security.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-hobby-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-hobby-security.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-elektro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-elektro-security.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-dom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-dom-security.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-deti-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-deti-security.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-auto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgo-io-auto-security.txt
- group: agent
  href: https://artifacts.apis.io/exgo-io/well-known/exgo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exgo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/exgo-io/hosts/exgo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exgo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/exgo-io/integrations/exgo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/exgo-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/exgo-io/packages/exgo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/exgo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/exgo-io/packages/exgo-io-packages.yml
  title: ''
  type: Packages
  url: packages/exgo-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://exgo.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/exgo-io/authentication/exgo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exgo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/exgo-io/security/exgo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exgo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exgo-io/security/exgo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exgo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exgo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://exgo.io/en/hub
- group: start
  title: ''
  type: DeveloperPortal
  url: https://exgo.io/en/developers
- group: start
  title: ''
  type: Login
  url: https://exgo.io/en/login
- group: operate
  title: ''
  type: Support
  url: https://exgo.io/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exgo.io/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exgo.io/en/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://exgo.io/en/support
- group: start
  title: ''
  type: GettingStarted
  url: https://exgo.io/en/sell
- group: company
  title: ''
  type: Blog
  url: https://exgo.io/en/hub
- group: company
  title: ''
  type: BlogRSS
  url: https://exgo.io/en/hub/feed.xml
- group: company
  title: ''
  type: Partners
  url: https://exgo.io/en/partners
- group: other
  title: ''
  type: TransparencyReport
  url: https://exgo.io/en/transparency
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://exgo.io/en/data-deletion
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@exgoio
- group: other
  title: ''
  type: NoticeAndAction
  url: https://exgo.io/en/rules
- group: other
  title: ''
  type: Subprocessors
  url: https://exgo.io/en/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://exgo.io/en/privacy
created: '2026-12-25'
description: 'EX & GO is a classifieds marketplace for Ukraine and Europe, operated by OmniNest s. r. o., localized into ten languages. People buy and sell electronics, vehicles, real estate, fashion, kids'' goods, pets and services, with buyer-seller chat, per-city catalogs, seller storefronts and live video selling. It publishes a public REST API v1 described by an OpenAPI 3.1 document (public reads; listing, shop and partner writes with a personal Bearer token), and a remote MCP server for AI assistants: a read-only endpoint with no sign-in and an OAuth 2.1 endpoint that acts on the user''s own account.'
image: https://exgo.io/og/page/en/image.png
json_schemas:
- name: Category
  property_count: 5
  slug: exgo-io-category
- name: ListingCreate
  property_count: 10
  slug: exgo-io-listing-create
- name: ListingPatch
  property_count: 9
  slug: exgo-io-listing-patch
- name: Listing
  property_count: 19
  slug: exgo-io-listing
- name: LiveShowCard
  property_count: 11
  slug: exgo-io-live-show-card
jsonld:
- class_count: 10
  name: Exgo Io Context
  property_count: 34
  slug: exgo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at exgo.io over streamable HTTP requiring OAuth; 15 tools listed.
  name: EX & GO MCP Server
  slug: exgo
modified: '2026-12-25'
name: EX & GO
nav: Providers
network: true
overview: 'EX & GO publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including AI API, Categories API, Listings API, and 5 more. Tagged areas include Company, Classifieds, Marketplace, E-Commerce, and Listings.


  The EX & GO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EX & GO''s developer surface includes API reference, authentication, documentation, support, pricing, getting-started guide, engineering blog, and 49 more developer resources.'
plans:
- name: EX & GO Plans Pricing
  plan_count: 10
  slug: exgo-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: EX & GO Rate Limits
  slug: exgo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: EX & GO API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 3
  slug: exgo-io-rules
scopes:
- name: EX & GO Scopes
  scope_count: 3
  slug: exgo-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.7
      facet: regulatory
      mean: 15.1
      score: 59.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.06
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 59.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EX & GO Authentication
  slug: exgo-io-authentication
  summary_line: http/oauth2/none · 3 schemes
- kind: domain-security
  name: EX & GO Domain Security
  slug: exgo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EX & GO Vulnerability Disclosure
  slug: exgo-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: exgo-io-manage-own-listings
  slug: exgo-io-manage-own-listings
  url: https://artifacts.apis.io/exgo-io/skills/exgo-io-manage-own-listings.md
- name: exgo-io-search-listings
  slug: exgo-io-search-listings
  url: https://artifacts.apis.io/exgo-io/skills/exgo-io-search-listings.md
- name: exgo-io-seller-storefront
  slug: exgo-io-seller-storefront
  url: https://artifacts.apis.io/exgo-io/skills/exgo-io-seller-storefront.md
slug: exgo-io
tags:
- Company
- Classifieds
- Marketplace
- E-Commerce
- Listings
- MCP
- Ukraine
- Europe
website: https://exgo.io/
---
