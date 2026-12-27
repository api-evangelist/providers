---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    mcp_server: documented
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
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-native commerce surface on the All In Food Shopify storefront: a UCP merchant profile, a hosted MCP endpoint for catalog/cart/checkout, Customer Account OIDC, and a canonical agents.md instructi'
  name: All In Food Agent Commerce (UCP)
  slug: all-in-food-agent-commerce-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://allinfood.com
- group: company
  title: ''
  type: Blog
  url: https://allinfood.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://allinfood.com/pages/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allinfood.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allinfood.com/policies/terms-of-service
- group: auth
  href: https://artifacts.apis.io/all-in/security/all-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/all-in-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/all-in/well-known/all-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/all-in-well-known.yml
- group: agent
  href: https://artifacts.apis.io/all-in/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/all-in/llms/all-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/all-in-llms.txt
- group: commercial
  href: https://artifacts.apis.io/all-in/terms/all-in-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/all-in-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/all-in/privacy/all-in-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/all-in-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/all-in/eligibility/all-in-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/all-in-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/all-in/ai-preferences/all-in-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/all-in-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/all-in/data-license/all-in-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/all-in-data-license.yml
created: '2026-07-17'
description: 'All In Food makes organic, gluten-free nut & seed snack bars on a social-impact model — every bar purchased helps fund local nutritious-food-access initiatives such as food banks, community gardens, and meal programs across the U.S. The company is backed by Obvious Ventures (a reported $4M raise) and sells through Sprouts and Starbucks as well as its own online store. While All In is a consumer-packaged-goods brand rather than a developer platform, its Shopify storefront exposes a genuine agent-native commerce surface: a canonical agents.md document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a live hosted MCP endpoint at /api/ucp/mcp for agent-driven catalog search, cart, checkout and fulfillment, and Shopify Customer Account OpenID Connect for buyer identity. Checkout always requires explicit human buyer approval on payment.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/all-in.png
layout: provider
mcp_servers:
- description: All In Food's Shopify storefront implements the Universal Commerce Protocol (UCP) for agent-driven commerce and exposes a live, hosted MCP endpoint. Agents discover capabilities at /.well-known/ucp, t
  name: All In Food Agent Commerce (UCP)
  slug: all-in-food-agent-commerce-ucp
modified: '2026-07-17'
name: All In
nav: Providers
network: true
overview: 'All In is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Snacks, Nutrition, and Consumer Packaged Goods.


  All In''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 13
scopes:
- name: All In Scopes
  scope_count: 4
  slug: all-in-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 20.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.95
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 25.6
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 21.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/all-in/all-in-2026-08-07T161209.png
security:
- kind: authentication
  name: All In Authentication
  slug: all-in-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: All In Domain Security
  slug: all-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: all-in
tags:
- Company
- Food
- Snacks
- Nutrition
- Consumer Packaged Goods
- Commerce
- Agentic Commerce
- Shopify
- MCP
website: https://allinfood.com
---
