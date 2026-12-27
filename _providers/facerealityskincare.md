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
    agent_skills: documented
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Shopify-hosted commerce surface for the Face Reality Skincare store. Exposes a hosted Storefront MCP server for catalog search, product lookup, and cart building, a UCP merchant profile for agent-driv
  name: Face Reality Skincare Commerce (Shopify Storefront MCP)
  slug: face-reality-skincare-commerce-shopify-storefront-mcp
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://facerealityskincare.com
- group: agent
  href: https://artifacts.apis.io/facerealityskincare/mcp/facerealityskincare-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/facerealityskincare-mcp.yml
- group: agent
  href: https://artifacts.apis.io/facerealityskincare/llms/facerealityskincare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facerealityskincare-llms.txt
- group: agent
  href: https://artifacts.apis.io/facerealityskincare/well-known/facerealityskincare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facerealityskincare-well-known.yml
- group: auth
  href: https://artifacts.apis.io/facerealityskincare/authentication/facerealityskincare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facerealityskincare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/facerealityskincare/scopes/facerealityskincare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/facerealityskincare-scopes.yml
- group: design
  href: https://artifacts.apis.io/facerealityskincare/conformance/facerealityskincare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facerealityskincare-conformance.yml
- group: design
  href: https://artifacts.apis.io/facerealityskincare/conventions/facerealityskincare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/facerealityskincare-conventions.yml
- group: agent
  href: https://artifacts.apis.io/facerealityskincare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/facerealityskincare/security/facerealityskincare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facerealityskincare-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facerealityskincare.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://facerealityskincare.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/facerealityskincare/terms/facerealityskincare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facerealityskincare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facerealityskincare/privacy/facerealityskincare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facerealityskincare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facerealityskincare/eligibility/facerealityskincare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facerealityskincare-eligibility.yml
created: '2026-07-17'
description: 'Face Reality Skincare is a professional acne-treatment skincare brand whose online store, at facerealityskincare.com, is built on Shopify. Beyond the consumer storefront, the store publishes a full agent-commerce surface: a hosted Storefront MCP server (5 shop/cart tools), a Universal Commerce Protocol (UCP) merchant profile, a Shopify Customer Account API exposed via OpenID Connect / OAuth 2.0 discovery, and a published llms.txt / agents.md describing how AI shopping agents may browse, build carts, and hand off to a human-approved checkout. Surfaced as a portfolio company of Norwest Venture Partners and enriched into the API Evangelist network from its live public discovery documents.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/facerealityskincare.png
layout: provider
mcp_servers:
- description: Face Reality Skincare runs on Shopify, which exposes a hosted Storefront MCP server at https://facerealityskincare.com/api/mcp. A live JSON-RPC initialize handshake reports serverInfo name "storefront
  name: Face Reality Skincare MCP Server
  slug: storefront-renderer
modified: '2026-07-19'
name: Face Reality Skincare
nav: Providers
network: true
overview: 'Face Reality Skincare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Beauty, Cosmetics, and E-Commerce.


  Face Reality Skincare''s developer surface includes authentication and 14 more developer resources.'
random_paper: 9
scopes:
- name: Face Reality Skincare Scopes
  scope_count: 4
  slug: facerealityskincare-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 17.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 13.4
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 20.0
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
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
screenshot: https://apis.io/screenshots/facerealityskincare/facerealityskincare-2026-08-07T165212.png
security:
- kind: authentication
  name: Face Reality Skincare Authentication
  slug: facerealityskincare-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Face Reality Skincare Domain Security
  slug: facerealityskincare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Shop the Face Reality Skincare catalog
  slug: facerealityskincare-shop-catalog
  url: https://artifacts.apis.io/facerealityskincare/skills/facerealityskincare-shop-catalog.md
slug: facerealityskincare
tags:
- Company
- Skincare
- Beauty
- Cosmetics
- E-Commerce
- Shopify
- Commerce
- Agentic Commerce
- MCP
website: https://facerealityskincare.com
---
