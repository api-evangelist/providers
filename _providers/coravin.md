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
  url: https://www.coravin.com/blogs/community.atom
- group: auth
  href: https://artifacts.apis.io/coravin/security/coravin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coravin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coravin.com/
- group: operate
  title: ''
  type: Support
  url: https://www.coravin.com/pages/support-product
- group: company
  title: ''
  type: Blog
  url: https://www.coravin.com/blogs/community
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coravin.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coravin.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/coravin/llms/coravin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coravin-llms.txt
- group: agent
  href: https://artifacts.apis.io/coravin/well-known/coravin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coravin-well-known.yml
- group: agent
  href: https://artifacts.apis.io/coravin/mcp/coravin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coravin-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coravin/authentication/coravin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coravin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coravin/scopes/coravin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coravin-scopes.yml
- group: design
  href: https://artifacts.apis.io/coravin/conformance/coravin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coravin-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/coravin/terms/coravin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coravin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coravin/privacy/coravin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coravin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coravin/eligibility/coravin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coravin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coravin/ai-preferences/coravin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coravin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coravin/data-license/coravin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coravin-data-license.yml
created: '2026-07-17'
description: Coravin is a consumer beverage-technology company best known for its wine preservation systems, which use a thin needle and inert argon gas to pour wine by the glass without pulling the cork, leaving the remaining wine unoxidized for weeks or months. Its product line spans the Timeless, Pivot, and Sparkling systems plus Pure argon capsules, sold direct-to-consumer and through retail and trade channels. Coravin does not operate a standalone public developer API; its direct storefront runs on Shopify, which exposes a real agent-native commerce surface — a Universal Commerce Protocol (UCP) merchant profile, a hosted shopping MCP endpoint, and OIDC / OAuth 2.0 authorization-server metadata for Shopify Customer Accounts. Backed by Battery Ventures.
image: https://www.coravin.com/cdn/shop/files/hero-sg-black.png?v=1746714317
layout: provider
mcp_servers:
- description: Remote MCP server at www.coravin.com over HTTP.
  name: Coravin MCP Server
  slug: coravin-ucp-shopping
modified: '2026-10-06'
name: Coravin
nav: Providers
network: true
overview: 'Coravin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wine, Beverages, Consumer Products, and E-Commerce.


  Coravin''s developer surface includes support, engineering blog, authentication, and 15 more developer resources.'
random_paper: 34
scopes:
- name: Coravin Scopes
  scope_count: 4
  slug: coravin-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 18.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 20.4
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
screenshot: https://apis.io/screenshots/coravin/coravin-2026-08-07T163813.png
security:
- kind: authentication
  name: Coravin Authentication
  slug: coravin-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Coravin Domain Security
  slug: coravin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coravin
tags:
- Company
- Wine
- Beverages
- Consumer Products
- E-Commerce
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- Wine Preservation
website: https://www.coravin.com/
---
