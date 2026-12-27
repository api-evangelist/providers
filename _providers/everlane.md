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
- description: 'Agent-facing commerce surface for the Everlane storefront, hosted on Shopify: a Model Context Protocol (MCP) server for catalog search, cart, product details, and store-policy lookup, plus a Universal'
  name: Everlane Storefront (Shopify MCP / UCP)
  slug: everlane-storefront-shopify-mcp-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://everlane.com
- group: operate
  title: ''
  type: Support
  url: https://support.everlane.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.everlane.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.everlane.com/policies/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://account.everlane.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Everlane
- group: agent
  href: https://artifacts.apis.io/everlane/mcp/everlane-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/everlane-mcp.yml
- group: agent
  href: https://artifacts.apis.io/everlane/well-known/everlane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everlane-well-known.yml
- group: agent
  href: https://artifacts.apis.io/everlane/llms/everlane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everlane-llms.txt
- group: auth
  href: https://artifacts.apis.io/everlane/authentication/everlane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everlane-authentication.yml
- group: auth
  href: https://artifacts.apis.io/everlane/scopes/everlane-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/everlane-scopes.yml
- group: design
  href: https://artifacts.apis.io/everlane/conventions/everlane-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everlane-conventions.yml
- group: auth
  href: https://artifacts.apis.io/everlane/security/everlane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everlane-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/everlane/terms/everlane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everlane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everlane/privacy/everlane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everlane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everlane/eligibility/everlane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everlane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everlane/ai-preferences/everlane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everlane-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/everlane/data-license/everlane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everlane-data-license.yml
created: '2026-07-17'
description: 'Everlane is a San Francisco-based direct-to-consumer apparel and footwear brand known for its "Radical Transparency" model — publishing factory sourcing, true costs, and markups on everyday wardrobe essentials. As an API Evangelist network entry, Everlane has no bespoke public developer program; its online store runs on Shopify and exposes an agent-facing commerce surface: a live Storefront MCP server at everlane.com/api/mcp (product search, cart, product details, and policy/FAQ lookup), a Universal Commerce Protocol (UCP) profile at /.well-known/ucp, a published /llms.txt of agent instructions, and Shopify Customer Account OIDC/OAuth2 authentication. Surfaced as a Slow Ventures portfolio company and enriched from its public agent, well-known, and authentication surfaces.'
image: https://www.everlane.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at everlane.com over HTTP; 5 tools listed.
  name: everlane MCP Server
  slug: everlane-storefront
modified: '2026-07-19'
name: everlane
nav: Providers
network: true
overview: 'everlane is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Apparel, and Fashion.


  everlane''s developer surface includes support, signup flow, authentication, and 15 more developer resources.'
random_paper: 10
scopes:
- name: everlane Scopes
  scope_count: 4
  slug: everlane-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.48
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.5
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
screenshot: https://apis.io/screenshots/everlane/everlane-2026-08-07T165037.png
security:
- kind: authentication
  name: everlane Authentication
  slug: everlane-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: everlane Domain Security
  slug: everlane-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: everlane
tags:
- Company
- Retail
- E-Commerce
- Apparel
- Fashion
- Direct to Consumer
- Shopify
- Agentic Commerce
website: https://everlane.com
---
