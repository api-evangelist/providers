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
- description: Agent-driven commerce over the Universal Commerce Protocol (UCP) served by the crowdmade.com Shopify storefront, plus read-only catalog JSON endpoints and Shopify Customer Accounts OpenID Connect auth
  name: CrowdMade Agent Commerce (UCP)
  slug: crowdmade-agent-commerce-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://crowdmade.com
- group: docs
  title: ''
  type: Documentation
  url: https://crowdmade.com/agents.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crowdmade.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crowdmade.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/crowdmade/mcp/crowdmade-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crowdmade-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crowdmade/well-known/crowdmade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crowdmade-well-known.yml
- group: agent
  href: https://artifacts.apis.io/crowdmade/llms/crowdmade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crowdmade-llms.txt
- group: auth
  href: https://artifacts.apis.io/crowdmade/authentication/crowdmade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crowdmade-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crowdmade/scopes/crowdmade-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/crowdmade-scopes.yml
- group: design
  href: https://artifacts.apis.io/crowdmade/conventions/crowdmade-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crowdmade-conventions.yml
- group: auth
  href: https://artifacts.apis.io/crowdmade/security/crowdmade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowdmade-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/crowdmade/terms/crowdmade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crowdmade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crowdmade/privacy/crowdmade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crowdmade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crowdmade/eligibility/crowdmade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crowdmade-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crowdmade/ai-preferences/crowdmade-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crowdmade-ai-preferences.yml
created: '2026-07-17'
description: 'CrowdMade partners with online creators from YouTube, Instagram, Snapchat and beyond to design, produce, warehouse, and ship official merchandise their fans are proud to wear. The public storefront at crowdmade.com runs on Shopify and, as of 2026, exposes a machine- and agent-facing commerce surface: a published Universal Commerce Protocol (UCP) MCP shopping endpoint, Shopify Customer Accounts OpenID Connect / OAuth discovery documents, an llms.txt, and an agents.md describing how AI shopping agents can search the catalog, build a cart, and complete a buyer-approved checkout. It was surfaced as a portfolio company of 500 Global and profiled into the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crowdmade.png
layout: provider
mcp_servers:
- description: Remote MCP server at crowdmade.com over HTTP; 5 tools listed.
  name: CrowdMade MCP Server
  slug: crowdmade-ucp-shopping
modified: '2026-07-18'
name: CrowdMade
nav: Providers
network: true
overview: 'CrowdMade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Merchandise, and Creator Economy.


  CrowdMade''s developer surface includes documentation, authentication, and 13 more developer resources.'
random_paper: 30
scopes:
- name: CrowdMade Scopes
  scope_count: 4
  slug: crowdmade-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 17.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.04
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/crowdmade/crowdmade-2026-08-07T163922.png
security:
- kind: authentication
  name: CrowdMade Authentication
  slug: crowdmade-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: CrowdMade Domain Security
  slug: crowdmade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crowdmade
tags:
- Company
- Commerce
- E-Commerce
- Merchandise
- Creator Economy
- Shopify
- Agentic Commerce
- MCP
- Universal Commerce Protocol
website: https://crowdmade.com
---
