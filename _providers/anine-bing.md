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
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.aninebing.com/collections/new-in
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aninebing.com/collections/new-in.atom
- group: company
  title: ''
  type: Website
  url: https://www.aninebing.com
- group: agent
  href: https://artifacts.apis.io/anine-bing/mcp/anine-bing-mcp.yml
  title: Anine Bing UCP shopping MCP
  type: MCPServer
  url: mcp/anine-bing-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anine-bing/llms/anine-bing-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/anine-bing-llms.txt
- group: agent
  href: https://artifacts.apis.io/anine-bing/skills/anine-bing-agents.md
  title: Anine Bing agent instructions (agents.md)
  type: AgentSkill
  url: skills/anine-bing-agents.md
- group: agent
  href: https://artifacts.apis.io/anine-bing/well-known/anine-bing-well-known.yml
  title: Well-known discovery index
  type: WellKnown
  url: well-known/anine-bing-well-known.yml
- group: auth
  href: https://artifacts.apis.io/anine-bing/authentication/anine-bing-authentication.yml
  title: Authentication profile
  type: Authentication
  url: authentication/anine-bing-authentication.yml
- group: other
  href: https://artifacts.apis.io/anine-bing/well-known/anine-bing-openid-configuration.json
  title: OIDC discovery (Shopify Customer Account API)
  type: OpenIDConnect
  url: well-known/anine-bing-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/anine-bing/scopes/anine-bing-scopes.yml
  title: OAuth scopes
  type: OAuthScopes
  url: scopes/anine-bing-scopes.yml
- group: auth
  href: https://artifacts.apis.io/anine-bing/security/anine-bing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anine-bing-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aninebing.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aninebing.com/policies/terms-of-service
- group: company
  title: Anine Bing Journal
  type: Blog
  url: https://www.aninebing.com/blogs/journal
- group: operate
  title: Contact
  type: Support
  url: https://www.aninebing.com/pages/contact
- group: commercial
  href: https://artifacts.apis.io/anine-bing/terms/anine-bing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anine-bing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anine-bing/privacy/anine-bing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anine-bing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anine-bing/eligibility/anine-bing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anine-bing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anine-bing/ai-preferences/anine-bing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anine-bing-ai-preferences.yml
created: '2026-07-17'
description: 'Anine Bing is a Los Angeles-based contemporary womenswear and fashion brand selling apparel, denim, footwear, and accessories direct to consumers through its online store at aninebing.com. The storefront runs on Shopify and exposes a modern agent-commerce surface: a published /llms.txt and /agents.md, a Universal Commerce Protocol (ucp.dev) merchant profile at /.well-known/ucp, and a live UCP shopping MCP endpoint for agent-driven catalog search, cart, and buyer-approved checkout. Customer authentication is provided by Shopify''s Customer Account API over OpenID Connect. Originally added to the API Evangelist network as a portfolio lead of Index Ventures, this profile has been enriched from the brand''s real public agent, auth, and discovery surfaces.'
image: https://www.aninebing.com/cdn/shop/files/Screen_Shot_2019-11-20_at_9.53.49_AM.png?v=1614725796
layout: provider
mcp_servers:
- description: Live Universal Commerce Protocol (UCP, ucp.dev) shopping MCP endpoint for the Anine Bing Shopify storefront. Enables agent-driven catalog search, cart, and buyer-approved checkout. This is Shopify's n
  name: Anine Bing UCP shopping MCP
  slug: anine-bing-ucp-shopping
modified: '2026-10-06'
name: Anine Bing
nav: Providers
network: true
overview: 'Anine Bing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Fashion, Apparel, and E-Commerce.


  Anine Bing''s developer surface includes engineering blog, authentication, support, and 16 more developer resources.'
random_paper: 24
scopes:
- name: Anine Bing Scopes
  scope_count: 4
  slug: anine-bing-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 16.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.3
  provenance:
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anine-bing/anine-bing-2026-08-07T161415.png
security:
- kind: authentication
  name: Anine Bing Authentication
  slug: anine-bing-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Anine Bing Domain Security
  slug: anine-bing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anine-bing
tags:
- Company
- Retail
- Fashion
- Apparel
- E-Commerce
- Shopify
- Agentic Commerce
- MCP
website: https://www.aninebing.com
---
