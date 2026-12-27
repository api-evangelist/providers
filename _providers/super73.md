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
    dynamic_client_registration: true
    error_semantics: false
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
  score: 24.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The agent-facing commerce API for the SUPER73 North American storefront. Implements the Universal Commerce Protocol (UCP) 2026-08-25 over MCP: a merchant profile at /.well-known/ucp declares the suppo'
  name: SUPER73 Agent Commerce (UCP/MCP)
  slug: super73-agent-commerce
- description: The Shopify Storefront GraphQL API served on SUPER73's own host. Anonymous introspection and anonymous read queries against SUPER73 catalog, collection, page, blog and shop data succeed with no access
  name: SUPER73 Storefront GraphQL API
  slug: super73-storefront-graphql
- description: The agent-facing commerce API for the European SUPER73 storefront, operated by SUPER73 BV on the super73europe Shopify store. Identical UCP 2026-08-25 / MCP surface to the North American store — the s
  name: SUPER73 BV Agent Commerce (UCP/MCP)
  slug: super73-eu-agent-commerce
artifact_total: 13
common:
- group: company
  title: ''
  type: Website
  url: https://super73.com/
- group: docs
  title: ''
  type: Documentation
  url: https://super73.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://super73.com/pages/support
- group: company
  title: ''
  type: Blog
  url: https://super73.com/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://super73.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://super73.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://super73.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/super73/well-known/super73-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/super73-well-known.yml
- group: design
  href: https://artifacts.apis.io/super73/conformance/super73-conformance.yml
  title: ''
  type: Conformance
  url: conformance/super73-conformance.yml
- group: design
  href: https://artifacts.apis.io/super73/lifecycle/super73-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/super73-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/super73/security/super73-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/super73-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/super73/plans/super73-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/super73-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/super73/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/super73/mcp/super73-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/super73-mcp.yml
- group: build
  href: https://artifacts.apis.io/super73/mcp/super73-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/super73-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/super73/llms/super73-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/super73-llms.txt
- group: docs
  href: https://artifacts.apis.io/super73/graphql/super73-storefront-graphql.yml
  title: ''
  type: GraphQL
  url: graphql/super73-storefront-graphql.yml
- group: auth
  href: https://artifacts.apis.io/super73/authentication/super73-authentication.yml
  title: ''
  type: Authentication
  url: authentication/super73-authentication.yml
- group: auth
  href: https://artifacts.apis.io/super73/scopes/super73-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/super73-scopes.yml
- group: design
  href: https://artifacts.apis.io/super73/conventions/super73-conventions.yml
  title: ''
  type: Conventions
  url: conventions/super73-conventions.yml
- group: operate
  href: https://artifacts.apis.io/super73/rate-limits/super73-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/super73-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/super73/data-model/super73-data-model.yml
  title: ''
  type: DataModel
  url: data-model/super73-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/super73/terms/super73-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/super73-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/super73/privacy/super73-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/super73-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/super73/eligibility/super73-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/super73-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/super73/ai-preferences/super73-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/super73-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/super73/data-license/super73-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/super73-data-license.yml
created: '2026-08-29'
description: 'SUPER73 (legally SUPER73, Inc., founded 2016 in Orange County, California as Lithium Cycles) is an American electric-bicycle and lifestyle adventure brand best known for its moped-styled Class 2 e-bikes — the S-Series, ZX, RX, R-Series Adventure and the 2026 A-Series with modular dual-battery technology. The company sells direct-to-consumer through Shopify storefronts in North America (super73.com) and Europe (eu.super73.com, operated by SUPER73 BV), and pairs its bikes with a mobile app that adds Bluetooth ride telemetry plus a cellular IoT upgrade for GPS tracking, movement alerts, digital bike passport and remote immobilizer. SUPER73 publishes no traditional developer program, but both storefronts expose a real, anonymous, machine-callable agent surface: an /llms.txt and /agents.md agent instruction document, a Universal Commerce Protocol (UCP 2026-08-25) merchant profile at /.well-known/ucp, a live MCP endpoint at /api/ucp/mcp serving 13 commerce tools with full JSON Schema,
  and an anonymously introspectable Shopify Storefront GraphQL API.'
image: https://super73.com/cdn/shop/files/Super73_Logo-Horizontal-Full-Tag_1200x628_ac39ec97-b650-40d2-b3d0-8c573b7fc9e7.jpg?v=1707761079
layout: provider
mcp_servers:
- description: 'SUPER73''s North American storefront exposes a hosted, remote MCP server implementing the Universal Commerce Protocol (UCP) shopping service. tools/list answers anonymously over plain JSON-RPC with 13 '
  name: SUPER73 Agent Commerce MCP Server
  slug: super73-agent-commerce-mcp-server
- description: The European SUPER73 storefront (operated by SUPER73 BV) exposes its own hosted remote MCP server implementing the same Universal Commerce Protocol shopping service as the North American store. tools/
  name: SUPER73 BV Agent Commerce MCP Server
  slug: super73-bv-agent-commerce-mcp-server
modified: '2026-08-29'
name: Super73
nav: Providers
network: true
overview: 'Super73 is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Bikes, Micromobility, E-Commerce, Agentic Commerce, and Consumer Hardware.


  Super73''s developer surface includes documentation, support, engineering blog, signup flow, authentication, and 22 more developer resources.'
plans:
- name: Super73 Plans Pricing
  plan_count: 0
  slug: super73-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Super73 Rate Limits
  slug: super73-rate-limits
scopes:
- name: Super73 Scopes
  scope_count: 4
  slug: super73-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 24.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.91
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 26.9
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/super73/super73-2026-09-02T161213.png
security:
- kind: authentication
  name: Super73 Authentication
  slug: super73-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Super73 Domain Security
  slug: super73-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: super73-browse-catalog
  slug: super73-browse-catalog
  url: https://artifacts.apis.io/super73/skills/super73-browse-catalog.md
- name: super73-buy-a-bike
  slug: super73-buy-a-bike
  url: https://artifacts.apis.io/super73/skills/super73-buy-a-bike.md
- name: super73-price-a-basket
  slug: super73-price-a-basket
  url: https://artifacts.apis.io/super73/skills/super73-price-a-basket.md
slug: super73
tags:
- Electric Bikes
- Micromobility
- E-Commerce
- Agentic Commerce
- Consumer Hardware
- MCP
- Universal Commerce Protocol
- Shopify
- Direct to Consumer
- IoT
- Transportation
website: https://super73.com/
---
