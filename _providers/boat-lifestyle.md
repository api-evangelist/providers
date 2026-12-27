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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Universal Commerce Protocol (UCP) shopping service boAt Lifestyle serves from its own storefront host over MCP. An anonymous JSON-RPC tools/list returns 13 tools covering catalog search and lookup
  name: boAt Lifestyle UCP Commerce MCP
  slug: boat-lifestyle-ucp-mcp
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.boat-lifestyle.com/blogs/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.boat-lifestyle.com/blogs/news.atom
- group: auth
  href: https://artifacts.apis.io/boat-lifestyle/security/boat-lifestyle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boat-lifestyle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.boat-lifestyle.com/
- group: company
  title: ''
  type: Blog
  url: https://www.boat-lifestyle.com/blogs/blog
- group: operate
  title: ''
  type: Support
  url: https://www.boat-lifestyle.com/pages/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boat-lifestyle.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boat-lifestyle.com/policies/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/boat-lifestyle-stock
- group: agent
  href: https://artifacts.apis.io/boat-lifestyle/well-known/boat-lifestyle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boat-lifestyle-well-known.yml
- group: agent
  href: https://artifacts.apis.io/boat-lifestyle/llms/boat-lifestyle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boat-lifestyle-llms.txt
- group: agent
  href: https://artifacts.apis.io/boat-lifestyle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/boat-lifestyle/mcp/boat-lifestyle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/boat-lifestyle-mcp.yml
- group: auth
  href: https://artifacts.apis.io/boat-lifestyle/authentication/boat-lifestyle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boat-lifestyle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/boat-lifestyle/scopes/boat-lifestyle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boat-lifestyle-scopes.yml
- group: design
  href: https://artifacts.apis.io/boat-lifestyle/conventions/boat-lifestyle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boat-lifestyle-conventions.yml
- group: design
  href: https://artifacts.apis.io/boat-lifestyle/conventions/boat-lifestyle-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/boat-lifestyle-conventions.yml
- group: design
  href: https://artifacts.apis.io/boat-lifestyle/conformance/boat-lifestyle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boat-lifestyle-conformance.yml
- group: design
  href: https://artifacts.apis.io/boat-lifestyle/lifecycle/boat-lifestyle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boat-lifestyle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/boat-lifestyle/data-model/boat-lifestyle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boat-lifestyle-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/boat-lifestyle/terms/boat-lifestyle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boat-lifestyle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boat-lifestyle/privacy/boat-lifestyle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boat-lifestyle-privacy-policy.yml
created: '2026-08-08'
description: 'boAt (legal entity Imagine Marketing Limited) is an India-based consumer electronics brand founded in 2016 by Aman Gupta and Sameer Mehta, selling wireless earbuds, headphones, smartwatches, home audio and mobile accessories. Its direct-to-consumer storefront at boat-lifestyle.com runs on Shopify and exposes a real, anonymous agent commerce surface: a Universal Commerce Protocol (UCP 2026-04-08) merchant profile at /.well-known/ucp, a live MCP endpoint at /api/ucp/mcp serving 13 catalog, cart, checkout and order tools over JSON-RPC, published agent instructions at /agents.md and /llms.txt, and Shopify Customer Accounts OpenID Connect discovery. There is no first-party developer program, no OpenAPI, and no partner API portal — the machine-readable contract is the MCP tools/list manifest, which is platform-provided by Shopify rather than authored by boAt.'
image: https://www.boat-lifestyle.com/cdn/shop/files/profile-1_2e1d2124-ba4c-43f0-bb83-0e6ee038ff30.png?v=1681111976
layout: provider
mcp_servers:
- description: Remote MCP server at www.boat-lifestyle.com over HTTP; 13 tools listed.
  name: Boat Lifestyle MCP Server
  slug: boat-lifestyle-ucp
modified: '2026-10-06'
name: Boat Lifestyle
nav: Providers
network: true
overview: 'Boat Lifestyle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, E-Commerce, Retail, and Audio.


  Boat Lifestyle''s developer surface includes engineering blog, support, authentication, and 19 more developer resources.'
random_paper: 4
scopes:
- name: Boat Lifestyle Scopes
  scope_count: 4
  slug: boat-lifestyle-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 20.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 22.2
  provenance:
    conformance: derived
    mcp: platform-generated
    skills: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boat-lifestyle/boat-lifestyle-2026-09-02T144931.png
security:
- kind: authentication
  name: Boat Lifestyle Authentication
  slug: boat-lifestyle-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Boat Lifestyle Domain Security
  slug: boat-lifestyle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: boAt Lifestyle agent commerce — search, cart, checkout
  slug: boat-lifestyle-agent-commerce
  url: https://artifacts.apis.io/boat-lifestyle/skills/boat-lifestyle-agent-commerce.md
slug: boat-lifestyle
tags:
- Company
- Consumer Electronics
- E-Commerce
- Retail
- Audio
- Wearables
- Agentic Commerce
- MCP
- Shopify
- India
website: https://www.boat-lifestyle.com/
---
