---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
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
    mcp_server: verified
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Foodie''s remote MCP server (HTTP transport, OAuth sign-in with Apple) lets a user connect their own ChatGPT or Claude to their Foodie recipes, weekly meal plan and family shopping list. The docs list '
  name: Foodie MCP Server
  slug: foodie-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/chewable-fit/rate-limits/chewable-fit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chewable-fit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chewable-fit/plans/chewable-fit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chewable-fit-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chewable-fit/conventions/chewable-fit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chewable-fit-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chewable-fit/authentication/chewable-fit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chewable-fit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chewable-fit/scopes/chewable-fit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chewable-fit-scopes.yml
- group: agent
  href: https://artifacts.apis.io/chewable-fit/llms/chewable-fit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chewable-fit-llms.txt
- group: agent
  href: https://artifacts.apis.io/chewable-fit/llms/chewable-fit-hub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chewable-fit-hub-llms.txt
- group: agent
  href: https://artifacts.apis.io/chewable-fit/mcp/chewable-fit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chewable-fit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chewable-fit/well-known/chewable-fit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chewable-fit-well-known.yml
- group: other
  href: https://artifacts.apis.io/chewable-fit/hosts/chewable-fit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chewable-fit-hosts.yml
- group: build
  href: https://artifacts.apis.io/chewable-fit/integrations/chewable-fit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chewable-fit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chewable-fit/vendors/chewable-fit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chewable-fit-vendors.yml
- group: build
  href: https://artifacts.apis.io/chewable-fit/packages/chewable-fit-packages.yml
  title: ''
  type: SDKs
  url: packages/chewable-fit-packages.yml
- group: build
  href: https://artifacts.apis.io/chewable-fit/packages/chewable-fit-packages.yml
  title: ''
  type: Packages
  url: packages/chewable-fit-packages.yml
- group: auth
  href: https://artifacts.apis.io/chewable-fit/security/chewable-fit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chewable-fit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chewable.app/
- group: company
  title: ''
  type: About
  url: https://chewable.app/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chewablefit
- group: docs
  title: Use Foodie in ChatGPT and Claude
  type: Documentation
  url: https://foodie.chewable.fit/connect
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chewable.fit/privacy-policy
- group: commercial
  title: Foodie Privacy Policy
  type: PrivacyPolicy
  url: https://foodie.chewable.fit/privacy
- group: commercial
  title: Foodie Terms of Service
  type: TermsOfService
  url: https://foodie.chewable.fit/terms
- group: commercial
  title: Thraed Terms of Service
  type: TermsOfService
  url: https://thraed.chewable.app/terms
- group: operate
  title: Thraed Support
  type: Support
  url: https://thraed.chewable.app/support
- group: commercial
  title: Thraed Pricing
  type: Pricing
  url: https://thraed.chewable.app/pricing
- group: company
  title: Thraed Blog
  type: Blog
  url: https://thraed.chewable.app/blog
- group: commercial
  href: https://artifacts.apis.io/chewable-fit/terms/chewable-fit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chewable-fit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chewable-fit/privacy/chewable-fit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chewable-fit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chewable-fit/eligibility/chewable-fit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chewable-fit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chewable-fit/ai-preferences/chewable-fit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chewable-fit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chewable-fit/data-license/chewable-fit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chewable-fit-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chewablefit/foodie-plugin
created: '2026-11-03'
description: 'Chewable is a small studio that makes iPhone apps for cooking, dressing and training: Foodie, a recipe saver and meal planner that imports recipes from websites, Instagram, TikTok and YouTube, builds weekly meal plans and aisle-sorted grocery lists, and can be used from ChatGPT or Claude; Thraed, an AI wardrobe with virtual try-on; and Lift (coming soon), a strength-training log. Its hub site at chewable.app (chewable.fit redirects there) also hosts free strength, calorie and kitchen calculators.'
image: https://chewable.app/opengraph-image?f5451ac9919e3956
layout: provider
mcp_servers:
- description: Foodie's official remote MCP server. A user connects it to their own ChatGPT, Claude or other MCP client to reach their Foodie recipes, weekly meal plan and family shopping list.
  name: Foodie MCP Server
  slug: foodie-mcp-server
modified: '2026-11-03'
name: Chewable
nav: Providers
network: true
overview: 'Chewable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile App, iOS, Recipes, and Meal Planning.


  Chewable''s developer surface includes authentication, documentation, support, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: Chewable Plans Pricing
  plan_count: 3
  slug: chewable-fit-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Chewable Rate Limits
  slug: chewable-fit-rate-limits
scopes:
- name: Chewable Scopes
  scope_count: 1
  slug: chewable-fit-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 32.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chewable-fit/chewable-fit-2026-12-08T195920.png
security:
- kind: authentication
  name: Chewable Authentication
  slug: chewable-fit-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Chewable Domain Security
  slug: chewable-fit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chewable-fit
tags:
- Company
- Mobile App
- iOS
- Recipes
- Meal Planning
- Fitness
- Strength Training
- Fashion
- Virtual Try-On
- Artificial Intelligence
- MCP
website: https://chewable.app/
---
