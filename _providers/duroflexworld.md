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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.duroflexworld.com/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://www.duroflexworld.com/
- group: agent
  href: https://artifacts.apis.io/duroflexworld/mcp/duroflexworld-mcp.yml
  title: Duroflexworld Storefront MCP
  type: MCPServer
  url: mcp/duroflexworld-mcp.yml
- group: agent
  href: https://artifacts.apis.io/duroflexworld/well-known/duroflexworld-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duroflexworld-well-known.yml
- group: auth
  href: https://artifacts.apis.io/duroflexworld/authentication/duroflexworld-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duroflexworld-authentication.yml
- group: auth
  href: https://artifacts.apis.io/duroflexworld/scopes/duroflexworld-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/duroflexworld-scopes.yml
- group: agent
  href: https://artifacts.apis.io/duroflexworld/llms/duroflexworld-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duroflexworld-llms.txt
- group: auth
  href: https://artifacts.apis.io/duroflexworld/security/duroflexworld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duroflexworld-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.duroflexworld.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://www.duroflexworld.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.duroflexworld.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.duroflexworld.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/duroflexworld/terms/duroflexworld-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/duroflexworld-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/duroflexworld/privacy/duroflexworld-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/duroflexworld-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/duroflexworld/eligibility/duroflexworld-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/duroflexworld-eligibility.yml
created: '2026-07-17'
description: 'Duroflex (duroflexworld.com) is one of India''s most trusted sleep-solutions brands, selling mattresses, sofas, recliners, beds, pillows and mattress protectors direct-to-consumer with up to a 10-year warranty, free shipping and EMI options. The online store runs on Shopify and exposes real agent-facing commerce surfaces discovered by the API Evangelist enrichment pipeline: a hosted Storefront MCP server at /api/mcp (catalog search, cart, product details, and shop policy/FAQ tools that conform to the UCP catalog capability) and a Shopify Customer Account API secured with OAuth 2.0 / OpenID Connect, advertising an agent-oriented customer-account-mcp-api scope. Surfaced originally as a Norwest Venture Partners portfolio lead, the profile is now enriched with its MCP, well-known OIDC discovery, authentication, scopes and domain-security artifacts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duroflexworld.png
layout: provider
mcp_servers:
- description: Shopify Storefront MCP server for the Duroflex (duroflexworld.com) online store. Exposes catalog search, cart management, product lookup, and shop policy/FAQ retrieval to AI agents. Hosted and operate
  name: Duroflexworld Storefront MCP
  slug: duroflexworld-storefront
modified: '2026-10-06'
name: Duroflexworld
nav: Providers
network: true
overview: 'Duroflexworld is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Sleep, and Mattresses.


  Duroflexworld''s developer surface includes authentication, engineering blog, support, and 12 more developer resources.'
random_paper: 25
scopes:
- name: Duroflexworld Scopes
  scope_count: 4
  slug: duroflexworld-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 16.5
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/duroflexworld/duroflexworld-2026-08-07T164615.png
security:
- kind: authentication
  name: Duroflexworld Authentication
  slug: duroflexworld-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Duroflexworld Domain Security
  slug: duroflexworld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: duroflexworld
tags:
- Company
- E-Commerce
- Retail
- Sleep
- Mattresses
- Furniture
- Shopify
- MCP
- Consumer Goods
- India
website: https://www.duroflexworld.com/
---
