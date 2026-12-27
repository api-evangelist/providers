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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Universal Commerce Protocol (UCP) agent-commerce surface for the LINSY HOME storefront (www.linsyhome.com, Shopify shop linsy-home.myshopify.com). Agents discover the merchant profile at /.well-kn
  name: LINSY HOME UCP Commerce API (MCP)
  slug: linsy-home-ucp
- description: The Universal Commerce Protocol (UCP) agent-commerce surface for the Linsy official storefront (linsy.com, Shopify shop linsyofficial.myshopify.com). Same UCP shopping service and capability set as th
  name: Linsy Official Store UCP Commerce API (MCP)
  slug: linsy-official-ucp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/linsy/security/linsy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linsy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.linsyhome.com/
- group: start
  title: ''
  type: Portal
  url: https://www.linsyhome.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.linsyhome.com/account/register
- group: start
  title: ''
  type: Login
  url: https://www.linsyhome.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://www.linsyhome.com/pages/user-support
- group: operate
  title: ''
  type: Contact
  url: https://www.linsyhome.com/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://www.linsyhome.com/blogs/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linsyhome.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linsyhome.com/policies/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.linsyhome.com/pages/about-us
- group: agent
  href: https://artifacts.apis.io/linsy/llms/linsy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linsy-llms.txt
- group: agent
  href: https://artifacts.apis.io/linsy/mcp/linsy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linsy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/linsy/well-known/linsy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linsy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/linsy/authentication/linsy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linsy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linsy/scopes/linsy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linsy-scopes.yml
- group: design
  href: https://artifacts.apis.io/linsy/conformance/linsy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linsy-conformance.yml
- group: design
  href: https://artifacts.apis.io/linsy/conventions/linsy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linsy-conventions.yml
- group: design
  href: https://artifacts.apis.io/linsy/lifecycle/linsy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linsy-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/linsy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/linsy/terms/linsy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linsy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linsy/privacy/linsy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linsy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linsy/eligibility/linsy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linsy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/linsy/ai-preferences/linsy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linsy-ai-preferences.yml
created: '2026-07-17'
description: 'Linsy (LINSY HOME) is a direct-to-consumer modular furniture brand founded in 2007, selling True Modular sofas, sectionals, reclining couches, modular storage cabinets, replacement covers and accessories to households in the United States and other markets from U.S. warehouse fulfillment. Linsy operates two Shopify storefronts — www.linsyhome.com and linsy.com — and both expose a machine-readable agent surface: a published llms.txt/agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, an MCP endpoint for agent-driven catalog search, cart, checkout and fulfillment, and OpenID Connect discovery for Shopify customer accounts. Linsy was surfaced as a portfolio company of Hongshan.'
image: https://www.linsyhome.com/cdn/shop/files/LINSY_HOME_LOGO.png
layout: provider
mcp_servers:
- description: Linsy publishes a live Model Context Protocol endpoint on each of its storefronts as the transport for the Universal Commerce Protocol (UCP) shopping service. Agents discover the merchant profile at /
  name: Linsy UCP Commerce MCP
  slug: linsy-ucp-commerce-mcp
modified: '2026-07-19'
name: Linsy
nav: Providers
network: true
overview: 'Linsy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Furniture.


  Linsy''s developer surface includes developer portal, signup flow, support, engineering blog, authentication, and 19 more developer resources.'
random_paper: 39
scopes:
- name: Linsy Scopes
  scope_count: 4
  slug: linsy-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 22.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.16
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 24.2
  provenance:
    conformance: derived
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
screenshot: https://apis.io/screenshots/linsy/linsy-2026-08-07T171724.png
security:
- kind: authentication
  name: Linsy Authentication
  slug: linsy-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Linsy Domain Security
  slug: linsy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: linsy-buy-modular-sofa
  slug: linsy-buy-modular-sofa
  url: https://artifacts.apis.io/linsy/skills/linsy-buy-modular-sofa.md
slug: linsy
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Furniture
- Home Goods
- Direct to Consumer
- Agentic Commerce
- Shopify
- MCP
website: https://www.linsyhome.com/
---
