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
    agentic_access: true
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Chill Agentic Access
  operation_count: 0
  slug: chill-agentic-access
  summary_line: 0 operations
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://chill.com/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://chill.com
- group: docs
  title: ''
  type: Documentation
  url: https://chill.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/chill/llms/chill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chill-llms.txt
- group: agent
  href: https://artifacts.apis.io/chill/well-known/chill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chill-well-known.yml
- group: agent
  href: https://artifacts.apis.io/chill/mcp/chill-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chill-mcp.yml
- group: auth
  href: https://artifacts.apis.io/chill/authentication/chill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chill-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chill/scopes/chill-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chill-scopes.yml
- group: design
  href: https://artifacts.apis.io/chill/conformance/chill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chill-conformance.yml
- group: design
  href: https://artifacts.apis.io/chill/conventions/chill-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chill-conventions.yml
- group: agent
  href: https://artifacts.apis.io/chill/agentic-access/chill-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chill-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chill/security/chill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chill-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://chill.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://chill.com/pages/contact
- group: start
  title: ''
  type: Login
  url: https://chill.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chill.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chill.com/policies/privacy-policy
created: '2026-07-17'
description: 'Chill.com is a natural-supplements and wellness marketplace — a Shopify-hosted store selling premium supplements, skincare, functional beverages, and healthy alternatives aimed at helping people relax, unwind, and beat stress. The store is fully agent-native: it publishes an llms.txt agent guide and implements the Universal Commerce Protocol (UCP) over a live MCP endpoint, letting AI shopping agents search the catalog, build carts, and complete buyer-approved checkout. End-user authentication is Shopify Customer Accounts (OAuth 2.0 + OpenID Connect), and read-only catalog browsing requires no auth. Surfaced as a 500 Global portfolio company and enriched from its public agent-commerce surface.'
image: https://chill.com/cdn/shop/files/A_Marketplace_to_Help_You_Beat_Stress_and_Live_Better._Simple.png?v=1750163758
layout: provider
mcp_servers:
- description: Remote MCP server at chill.com over HTTP; 5 tools listed.
  name: Chill MCP Server
  slug: chill-ucp-shopping
modified: '2026-10-06'
name: Chill
nav: Providers
network: true
overview: 'Chill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wellness, Supplements, E-Commerce, and Marketplace.


  Chill''s developer surface includes documentation, authentication, engineering blog, support, and 13 more developer resources.'
random_paper: 4
scopes:
- name: Chill Scopes
  scope_count: 4
  slug: chill-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 19.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.83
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 20.8
  provenance:
    agentic_access: first-party
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chill/chill-2026-08-07T163311.png
security:
- kind: authentication
  name: Chill Authentication
  slug: chill-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Chill Domain Security
  slug: chill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chill
tags:
- Company
- Wellness
- Supplements
- E-Commerce
- Marketplace
- Health
- Agentic Commerce
- Shopify
- Retail
- MCP
website: https://chill.com
---
