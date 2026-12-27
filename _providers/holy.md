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
    rate_limit_signal: false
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
- description: 'HOLY''s Shopify-powered storefront and its agentic-commerce surface: a hosted Storefront MCP server (product search, cart, policies), a Universal Commerce Protocol (UCP) endpoint, Shopify Customer Acco'
  name: HOLY Storefront & Agentic Commerce
  slug: holy-storefront-agentic-commerce
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://de.holy.com
- group: company
  title: ''
  type: About
  url: https://de.holy.com/pages/our-story
- group: operate
  title: ''
  type: Support
  url: https://de.holy.com/pages/help-center
- group: operate
  title: ''
  type: HelpCenter
  url: https://de.holy.com/pages/help-center
- group: operate
  title: ''
  type: Contact
  url: https://de.holy.com/pages/contact-form
- group: commercial
  title: ''
  type: TermsOfService
  url: https://de.holy.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://de.holy.com/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://de.holy.com/account
- group: agent
  href: https://artifacts.apis.io/holy/mcp/holy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/holy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/holy/well-known/holy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/holy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/holy/authentication/holy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/holy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/holy/scopes/holy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/holy-scopes.yml
- group: other
  href: https://artifacts.apis.io/holy/well-known/holy-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/holy-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/holy/llms/holy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holy-llms.txt
- group: agent
  href: https://artifacts.apis.io/holy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/holy/conventions/holy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/holy-conventions.yml
- group: auth
  href: https://artifacts.apis.io/holy/security/holy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/holy/terms/holy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/holy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/holy/privacy/holy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/holy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/holy/eligibility/holy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/holy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/holy/ai-preferences/holy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/holy-ai-preferences.yml
created: '2026-07-17'
description: 'HOLY is a German direct-to-consumer beverage brand offering sugar-free, powdered and syrup-based drink mixes that customers prepare with water or milk. Its product families span HOLY Energy (caffeine and vitamins), HOLY Iced Tea, HOLY Hydration (isotonic electrolytes), HOLY Milkshake (low-calorie), and HOLY Syrup. Founded by three friends (Matze, Fred, and Phil), the company grew from a shared apartment to 50+ employees, 2 million customers, and 500,000+ social followers, positioned on "great taste with a good conscience." HOLY sells online via a Shopify storefront and exposes a modern agentic-commerce surface: a hosted Storefront MCP server, a Universal Commerce Protocol (UCP) endpoint, llms.txt / agents.md agent instructions, and Shopify Customer Account OAuth/OIDC.'
image: https://de.holy.com/cdn/shop/files/holy-syrup-2.png?v=1775851476
layout: provider
mcp_servers:
- description: HOLY's hosted Shopify Storefront MCP server for agentic commerce. Exposes catalog search, cart management, product detail lookup, and store-policy/FAQ retrieval over the Model Context Protocol. A seco
  name: HOLY MCP Server
  slug: holy-storefront
modified: '2026-07-19'
name: HOLY
nav: Providers
network: true
overview: 'HOLY is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Beverages, Direct to Consumer, and E-Commerce.


  HOLY''s developer surface includes support, authentication, and 19 more developer resources.'
random_paper: 4
scopes:
- name: HOLY Scopes
  scope_count: 4
  slug: holy-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 21.0
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/holy/holy-2026-08-07T170240.png
security:
- kind: authentication
  name: HOLY Authentication
  slug: holy-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: HOLY Domain Security
  slug: holy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: holy
tags:
- Company
- Consumer
- Beverages
- Direct to Consumer
- E-Commerce
- Agentic Commerce
- Shopify
- Germany
website: https://de.holy.com
---
