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
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The footway.com storefront''s agent-facing commerce surface. Built on Shopify, it implements the Universal Commerce Protocol (UCP) for agent-driven commerce: a UCP merchant profile at /.well-known/ucp '
  name: Footway Agent Commerce (UCP)
  slug: footway-agent-commerce-ucp
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://about.footway.com/en/news
- group: company
  title: ''
  type: Website
  url: https://www.footway.co.uk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://footway.com/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://footway.com/agents.md
- group: agent
  href: https://artifacts.apis.io/footway/mcp/footway-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/footway-mcp.yml
- group: agent
  href: https://artifacts.apis.io/footway/llms/footway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/footway-llms.txt
- group: agent
  href: https://artifacts.apis.io/footway/well-known/footway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/footway-well-known.yml
- group: auth
  href: https://artifacts.apis.io/footway/authentication/footway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/footway-authentication.yml
- group: auth
  href: https://artifacts.apis.io/footway/scopes/footway-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/footway-scopes.yml
- group: design
  href: https://artifacts.apis.io/footway/conventions/footway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/footway-conventions.yml
- group: design
  href: https://artifacts.apis.io/footway/conformance/footway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/footway-conformance.yml
- group: auth
  href: https://artifacts.apis.io/footway/security/footway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/footway-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/footway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://footway.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://footway.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://footway.com/policies/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://footway.com/account
- group: company
  title: ''
  type: Blog
  url: https://about.footway.com
- group: commercial
  href: https://artifacts.apis.io/footway/terms/footway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/footway-terms-of-service.yml
created: '2026-07-17'
description: 'Footway is a Nordic, data-driven e-commerce group (Nasdaq First North Growth Market, Stockholm) that operates the Footway footwear-and-fashion marketplace across roughly 24 European markets, carrying around 800 brands for more than two million customers, alongside its Operations-as-a-Service ("ECOM IN A BOX") merchant infrastructure at footwayplus.com / oaas.footway.com and a merchant portal at merchant.footwayplus.com. The consumer storefront at footway.com runs on Shopify and exposes an agent-native commerce surface: an llms.txt / agents.md agent guide, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a UCP MCP endpoint for buyer-approved agent checkout, and Shopify Customer Account OpenID Connect / OAuth 2.0 authentication.'
image: https://footway.com/cdn/shop/files/Namnlos_presentation_4_245a932a-42a0-441f-bdd5-b609ade84b97.svg?v=1744815789
layout: provider
mcp_servers:
- description: 'Universal Commerce Protocol (UCP) MCP endpoint for the footway.com Shopify storefront. Agents use it for buyer-approved, agent-driven commerce: catalog search, cart creation, and checkout. Checkout re'
  name: Footway MCP Server
  slug: footway-ucp-commerce
modified: '2026-10-06'
name: Footway
nav: Providers
network: true
overview: 'Footway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Marketplace, and Retail.


  Footway''s developer surface includes engineering blog, documentation, authentication, support, signup flow, and 14 more developer resources.'
random_paper: 17
scopes:
- name: Footway Scopes
  scope_count: 4
  slug: footway-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.48
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 25.5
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
screenshot: https://apis.io/screenshots/footway/footway-2026-07-25T214920.png
security:
- kind: authentication
  name: Footway Authentication
  slug: footway-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Footway Domain Security
  slug: footway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Buy a product on Footway as an agent (UCP)
  slug: footway-agent-purchase
  url: https://artifacts.apis.io/footway/skills/footway-agent-purchase.md
slug: footway
tags:
- Company
- Consumer
- E-Commerce
- Marketplace
- Retail
- Footwear
- Fashion
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Nordic
website: https://www.footway.co.uk
---
