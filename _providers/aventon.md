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
- description: The agent-driven commerce surface exposed on the aventon.com Shopify storefront via the Universal Commerce Protocol (ucp.dev). An MCP endpoint offers catalog search, cart, checkout, discount, fulfillm
  name: Aventon Agent Commerce (UCP / MCP)
  slug: aventon-agent-commerce-ucp-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.aventon.com/blogs/aventon_bikes
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aventon.com/blogs/aventon_bikes.atom
- group: company
  title: ''
  type: Website
  url: https://aventon.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aventon.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aventon.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/aventon/mcp/aventon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aventon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aventon/llms/aventon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aventon-llms.txt
- group: agent
  href: https://artifacts.apis.io/aventon/well-known/aventon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aventon-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aventon/authentication/aventon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aventon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aventon/scopes/aventon-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aventon-scopes.yml
- group: design
  href: https://artifacts.apis.io/aventon/conformance/aventon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aventon-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aventon/security/aventon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aventon-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aventon/terms/aventon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aventon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aventon/privacy/aventon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aventon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aventon/eligibility/aventon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aventon-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aventon/data-license/aventon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aventon-data-license.yml
created: '2026-07-17'
description: 'Aventon is a consumer electric bicycle (e-bike) manufacturer headquartered in Brea, California. Founded in 2012 and originally known for fixed-gear and track bikes, the company pivoted to electric bikes and is now one of the larger direct-to-consumer e-bike brands in the United States, with a lineup that spans commuter, fat-tire, lightweight, folding, cargo, and mountain e-bikes sold online and through a dealer network. Aventon operates no traditional public developer API of its own, but its Shopify-powered storefront at aventon.com natively exposes agent-facing commerce surfaces: a published /llms.txt, Shopify Customer Account OpenID Connect discovery, and a live Universal Commerce Protocol (UCP) MCP endpoint for agent-driven catalog search, cart, and checkout.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aventon.png
layout: provider
mcp_servers:
- description: Remote MCP server at aventonbikes.myshopify.com over HTTP; 5 tools listed.
  name: Aventon MCP Server
  slug: aventon-ucp-shopping
modified: '2026-10-06'
name: Aventon
nav: Providers
network: true
overview: 'Aventon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Electric Bikes, E-Commerce, and Retail.


  Aventon''s developer surface includes engineering blog, authentication, and 14 more developer resources.'
random_paper: 3
scopes:
- name: Aventon Scopes
  scope_count: 4
  slug: aventon-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 18.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.7
  provenance:
    conformance: first-party
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/aventon/aventon-2026-08-07T162023.png
security:
- kind: authentication
  name: Aventon Authentication
  slug: aventon-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Aventon Domain Security
  slug: aventon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aventon
tags:
- Company
- Consumer
- Electric Bikes
- E-Commerce
- Retail
- Agentic Commerce
- Shopify
- Universal Commerce Protocol
website: https://aventon.com
---
