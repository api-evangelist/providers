---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The agent-callable commerce surface of HODINKEE Shop. Two Model Context Protocol endpoints are served from shop.hodinkee.com and answered a real tools/list anonymously on 2026-08-22: /api/ucp/mcp impl'
  name: HODINKEE Shop Agent Commerce (UCP / MCP)
  slug: hodinkee-shop-agent-commerce-ucp-mcp
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://www.hodinkee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shop.hodinkee.com/agents.md
- group: agent
  href: https://artifacts.apis.io/hodinkee/mcp/hodinkee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hodinkee-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hodinkee/llms/hodinkee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hodinkee-llms.txt
- group: agent
  href: https://artifacts.apis.io/hodinkee/well-known/hodinkee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hodinkee-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hodinkee/authentication/hodinkee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hodinkee-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hodinkee/scopes/hodinkee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hodinkee-scopes.yml
- group: design
  href: https://artifacts.apis.io/hodinkee/conventions/hodinkee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hodinkee-conventions.yml
- group: design
  href: https://artifacts.apis.io/hodinkee/conformance/hodinkee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hodinkee-conformance.yml
- group: design
  href: https://artifacts.apis.io/hodinkee/errors/hodinkee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hodinkee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hodinkee/data-model/hodinkee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hodinkee-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hodinkee/rate-limits/hodinkee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hodinkee-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hodinkee/lifecycle/hodinkee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hodinkee-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/hodinkee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/hodinkee/plans/hodinkee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hodinkee-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/hodinkee/packages/hodinkee-packages.yml
  title: ''
  type: Packages
  url: packages/hodinkee-packages.yml
- group: auth
  href: https://artifacts.apis.io/hodinkee/security/hodinkee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hodinkee-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hodinkee
- group: operate
  title: ''
  type: Support
  url: https://www.hodinkee.com/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://www.hodinkee.com/latest
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hodinkee.com/articles/rss.xml
- group: start
  title: ''
  type: SignUp
  url: https://www.hodinkee.com/signup
- group: start
  title: ''
  type: Login
  url: https://shop.hodinkee.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hodinkee.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hodinkee.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/hodinkee/terms/hodinkee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hodinkee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hodinkee/privacy/hodinkee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hodinkee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hodinkee/eligibility/hodinkee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hodinkee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hodinkee/ai-preferences/hodinkee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hodinkee-ai-preferences.yml
created: '2026-08-22'
description: 'Hodinkee is a New York-based watch media and e-commerce company founded in 2008, publishing editorial, video and its print Magazine at www.hodinkee.com and selling new and pre-owned watches, straps and accessories through HODINKEE Shop at shop.hodinkee.com. It was acquired by the Watches of Switzerland Group in October 2024. Hodinkee runs no developer program and publishes no OpenAPI, developer portal or API reference. Its one machine-readable integration surface is agentic commerce: the Shopify-hosted store serves a Universal Commerce Protocol merchant profile at /.well-known/ucp and two live, anonymously callable MCP endpoints for catalog search, cart and checkout, advertised from the store''s own robots.txt and llms.txt.'
image: https://www.hodinkee.com/favicon.png
layout: provider
mcp_servers:
- description: HODINKEE Shop (shop.hodinkee.com) exposes two live, anonymously reachable Model Context Protocol endpoints. Both answered a real JSON-RPC tools/list on 2026-08-22 with full inputSchema payloads — no O
  name: HODINKEE Shop MCP
  slug: hodinkee-shop-mcp
modified: '2026-08-22'
name: Hodinkee
nav: Providers
network: true
overview: 'Hodinkee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Watches, Luxury Goods, E-Commerce, and Media.


  Hodinkee''s developer surface includes documentation, authentication, support, engineering blog, signup flow, and 24 more developer resources.'
plans:
- name: Hodinkee Plans Pricing
  plan_count: 0
  slug: hodinkee-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Hodinkee Rate Limits
  slug: hodinkee-rate-limits
scopes:
- name: Hodinkee Scopes
  scope_count: 4
  slug: hodinkee-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 24.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.43
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.4
  provenance:
    conformance: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hodinkee/hodinkee-2026-09-02T145738.png
security:
- kind: authentication
  name: Hodinkee Authentication
  slug: hodinkee-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Hodinkee Domain Security
  slug: hodinkee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: hodinkee-build-a-cart
  slug: hodinkee-build-a-cart
  url: https://artifacts.apis.io/hodinkee/skills/hodinkee-build-a-cart.md
- name: hodinkee-find-a-watch
  slug: hodinkee-find-a-watch
  url: https://artifacts.apis.io/hodinkee/skills/hodinkee-find-a-watch.md
slug: hodinkee
tags:
- Company
- Watches
- Luxury Goods
- E-Commerce
- Media
- Publishing
- Retail
- Agentic Commerce
- MCP
- Shopify
website: https://www.hodinkee.com/
---
