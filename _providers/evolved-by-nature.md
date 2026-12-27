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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The agent-callable commerce surface of the Evolved By Nature direct-to-consumer skincare store. A UCP 2026-04-08 MCP endpoint exposes 13 catalog, cart, checkout and order tools; a second Shopify store
  name: Evolved By Nature Skincare Store — Agentic Commerce API
  slug: evolved-by-nature-skincare-commerce
- description: The agent-callable commerce surface of the Evolved By Nature bioactives store, which sells Activated Silk ingredient grades to formulators. Same deployment as the skincare storefront — a UCP 2026-04-0
  name: Evolved By Nature Bioactives Store — Agentic Commerce API
  slug: evolved-by-nature-bioactives-commerce
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/evolved-by-nature/security/evolved-by-nature-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evolved-by-nature-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biotech.evolvedbynature.com
- group: company
  title: ''
  type: Blog
  url: https://biotech.evolvedbynature.com/news-media
- group: operate
  title: ''
  type: Support
  url: https://biotech.evolvedbynature.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biotech.evolvedbynature.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biotech.evolvedbynature.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Evolved-By-Nature
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/evolved-by-nature_stock/
- group: agent
  href: https://artifacts.apis.io/evolved-by-nature/well-known/evolved-by-nature-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evolved-by-nature-well-known.yml
- group: agent
  href: https://artifacts.apis.io/evolved-by-nature/mcp/evolved-by-nature-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evolved-by-nature-mcp.yml
- group: docs
  href: https://artifacts.apis.io/evolved-by-nature/graphql/evolved-by-nature-graphql.yml
  title: ''
  type: GraphQL
  url: graphql/evolved-by-nature-graphql.yml
- group: agent
  href: https://artifacts.apis.io/evolved-by-nature/llms/evolved-by-nature-skincare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evolved-by-nature-skincare-llms.txt
- group: agent
  href: https://artifacts.apis.io/evolved-by-nature/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/evolved-by-nature/authentication/evolved-by-nature-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evolved-by-nature-authentication.yml
- group: auth
  href: https://artifacts.apis.io/evolved-by-nature/scopes/evolved-by-nature-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/evolved-by-nature-scopes.yml
- group: design
  href: https://artifacts.apis.io/evolved-by-nature/conformance/evolved-by-nature-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evolved-by-nature-conformance.yml
- group: design
  href: https://artifacts.apis.io/evolved-by-nature/conventions/evolved-by-nature-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evolved-by-nature-conventions.yml
- group: design
  href: https://artifacts.apis.io/evolved-by-nature/errors/evolved-by-nature-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evolved-by-nature-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evolved-by-nature/lifecycle/evolved-by-nature-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evolved-by-nature-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evolved-by-nature/data-model/evolved-by-nature-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evolved-by-nature-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/evolved-by-nature/plans/evolved-by-nature-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evolved-by-nature-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/evolved-by-nature/rate-limits/evolved-by-nature-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evolved-by-nature-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evolved-by-nature/terms/evolved-by-nature-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evolved-by-nature-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evolved-by-nature/privacy/evolved-by-nature-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evolved-by-nature-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evolved-by-nature/eligibility/evolved-by-nature-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evolved-by-nature-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evolved-by-nature/ai-preferences/evolved-by-nature-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evolved-by-nature-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evolved-by-nature/data-license/evolved-by-nature-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evolved-by-nature-data-license.yml
created: '2026-08-12'
description: 'Evolved By Nature is a Needham, Massachusetts biotechnology company — formerly Silk Therapeutics — that develops Activated Silk, a platform of liquid silk-derived molecules used as renewable bioactive ingredients and performance chemistries across personal care, skincare, leather finishing and textiles. The company sells physical product rather than software: there is no developer program, no OpenAPI and no API key issuance. Its only live machine-readable API surface is the agentic-commerce layer on its two Shopify storefronts, where UCP (Universal Commerce Protocol) and Shopify storefront MCP endpoints, a storefront GraphQL API, llms.txt and agents.md are served anonymously from evolvedbynature.com hosts.'
image: https://biotech.evolvedbynature.com/wp-content/themes/ebn/assets/images/cropped-favicon-192x192.png
layout: provider
mcp_servers:
- description: 'Evolved By Nature operates no developer program and publishes no OpenAPI. Its only live, machine-readable, callable API surface is the agentic-commerce layer on its two Shopify storefronts: a UCP (Uni'
  name: Evolved By Nature — MCP servers
  slug: evolved-by-nature-mcp-servers
modified: '2026-08-12'
name: Evolved By Nature
nav: Providers
network: true
overview: 'Evolved By Nature is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Materials Science, Sustainability, and Personal Care.


  Evolved By Nature''s developer surface includes engineering blog, support, authentication, and 24 more developer resources.'
plans:
- name: Evolved By Nature Plans Pricing
  plan_count: 0
  slug: evolved-by-nature-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Evolved By Nature Rate Limits
  slug: evolved-by-nature-rate-limits
scopes:
- name: Evolved By Nature Scopes
  scope_count: 4
  slug: evolved-by-nature-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.77
  coverage:
    artifact_dirs: 27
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
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 25.8
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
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
screenshot: https://apis.io/screenshots/evolved-by-nature/evolved-by-nature-2026-09-02T145440.png
security:
- kind: authentication
  name: Evolved By Nature Authentication
  slug: evolved-by-nature-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Evolved By Nature Domain Security
  slug: evolved-by-nature-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: buy-activated-silk
  slug: evolved-by-nature-buy-activated-silk
  url: https://artifacts.apis.io/evolved-by-nature/skills/evolved-by-nature-buy-activated-silk.md
slug: evolved-by-nature
tags:
- Company
- Biotechnology
- Materials Science
- Sustainability
- Personal Care
- Cosmetics
- Specialty Chemicals
- Textiles
- E-Commerce
- Agentic Commerce
- MCP
- Universal Commerce Protocol
website: https://biotech.evolvedbynature.com
---
