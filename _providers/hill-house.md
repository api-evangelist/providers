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
    agentic_commerce: false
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
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/hill-house/security/hill-house-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hill-house-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hill-house/mcp/hill-house-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hill-house-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hill-house/well-known/hill-house-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hill-house-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hill-house/authentication/hill-house-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hill-house-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hill-house/scopes/hill-house-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hill-house-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://hillhousehome.com
- group: start
  title: ''
  type: Login
  url: https://hillhousehome.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://hillhousehome.com/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://hillhousehome.com/blogs/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hillhousehome.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hillhousehome.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/hill-house/terms/hill-house-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hill-house-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hill-house/privacy/hill-house-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hill-house-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hill-house/eligibility/hill-house-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hill-house-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hill-house/data-license/hill-house-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hill-house-data-license.yml
created: '2026-07-17'
description: Hill House Home is a digital-first lifestyle brand that brings beauty and joy to everyday rituals. Since launching with bedding in 2016 it has extended its collections to bath, baby, accessories and apparel, including the widely beloved Nap Dress. The direct-to-consumer storefront at hillhousehome.com runs on Shopify and exposes a live, public Storefront MCP server (catalog search, cart, and store-policy tools) at /api/mcp, plus Shopify Customer Account OAuth 2.0 / OpenID Connect discovery for customer-scoped access. Surfaced as an 8vc portfolio company and enriched from its public commerce surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hill-house.png
layout: provider
mcp_servers:
- description: Remote MCP server at hillhousehome.com over HTTP; 5 tools listed.
  name: Hill House Home Storefront MCP
  slug: hill-house-home-storefront-mcp
modified: '2026-07-19'
name: Hill House
nav: Providers
network: true
overview: 'Hill House is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Home Goods, and Apparel.


  Hill House''s developer surface includes authentication, support, engineering blog, and 12 more developer resources.'
random_paper: 10
scopes:
- name: Hill House Scopes
  scope_count: 4
  slug: hill-house-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hill-house/hill-house-2026-08-07T170218.png
security:
- kind: authentication
  name: Hill House Authentication
  slug: hill-house-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Hill House Domain Security
  slug: hill-house-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hill-house
tags:
- Company
- E-Commerce
- Retail
- Home Goods
- Apparel
- Direct to Consumer
- Consumer Brand
- Shopify
- MCP
website: https://hillhousehome.com
---
