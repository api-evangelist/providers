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
- description: Shopify-native Universal Commerce Protocol surface for the Shoptiques storefront — agent-driven catalog search, cart, checkout and fulfillment over a published MCP endpoint, with buyer-approved paymen
  name: Shoptiques Agentic Commerce (UCP)
  slug: shoptiques-agentic-commerce-ucp
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/shoptiques/security/shoptiques-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shoptiques-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shoptiques.com
- group: agent
  href: https://artifacts.apis.io/shoptiques/llms/shoptiques-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shoptiques-llms.txt
- group: agent
  href: https://artifacts.apis.io/shoptiques/well-known/shoptiques-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shoptiques-well-known.yml
- group: agent
  href: https://artifacts.apis.io/shoptiques/mcp/shoptiques-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shoptiques-mcp.yml
- group: auth
  href: https://artifacts.apis.io/shoptiques/authentication/shoptiques-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shoptiques-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shoptiques/scopes/shoptiques-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shoptiques-scopes.yml
- group: design
  href: https://artifacts.apis.io/shoptiques/conformance/shoptiques-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shoptiques-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shoptiques/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shoptiques.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shoptiques.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/shoptiques/terms/shoptiques-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shoptiques-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shoptiques/privacy/shoptiques-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shoptiques-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shoptiques/eligibility/shoptiques-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shoptiques-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shoptiques/ai-preferences/shoptiques-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shoptiques-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shoptiques/data-license/shoptiques-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shoptiques-data-license.yml
created: '2026-07-17'
description: 'Shoptiques is an online marketplace that brings thousands of independently owned local boutiques online, letting shoppers discover unique, one-of-a-kind fashion and home decor from over 5,000 stores. Founded in 2012 by Olga Vidisheva, the business rebranded its merchant/POS arm as Material in 2023 while continuing to operate the Shoptiques consumer marketplace. The storefront at shoptiques.com now runs on Shopify and exposes a modern agent-facing commerce surface: a published llms.txt / agents.md, Shopify Customer Account OpenID Connect + OAuth 2.0 authentication, and a Universal Commerce Protocol (UCP) MCP endpoint for buyer-approved, agent-driven shopping and checkout.'
image: https://shoptiques.com/cdn/shop/files/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at shoptiques.com over HTTP; 5 tools listed.
  name: Shoptiques MCP Server
  slug: shoptiques-ucp
modified: '2026-07-21'
name: Shoptiques
nav: Providers
network: true
overview: 'Shoptiques is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Marketplace, and Boutiques.


  Shoptiques'' developer surface includes authentication and 15 more developer resources.'
random_paper: 29
scopes:
- name: Shoptiques Scopes
  scope_count: 4
  slug: shoptiques-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    base: 17.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.34
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 13.4
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 20.3
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shoptiques/shoptiques-2026-09-02T155306.png
security:
- kind: authentication
  name: Shoptiques Authentication
  slug: shoptiques-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Shoptiques Domain Security
  slug: shoptiques-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Shop and check out on Shoptiques (buyer-approved)
  slug: shoptiques-agentic-checkout
  url: https://artifacts.apis.io/shoptiques/skills/shoptiques-agentic-checkout.md
slug: shoptiques
tags:
- Company
- E-Commerce
- Retail
- Marketplace
- Boutiques
- Fashion
- Agentic Commerce
- Shopify
- MCP
- Universal Commerce Protocol
website: https://shoptiques.com
---
