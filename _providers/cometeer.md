---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cometeer's Universal Commerce Protocol shopping service, exposed over MCP (JSON-RPC 2.0 via HTTP POST) at /api/ucp/mcp and advertised from /.well-known/ucp. Thirteen tools cover catalog search and loo
  name: Cometeer UCP Commerce (MCP)
  slug: ucp-commerce
- baseURL: https://cometeer.com
  baseurl_source: spec
  description: Collection (category) browsing
  name: Cometeer Collections API
  slug: cometeer-collections-api
- baseURL: https://cometeer.com
  baseurl_source: spec
  conformant_ops: 1
  description: Product catalog browsing
  name: Cometeer Products API
  slug: cometeer-products-api
- baseURL: https://cometeer.com
  baseurl_source: spec
  description: Storefront search
  name: Cometeer Search API
  slug: cometeer-search-api
artifact_total: 12
collections:
- collection_type: open
  name: Cometeer Storefront (read-only agent surface)
  slug: open-cometeer-storefront
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://cometeer.com/blogs/tasting-notes.atom
- group: auth
  href: https://artifacts.apis.io/cometeer/security/cometeer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cometeer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cometeer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cometeer.com/agents.md
- group: agent
  href: https://artifacts.apis.io/cometeer/llms/cometeer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cometeer-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://help.cometeer.com/
- group: company
  title: ''
  type: Blog
  url: https://cometeer.com/blogs/tasting-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://cometeer.com/pages/shop-all-coffee
- group: start
  title: ''
  type: SignUp
  url: https://account.cometeer.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cometeer.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cometeer.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/cometeer/well-known/cometeer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cometeer-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cometeer/authentication/cometeer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cometeer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cometeer/scopes/cometeer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cometeer-scopes.yml
- group: design
  href: https://artifacts.apis.io/cometeer/conformance/cometeer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cometeer-conformance.yml
- group: design
  href: https://artifacts.apis.io/cometeer/lifecycle/cometeer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cometeer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cometeer/conventions/cometeer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cometeer-conventions.yml
- group: design
  href: https://artifacts.apis.io/cometeer/errors/cometeer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cometeer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cometeer/data-model/cometeer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cometeer-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cometeer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cometeer/terms/cometeer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cometeer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cometeer/privacy/cometeer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cometeer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cometeer/eligibility/cometeer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cometeer-eligibility.yml
created: '2026-08-01'
description: 'Cometeer is a Gloucester, Massachusetts coffee company, founded in 2015 by Matthew Roberts and Douglas Hoon, that brews specialty coffee at high extraction and then flash-freezes it with liquid nitrogen into single-serve capsules shipped direct to consumers by subscription. Coffees are roasted by third-wave partners including Counter Culture, Intelligentsia, Onyx, Square Mile, Equator and George Howell. Cometeer publishes no developer API, but its Shopify-hosted storefront exposes a substantial machine-readable agent surface: an /llms.txt agent instruction set, OpenID Connect and RFC 8414 authorization-server metadata on its own apex host, and a live Universal Commerce Protocol (UCP) merchant profile advertising an MCP endpoint for agent-driven cart, checkout and order flows.'
image: https://cometeer.com/cdn/shop/files/Cometeer01528.png?crop=center&height=480&v=1759521644&width=480
layout: provider
mcp_servers:
- description: Remote MCP server at cometeer.com over HTTP; 13 tools listed.
  name: Cometeer MCP Server
  slug: cometeer-ucp-shopping
modified: '2026-10-06'
name: Cometeer
nav: Providers
network: true
overview: 'Cometeer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Collections API, Products API, Search API, and 1 more. Tagged areas include Company, Coffee, Food and Beverage, E-Commerce, and Direct to Consumer.


  The Cometeer catalog on APIs.io includes 1 Spectral governance ruleset.


  Cometeer''s developer surface includes documentation, support, engineering blog, pricing, signup flow, authentication, and 17 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Cometeer API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 1
  slug: cometeer-rules
scopes:
- name: Cometeer Scopes
  scope_count: 4
  slug: cometeer-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 29.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.69
  coverage:
    artifact_dirs: 25
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 15.2
    developer_ergonomics: 29.7
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 31.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cometeer/cometeer-2026-08-07T163704.png
security:
- kind: authentication
  name: Cometeer Authentication
  slug: cometeer-authentication
  summary_line: none/openIdConnect/oauth2 · 3 schemes
- kind: domain-security
  name: Cometeer Domain Security
  slug: cometeer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Buy Cometeer coffee as an agent (UCP)
  slug: cometeer-agentic-purchase
  url: https://artifacts.apis.io/cometeer/skills/cometeer-agentic-purchase.md
- name: Browse the Cometeer coffee catalog
  slug: cometeer-browse-catalog
  url: https://artifacts.apis.io/cometeer/skills/cometeer-browse-catalog.md
slug: cometeer
tags:
- Company
- Coffee
- Food and Beverage
- E-Commerce
- Direct to Consumer
- Retail
- Subscription
- Agentic Commerce
- Shopify
- MCP
website: https://cometeer.com/
---
