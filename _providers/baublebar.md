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
  type: Website
  url: https://www.baublebar.com
- group: agent
  href: https://artifacts.apis.io/baublebar/mcp/baublebar-mcp.yml
  title: BaubleBar Storefront MCP
  type: MCPServer
  url: mcp/baublebar-mcp.yml
- group: agent
  href: https://artifacts.apis.io/baublebar/well-known/baublebar-well-known.yml
  title: BaubleBar well-known discovery
  type: WellKnown
  url: well-known/baublebar-well-known.yml
- group: auth
  href: https://artifacts.apis.io/baublebar/authentication/baublebar-authentication.yml
  title: BaubleBar authentication profile
  type: Authentication
  url: authentication/baublebar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/baublebar/scopes/baublebar-scopes.yml
  title: BaubleBar OAuth scopes
  type: OAuthScopes
  url: scopes/baublebar-scopes.yml
- group: design
  href: https://artifacts.apis.io/baublebar/conformance/baublebar-conformance.yml
  title: BaubleBar standards conformance
  type: Conformance
  url: conformance/baublebar-conformance.yml
- group: auth
  href: https://artifacts.apis.io/baublebar/security/baublebar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baublebar-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.baublebar.com/pages/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.baublebar.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.baublebar.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baublebar.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/baublebar/terms/baublebar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baublebar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baublebar/privacy/baublebar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baublebar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baublebar/eligibility/baublebar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baublebar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/baublebar/ai-preferences/baublebar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/baublebar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/baublebar/data-license/baublebar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baublebar-data-license.yml
created: '2026-07-17'
description: 'BaubleBar is a direct-to-consumer fashion jewelry and accessories brand founded in 2011 and headquartered in New York City, selling affordable, trend-driven earrings, necklaces, bracelets, rings, hair accessories, personalized "Design Your Own" pieces, and home and gift items through its own e-commerce storefront and wholesale partners. The baublebar.com storefront runs on Shopify: it exposes a live Shopify Storefront MCP server for agent-driven catalog search and cart operations, and authenticates shoppers through Shopify''s Customer Account API using OpenID Connect / OAuth 2.0 with PKCE. BaubleBar is backed by Accel and was added to the API Evangelist network from that portfolio.'
image: https://www.baublebar.com/cdn/shop/files/BB_Logo_stacked.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.baublebar.com over HTTP; 5 tools listed.
  name: BaubleBar Storefront MCP
  slug: baublebar
modified: '2026-07-18'
name: BaubleBar
nav: Providers
network: true
overview: 'BaubleBar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Jewelry.


  BaubleBar''s developer surface includes authentication, support, signup flow, and 13 more developer resources.'
random_paper: 8
scopes:
- name: BaubleBar Scopes
  scope_count: 4
  slug: baublebar-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 19.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.89
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.9
  provenance:
    conformance: first-party
    mcp: first-party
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
screenshot: https://apis.io/screenshots/baublebar/baublebar-2026-08-07T162219.png
security:
- kind: authentication
  name: BaubleBar Authentication
  slug: baublebar-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: BaubleBar Domain Security
  slug: baublebar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baublebar
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Jewelry
- Accessories
- Fashion
- Shopify
- MCP
website: https://www.baublebar.com
---
