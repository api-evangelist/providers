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
api_count: 1
apis:
- description: 'Agent-facing commerce surface for the CandyClub Shopify storefront: a Universal Commerce Protocol (UCP) MCP endpoint plus read-only storefront browsing, governed by an llms.txt agent guide and Shopify'
  name: CandyClub Agent Commerce (UCP)
  slug: candyclub-agent-commerce-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://candyclub.com/blogs/news
- group: company
  title: ''
  type: BlogRSS
  url: https://candyclub.com/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://candyclub.com
- group: agent
  href: https://artifacts.apis.io/candyclub/llms/candyclub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/candyclub-llms.txt
- group: agent
  href: https://artifacts.apis.io/candyclub/mcp/candyclub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/candyclub-mcp.yml
- group: agent
  href: https://artifacts.apis.io/candyclub/well-known/candyclub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/candyclub-well-known.yml
- group: auth
  href: https://artifacts.apis.io/candyclub/authentication/candyclub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/candyclub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/candyclub/scopes/candyclub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/candyclub-scopes.yml
- group: design
  href: https://artifacts.apis.io/candyclub/conventions/candyclub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/candyclub-conventions.yml
- group: auth
  href: https://artifacts.apis.io/candyclub/security/candyclub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candyclub-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://account.candyclub.com/authentication/oauth/authorize
- group: commercial
  title: ''
  type: TermsOfService
  url: https://candyclub.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://candyclub.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/candyclub/terms/candyclub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/candyclub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/candyclub/privacy/candyclub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/candyclub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/candyclub/eligibility/candyclub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/candyclub-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/candyclub/data-license/candyclub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/candyclub-data-license.yml
created: '2026-07-17'
description: 'CandyClub is a premium candy and confectionery brand founded in 2015, best known for its direct-to-consumer candy subscription boxes and its wholesale program that supplies curated specialty candies to boutique shops, hotels, resorts, and national retailers. The candyclub.com storefront runs on Shopify and is agent-commerce ready: it publishes an llms.txt agent guide, Shopify Customer Account OpenID Connect authentication, and a Universal Commerce Protocol (UCP) MCP endpoint that lets AI shopping agents search the catalog, build carts, apply discounts, and complete buyer-approved checkouts. CandyClub was added to the API Evangelist network as a 500 Global portfolio company; this profile is enriched from its public storefront, well-known discovery documents, and UCP/agent surface.'
image: https://candyclub.com/cdn/shop/files/cc_logo.webp?v=1767705737&width=300
layout: provider
mcp_servers:
- description: Remote MCP server at candyclub.com over HTTP; 5 tools listed.
  name: CandyClub MCP Server
  slug: candyclub-ucp-shopping
modified: '2026-10-06'
name: CandyClub
nav: Providers
network: true
overview: 'CandyClub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Candy, Confectionery, E-Commerce, and Subscription.


  CandyClub''s developer surface includes engineering blog, authentication, and 15 more developer resources.'
random_paper: 29
scopes:
- name: CandyClub Scopes
  scope_count: 4
  slug: candyclub-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 18.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 20.0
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
screenshot: https://apis.io/screenshots/candyclub/candyclub-2026-08-07T162931.png
security:
- kind: authentication
  name: CandyClub Authentication
  slug: candyclub-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: CandyClub Domain Security
  slug: candyclub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: candyclub
tags:
- Company
- Candy
- Confectionery
- E-Commerce
- Subscription
- Retail
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
website: https://candyclub.com
---
