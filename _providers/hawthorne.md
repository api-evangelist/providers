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
- description: Agent-facing Universal Commerce Protocol (UCP) shopping surface for the Hawthorne Shopify store — catalog search/lookup, cart, checkout, fulfillment, discount and order capabilities over an MCP endpoi
  name: Hawthorne UCP Commerce (Shopify)
  slug: hawthorne-ucp-commerce-shopify
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://hawthorne.co/
- group: agent
  href: https://artifacts.apis.io/hawthorne/well-known/hawthorne-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hawthorne-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hawthorne/llms/hawthorne-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hawthorne-llms.txt
- group: agent
  href: https://artifacts.apis.io/hawthorne/mcp/hawthorne-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hawthorne-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hawthorne/authentication/hawthorne-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hawthorne-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hawthorne/scopes/hawthorne-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hawthorne-scopes.yml
- group: design
  href: https://artifacts.apis.io/hawthorne/conventions/hawthorne-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hawthorne-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hawthorne/security/hawthorne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hawthorne-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hawthorne.co/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hawthorne.co/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/hawthorne/terms/hawthorne-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hawthorne-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hawthorne/privacy/hawthorne-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hawthorne-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hawthorne/eligibility/hawthorne-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hawthorne-eligibility.yml
created: '2026-07-17'
description: 'Hawthorne is an internet-first men''s personal care and grooming brand founded in 2016 in New York City (a Techstars alum, later Series B). It sells personalized, long-lasting fragrance and grooming products — cologne, deodorant, body wash, face and hair care — tuned to a customer''s body chemistry and lifestyle through an onboarding quiz and a smart-subscription model built around its "Surround Scent" technology. The direct-to-consumer storefront at hawthorne.co runs on Shopify and exposes a modern agent-commerce surface: a published /llms.txt and /agents.md, Shopify Customer Account OpenID Connect discovery, and a live Universal Commerce Protocol (UCP) MCP endpoint so AI shopping agents can search the catalog, build a cart, and complete a buyer-approved checkout.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hawthorne.png
layout: provider
mcp_servers:
- description: Remote MCP server at hawthorne-lab.myshopify.com over HTTP; 5 tools listed.
  name: Hawthorne MCP Server
  slug: hawthorne-ucp-shopping
modified: '2026-07-19'
name: Hawthorne
nav: Providers
network: true
overview: 'Hawthorne is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Consumer Goods, and Personal Care.


  Hawthorne''s developer surface includes authentication and 12 more developer resources.'
random_paper: 16
scopes:
- name: Hawthorne Scopes
  scope_count: 4
  slug: hawthorne-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hawthorne/hawthorne-2026-08-07T170020.png
security:
- kind: authentication
  name: Hawthorne Authentication
  slug: hawthorne-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Hawthorne Domain Security
  slug: hawthorne-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hawthorne
tags:
- Company
- E-Commerce
- Retail
- Consumer Goods
- Personal Care
- Grooming
- Agentic Commerce
- Shopify
website: https://hawthorne.co/
---
