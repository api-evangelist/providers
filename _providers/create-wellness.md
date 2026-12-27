---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Universal Commerce Protocol endpoint served from the Create Wellness storefront, exposed over the Model Context Protocol. Thirteen tools cover catalog search and lookup, cart create/read/update/ca
  name: Create Wellness UCP Commerce MCP
  slug: create-wellness-ucp-commerce-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/create-wellness/security/create-wellness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/create-wellness-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trycreate.co
- group: docs
  title: ''
  type: Documentation
  url: https://trycreate.co/agents.md
- group: agent
  href: https://artifacts.apis.io/create-wellness/llms/create-wellness-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/create-wellness-llms.txt
- group: agent
  href: https://artifacts.apis.io/create-wellness/mcp/create-wellness-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/create-wellness-mcp.yml
- group: agent
  href: https://artifacts.apis.io/create-wellness/well-known/create-wellness-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/create-wellness-well-known.yml
- group: auth
  href: https://artifacts.apis.io/create-wellness/authentication/create-wellness-authentication.yml
  title: ''
  type: Authentication
  url: authentication/create-wellness-authentication.yml
- group: auth
  href: https://artifacts.apis.io/create-wellness/scopes/create-wellness-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/create-wellness-scopes.yml
- group: design
  href: https://artifacts.apis.io/create-wellness/conventions/create-wellness-conventions.yml
  title: ''
  type: Conventions
  url: conventions/create-wellness-conventions.yml
- group: design
  href: https://artifacts.apis.io/create-wellness/conventions/create-wellness-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/create-wellness-conventions.yml
- group: operate
  href: https://artifacts.apis.io/create-wellness/rate-limits/create-wellness-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/create-wellness-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/create-wellness/plans/create-wellness-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/create-wellness-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/create-wellness/conformance/create-wellness-conformance.yml
  title: ''
  type: Conformance
  url: conformance/create-wellness-conformance.yml
- group: agent
  href: https://artifacts.apis.io/create-wellness/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://trycreate.co/pages/faq
- group: company
  title: ''
  type: BlogRSS
  url: https://trycreate.co/blogs/news.atom
- group: start
  title: ''
  type: Login
  url: https://trycreate.co/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trycreate.co/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trycreate.co/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/create-wellness/terms/create-wellness-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/create-wellness-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/create-wellness/privacy/create-wellness-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/create-wellness-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/create-wellness/eligibility/create-wellness-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/create-wellness-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/create-wellness/ai-preferences/create-wellness-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/create-wellness-ai-preferences.yml
created: '2026-08-11'
description: 'Create Wellness is a New York based direct-to-consumer supplement brand, founded in 2022, that makes creatine monohydrate gummies and drink mixes — NSF Certified for Sport, vegan, gluten-free and non-GMO — sold through its own Shopify storefront at trycreate.co and through Amazon, Target, Walmart, GNC and The Vitamin Shoppe. It is not a software company and publishes no developer programme, but its storefront serves a live, anonymous agent-commerce surface: a Universal Commerce Protocol endpoint exposed over the Model Context Protocol at /api/ucp/mcp with thirteen catalog, cart, checkout and order tools, advertised from the store''s own robots.txt, llms.txt and agents.md, and governed by a stated human-approval-before-payment rule.'
image: https://cdn.shopify.com/s/files/1/0611/9204/4732/files/Create_Wellness_Logo.png?v=1733357143
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP; 13 tools listed.
  name: Create Wellness UCP Commerce MCP
  slug: create-wellness-ucp-commerce-mcp
modified: '2026-08-11'
name: Create Wellness
nav: Providers
network: true
overview: 'Create Wellness is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health and Wellness, Supplements, Consumer Products, and E-Commerce.


  Create Wellness'' developer surface includes documentation, authentication, support, and 20 more developer resources.'
plans:
- name: Create Wellness Plans Pricing
  plan_count: 0
  slug: create-wellness-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Create Wellness Rate Limits
  slug: create-wellness-rate-limits
scopes:
- name: Create Wellness Scopes
  scope_count: 4
  slug: create-wellness-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    base: 22.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.3
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 24.7
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/create-wellness/create-wellness-2026-09-02T145207.png
security:
- kind: authentication
  name: Create Wellness Authentication
  slug: create-wellness-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Create Wellness Domain Security
  slug: create-wellness-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-wellness-agentic-purchase
  slug: create-wellness-agentic-purchase
  url: https://artifacts.apis.io/create-wellness/skills/create-wellness-agentic-purchase.md
slug: create-wellness
tags:
- Company
- Health and Wellness
- Supplements
- Consumer Products
- E-Commerce
- Direct to Consumer
- Agentic Commerce
- MCP
- Shopify
- Nutrition
website: https://trycreate.co
---
