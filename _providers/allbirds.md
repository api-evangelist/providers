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
- description: Allbirds's agent-facing commerce API, implemented via the Shopify Universal Commerce Protocol (UCP) over MCP. Agents can search the catalog, manage a cart, read store policies/FAQs, and drive a buyer-
  name: Allbirds Storefront Commerce (UCP / MCP)
  slug: allbirds-storefront-commerce-ucp-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.allbirds.com
- group: agent
  href: https://artifacts.apis.io/allbirds/mcp/allbirds-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/allbirds-mcp.yml
- group: agent
  href: https://artifacts.apis.io/allbirds/llms/allbirds-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allbirds-llms.txt
- group: agent
  href: https://artifacts.apis.io/allbirds/well-known/allbirds-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allbirds-well-known.yml
- group: auth
  href: https://artifacts.apis.io/allbirds/authentication/allbirds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allbirds-authentication.yml
- group: auth
  href: https://artifacts.apis.io/allbirds/scopes/allbirds-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allbirds-scopes.yml
- group: design
  href: https://artifacts.apis.io/allbirds/conformance/allbirds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allbirds-conformance.yml
- group: auth
  href: https://artifacts.apis.io/allbirds/security/allbirds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allbirds-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allbirds.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allbirds.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.allbirds.com/pages/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.allbirds.com/blogs/news
- group: commercial
  href: https://artifacts.apis.io/allbirds/terms/allbirds-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allbirds-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allbirds/privacy/allbirds-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allbirds-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allbirds/eligibility/allbirds-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allbirds-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/allbirds/ai-preferences/allbirds-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allbirds-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/allbirds/data-license/allbirds-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allbirds-data-license.yml
created: '2026-07-17'
description: 'Allbirds is a sustainability-focused footwear and apparel brand known for its wool and tree-fiber shoes, selling direct-to-consumer through its Shopify-powered online store at allbirds.com. It was surfaced as a portfolio company of Addition and added to the API Evangelist network. While Allbirds publishes no traditional developer program, its storefront exposes a real agent-commerce surface: a live Shopify Universal Commerce Protocol (UCP) MCP server for catalog search, cart, and checkout; OpenID Connect / OAuth 2.0 Customer Accounts authentication; and an /llms.txt agent-instructions document. This profile captures that agent-native commerce and authentication surface.'
image: https://www.allbirds.com/cdn/shop/files/Allbirds_Logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.allbirds.com over HTTP; 5 tools listed.
  name: Allbirds MCP Server
  slug: allbirds
modified: '2026-07-17'
name: Allbirds
nav: Providers
network: true
overview: 'Allbirds is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Footwear.


  Allbirds'' developer surface includes authentication, support, engineering blog, and 14 more developer resources.'
random_paper: 5
scopes:
- name: Allbirds Scopes
  scope_count: 4
  slug: allbirds-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 19.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.05
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.0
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
screenshot: https://apis.io/screenshots/allbirds/allbirds-2026-08-07T161217.png
security:
- kind: authentication
  name: Allbirds Authentication
  slug: allbirds-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Allbirds Domain Security
  slug: allbirds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allbirds
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Footwear
- Apparel
- Sustainability
- Direct to Consumer
- Agentic Commerce
- Shopify
- Fashion
website: https://www.allbirds.com
---
