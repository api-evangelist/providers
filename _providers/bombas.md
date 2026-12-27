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
    error_semantics: derived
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce surface of the Bombas Shopify storefront. The store publishes a Universal Commerce Protocol merchant profile at https://shop.bombas.com/.well-known/ucp declaring UCP versions
  name: Bombas Commerce (UCP Shopping)
  slug: commerce
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/bombas/security/bombas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bombas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bombas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shop.bombas.com/agents.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bombas
- group: operate
  title: ''
  type: Support
  url: https://shop.bombas.com/pages/help
- group: start
  title: ''
  type: SignUp
  url: https://shop.bombas.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop.bombas.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.bombas.com/policies/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/bombas_stock/
- group: commercial
  href: https://artifacts.apis.io/bombas/terms/bombas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bombas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bombas/privacy/bombas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bombas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bombas/eligibility/bombas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bombas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bombas/ai-preferences/bombas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bombas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bombas/data-license/bombas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bombas-data-license.yml
created: '2026-07-31'
description: 'Bombas is a New York City based direct-to-consumer comfort apparel brand founded in 2013 by David Heath and Randy Goldberg, selling socks, underwear, t-shirts and slippers on a one-purchased-equals-one-donated model that has powered more than 200 million donated items through a network of over 4,000 giving partners serving people experiencing homelessness. The company is privately held, was funded on Shark Tank in 2014, and runs its ecommerce on Shopify Plus. Bombas does not publish a first-party developer program or REST API, but its storefront at shop.bombas.com exposes a real agent-facing commerce surface: a published llms.txt / agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and a live MCP endpoint at /api/ucp/mcp implementing the UCP Shopping Service, alongside OAuth 2.0 / OpenID Connect discovery for Shopify customer accounts.'
image: https://avatars.githubusercontent.com/u/30065139?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at shop.bombas.com over HTTP; 13 tools listed.
  name: Bombas MCP Server
  slug: bombas-ucp-shopping
modified: '2026-07-31'
name: Bombas
nav: Providers
network: true
overview: 'Bombas is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Apparel, and Direct to Consumer.


  Bombas'' developer surface includes documentation, support, signup flow, and 11 more developer resources.'
random_paper: 28
scopes:
- name: Bombas Scopes
  scope_count: 4
  slug: bombas-scopes
  summary_line: 4 scopes · authorizationCode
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
    base: 24.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.39
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 4.8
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
screenshot: https://apis.io/screenshots/bombas/bombas-2026-08-07T162716.png
security:
- kind: authentication
  name: Bombas Authentication
  slug: bombas-authentication
  summary_line: oauth2/openIdConnect/custom-header · 3 schemes
- kind: domain-security
  name: Bombas Domain Security
  slug: bombas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Read the Bombas catalog without transacting
  slug: bombas-catalog-lookup
  url: https://artifacts.apis.io/bombas/skills/bombas-catalog-lookup.md
- name: Shop the Bombas catalog and complete a checkout
  slug: bombas-shop-and-checkout
  url: https://artifacts.apis.io/bombas/skills/bombas-shop-and-checkout.md
slug: bombas
tags:
- Company
- Retail
- E-Commerce
- Apparel
- Direct to Consumer
- Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://bombas.com/
---
