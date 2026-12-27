---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 22.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.blume.com/blogs/blume-university.atom
- group: company
  title: ''
  type: Website
  url: https://blume.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.blume.com/agents.md
- group: company
  title: ''
  type: Blog
  url: https://www.blume.com/blogs/blume-university
- group: operate
  title: ''
  type: Support
  url: https://www.blume.com/pages/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.blume.com/account/register
- group: start
  title: ''
  type: Login
  url: https://www.blume.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blume.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blume.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/blume/mcp/blume-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blume-mcp.yml
- group: agent
  href: https://artifacts.apis.io/blume/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/blume/well-known/blume-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blume-well-known.yml
- group: auth
  href: https://artifacts.apis.io/blume/authentication/blume-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blume-authentication.yml
- group: design
  href: https://artifacts.apis.io/blume/conformance/blume-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blume-conformance.yml
- group: auth
  href: https://artifacts.apis.io/blume/security/blume-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blume-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/blume/terms/blume-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blume-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blume/privacy/blume-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blume-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blume/eligibility/blume-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blume-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blume/ai-preferences/blume-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blume-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blume/data-license/blume-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blume-data-license.yml
created: '2026-07-17'
description: 'Blume is a women-owned self-care and skincare brand (blume.com) selling cleansers, serums, oils, gel creams, and sunscreen for acne, dark spots, and sensitive skin, marketed as vegan, certified clean, climate neutral, and plastic neutral. Its direct-to-consumer storefront runs on Shopify and exposes a genuine agent-native commerce surface: a canonical /agents.md, a Universal Commerce Protocol (UCP 2026-04-08) merchant profile at /.well-known/ucp, a live Model Context Protocol endpoint for agent-driven shopping (search, cart, checkout, fulfillment), and Shopify Customer Account OAuth2/OpenID Connect authentication. Surfaced from the 500 Global and Felicis portfolios and enriched by the API Evangelist pipeline from live discovery documents.'
image: https://www.blume.com/cdn/shop/files/Screenshot_2026-06-01_at_11.33.49_AM_1.png?v=1782260453
layout: provider
mcp_servers:
- description: Remote MCP server at www.blume.com over HTTP; 5 tools listed.
  name: Blume MCP Server
  slug: blume-ucp-shopping
modified: '2026-10-06'
name: Blume
nav: Providers
network: true
overview: 'Blume is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Beauty, Self-Care, and E-Commerce.


  Blume''s developer surface includes documentation, engineering blog, support, signup flow, authentication, and 15 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 23.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.38
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 34.9
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 24.4
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blume/blume-2026-08-07T162657.png
security:
- kind: authentication
  name: Blume Authentication
  slug: blume-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Blume Domain Security
  slug: blume-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blume
tags:
- Company
- Skincare
- Beauty
- Self-Care
- E-Commerce
- Consumer
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
website: https://blume.com
---
