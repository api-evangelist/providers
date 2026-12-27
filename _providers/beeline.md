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
    agent_skills: false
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://beeline.co/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://beeline.co
- group: company
  title: ''
  type: Blog
  url: https://beeline.co/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://beeline.co/pages/contact
- group: start
  title: ''
  type: Login
  url: https://beeline.co/account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beeline.co/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beeline.co/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/beeline/mcp/beeline-mcp.yml
  title: Beeline UCP shopping MCP (Shopify storefront)
  type: MCPServer
  url: mcp/beeline-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beeline/well-known/beeline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beeline-well-known.yml
- group: agent
  href: https://artifacts.apis.io/beeline/llms/beeline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beeline-llms.txt
- group: auth
  href: https://artifacts.apis.io/beeline/authentication/beeline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beeline-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beeline/scopes/beeline-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beeline-scopes.yml
- group: auth
  href: https://artifacts.apis.io/beeline/security/beeline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beeline-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/beeline/terms/beeline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beeline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beeline/privacy/beeline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beeline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beeline/eligibility/beeline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beeline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beeline/ai-preferences/beeline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beeline-ai-preferences.yml
created: '2026-07-17'
description: Beeline makes smart navigation devices and a companion mobile app for cyclists and motorcyclists. Its compact handlebar-mounted devices — Beeline Velo for bicycles and Beeline Moto for motorcycles — use a simple directional and turn-by-turn interface to help riders find their way around towns and cities, discover better routes, and record their journeys. The London-based company is backed by Seedcamp. Beeline sells direct to consumers through a Shopify-hosted storefront at beeline.co, which exposes an agent-facing commerce surface — a Universal Commerce Protocol (UCP) MCP endpoint, Shopify customer-account OIDC, and an llms.txt agent policy — rather than a first-party developer product API.
image: https://beeline.co/cdn/shop/files/Beeline_logo_favicon.png?v=1748928074&width=180
layout: provider
mcp_servers:
- description: Remote MCP server at beeline.co over HTTP; 5 tools listed.
  name: Beeline UCP shopping MCP (Shopify storefront)
  slug: beeline-ucp-shopping
modified: '2026-10-06'
name: Beeline
nav: Providers
network: true
overview: 'Beeline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Navigation, Cycling, Motorcycles, and Hardware.


  Beeline''s developer surface includes engineering blog, support, authentication, and 14 more developer resources.'
random_paper: 4
scopes:
- name: Beeline Scopes
  scope_count: 4
  slug: beeline-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.21
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 19.2
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/beeline/beeline-2026-08-07T162256.png
security:
- kind: authentication
  name: Beeline Authentication
  slug: beeline-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Beeline Domain Security
  slug: beeline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beeline
tags:
- Company
- Navigation
- Cycling
- Motorcycles
- Hardware
- GPS
- Location
- Maps
- Mobile App
- Consumer Electronics
- E-Commerce
website: https://beeline.co
---
