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
  - rate-limits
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce surface of the 4th & Heart online store, implemented by Shopify's native Universal Commerce Protocol support on the merchant's own domain. A remote MCP server at https://four
  name: 4th & Heart Agentic Commerce (UCP / MCP)
  slug: 4th-heart-commerce
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://fourthandheart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fourthandheart.com/agents.md
- group: agent
  href: https://artifacts.apis.io/4th-heart/llms/4th-heart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/4th-heart-llms.txt
- group: agent
  href: https://artifacts.apis.io/4th-heart/well-known/4th-heart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/4th-heart-well-known.yml
- group: agent
  href: https://artifacts.apis.io/4th-heart/mcp/4th-heart-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/4th-heart-mcp.yml
- group: design
  href: https://artifacts.apis.io/4th-heart/conformance/4th-heart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/4th-heart-conformance.yml
- group: design
  href: https://artifacts.apis.io/4th-heart/lifecycle/4th-heart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/4th-heart-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/4th-heart/security/4th-heart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4th-heart-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/4th-heart/plans/4th-heart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/4th-heart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/4th-heart/rate-limits/4th-heart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/4th-heart-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/4th-heart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Blog
  url: https://fourthandheart.com/blogs/recipes
- group: operate
  title: ''
  type: Support
  url: https://fourthandheart.com/pages/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://fourthandheart.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fourthandheart.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fourthandheart.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/4th-heart/terms/4th-heart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/4th-heart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/4th-heart/privacy/4th-heart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/4th-heart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/4th-heart/eligibility/4th-heart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/4th-heart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/4th-heart/ai-preferences/4th-heart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/4th-heart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/4th-heart/data-license/4th-heart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/4th-heart-data-license.yml
created: '2026-09-05'
description: '4th & Heart is a California-based consumer packaged goods company that makes grass-fed, pasture-raised ghee (clarified butter) and ghee-based spreads, sold direct-to-consumer from its own Shopify storefront at fourthandheart.com and through national grocery retail. It is not a software vendor and publishes no developer program, but the storefront exposes a real, unauthenticated agent-commerce surface: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a live Model Context Protocol server at /api/ucp/mcp serving 13 catalog, cart, checkout and order tools with full JSON Schema, an /llms.txt and /agents.md agent instruction document, and Shopify customer-account OAuth 2.0 / OpenID Connect discovery metadata on its own domain.'
image: https://fourthandheart.com/cdn/shop/files/4thandHeartGhee.png?v=1730292913
layout: provider
mcp_servers:
- description: Remote MCP server at fourthandheart.com over HTTP; 13 tools listed.
  name: 4th & Heart MCP Server
  slug: universal-commerce
modified: '2026-09-05'
name: 4th & Heart
nav: Providers
network: true
overview: '4th & Heart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Packaged Goods, Retail, and E-Commerce.


  4th & Heart''s developer surface includes documentation, engineering blog, support, signup flow, and 17 more developer resources.'
plans:
- name: 4th & Heart Plans Pricing
  plan_count: 0
  slug: 4th-heart-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: 4th & Heart Rate Limits
  slug: 4th-heart-rate-limits
scopes:
- name: 4th & Heart Scopes
  scope_count: 4
  slug: 4th-heart-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 24.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.4
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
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
screenshot: https://apis.io/screenshots/4th-heart/4th-heart-2026-10-11T092129.png
security:
- kind: authentication
  name: 4th & Heart Authentication
  slug: 4th-heart-authentication
  summary_line: none/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: 4th & Heart Domain Security
  slug: 4th-heart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Buy from the 4th & Heart store as an agent
  slug: 4th-heart-agent-purchase
  url: https://artifacts.apis.io/4th-heart/skills/4th-heart-agent-purchase.md
slug: 4th-heart
tags:
- Company
- Food and Beverage
- Consumer Packaged Goods
- Retail
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- Direct to Consumer
website: https://fourthandheart.com/
---
