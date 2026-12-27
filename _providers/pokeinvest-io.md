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
    agent_skills: false
    agentic_access: derived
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PokeInvest Agentic Access
  operation_count: 16
  slug: pokeinvest-io-agentic-access
  summary_line: 16 operations · 1 acting
api_count: 1
apis:
- description: 'Remote streamable-HTTP Model Context Protocol server exposing PokeInvest card search, prices by grade, PSA population, price and population history, completed sales, photo identification and verified '
  name: PokeInvest MCP Server
  slug: pokeinvest-mcp-server
- baseURL: https://www.pokeinvest.io
  baseurl_source: declared
  description: The Cards API from PokeInvest, for cards.
  name: PokeInvest Cards API
  slug: pokeinvest-io-cards-api
- baseURL: https://www.pokeinvest.io
  baseurl_source: declared
  description: The Files API from PokeInvest, for files.
  name: PokeInvest Files API
  slug: pokeinvest-io-files-api
- baseURL: https://www.pokeinvest.io
  baseurl_source: declared
  description: The Keys API from PokeInvest, for keys.
  name: PokeInvest Keys API
  slug: pokeinvest-io-keys-api
- baseURL: https://www.pokeinvest.io
  baseurl_source: declared
  description: The Scanner API from PokeInvest, for scanner.
  name: PokeInvest Scanner API
  slug: pokeinvest-io-scanner-api
- baseURL: https://www.pokeinvest.io
  baseurl_source: declared
  description: The Search API from PokeInvest, for search.
  name: PokeInvest Search API
  slug: pokeinvest-io-search-api
- baseURL: https://www.pokeinvest.io
  baseurl_source: declared
  description: The Sets API from PokeInvest, for sets.
  name: PokeInvest Sets API
  slug: pokeinvest-io-sets-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/pokeinvest-io/agentic-access/pokeinvest-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pokeinvest-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pokeinvest-io/rate-limits/pokeinvest-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pokeinvest-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pokeinvest-io/plans/pokeinvest-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pokeinvest-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pokeinvest-io/rules/pokeinvest-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pokeinvest-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pokeinvest-io/vocabulary/pokeinvest-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pokeinvest-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pokeinvest-io/conventions/pokeinvest-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pokeinvest-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pokeinvest-io/errors/pokeinvest-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pokeinvest-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pokeinvest-io/conformance/pokeinvest-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pokeinvest-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/pokeinvest-io/overlays/pokeinvest-io-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pokeinvest-io-data-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pokeinvest-io/llms/pokeinvest-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pokeinvest-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pokeinvest-io/mcp/pokeinvest-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pokeinvest-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pokeinvest-io/mcp/pokeinvest-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pokeinvest-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pokeinvest-io/hosts/pokeinvest-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pokeinvest-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pokeinvest-io/integrations/pokeinvest-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pokeinvest-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pokeinvest-io/vendors/pokeinvest-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pokeinvest-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pokeinvest-io/packages/pokeinvest-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pokeinvest-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pokeinvest-io/packages/pokeinvest-io-packages.yml
  title: ''
  type: Packages
  url: packages/pokeinvest-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/pokeinvest-io/authentication/pokeinvest-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pokeinvest-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pokeinvest-io/security/pokeinvest-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pokeinvest-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pokeinvest.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pokeinvest.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.pokeinvest.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.pokeinvest.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pokeinvest.io/data-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pokeinvest.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.pokeinvest.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.pokeinvest.io/signup
- group: start
  title: ''
  type: Login
  url: https://www.pokeinvest.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pokeinvest.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pokeinvest.io/privacy
- group: company
  title: ''
  type: About
  url: https://www.pokeinvest.io/about
- group: other
  title: ''
  type: X-DataLicensing
  url: https://www.pokeinvest.io/data-licensing
- group: other
  title: ''
  type: Licensing
  url: https://www.pokeinvest.io/data/commercial-use
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pokeinvest.io/privacy
created: '2026-12-25'
description: PokeInvest is a Pokemon card price and population data service, started in 2024 by a solo developer, that publishes card prices as the median of completed sales (eBay, TCGplayer, Goldin and other auction houses) at every grade from every grading company (PSA, CGC, BGS, TAG, ACE, SGC), PSA population reports, price and population history, the individual sales behind each price, a photo-based card scanner and verified eBay deals. It offers a keyless-to-start REST Data API with an OpenAPI 3.1 contract, bulk CSV market exports, official Python and JavaScript packages, and a remote streamable-HTTP MCP server for Claude, ChatGPT and Cursor.
image: https://www.pokeinvest.io/static/images/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.pokeinvest.io over streamable HTTP requiring an API key; 8 tools listed.
  name: PokeInvest MCP server
  slug: pokeinvest-mcp-server
modified: '2026-12-25'
name: PokeInvest
nav: Providers
network: true
overview: 'PokeInvest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cards API, Files API, Keys API, and 4 more. Tagged areas include Company, Pokemon, Trading Cards, Collectibles, and Pricing Data.


  The PokeInvest catalog on APIs.io includes 1 Spectral governance ruleset.


  PokeInvest''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, and 27 more developer resources.'
plans:
- name: PokeInvest Plans Pricing
  plan_count: 4
  slug: pokeinvest-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: PokeInvest Rate Limits Keyless
  slug: pokeinvest-io-rate-limits-keyless
- limit_count: 5
  name: PokeInvest Rate Limits
  slug: pokeinvest-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: PokeInvest API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 1
  slug: pokeinvest-io-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.29
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: PokeInvest Authentication
  slug: pokeinvest-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PokeInvest Domain Security
  slug: pokeinvest-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pokeinvest-io
tags:
- Company
- Pokemon
- Trading Cards
- Collectibles
- Pricing Data
- Card Grading
- Market Data
- MCP
website: https://www.pokeinvest.io/
---
