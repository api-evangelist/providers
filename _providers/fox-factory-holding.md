---
access_model:
  confidence: high
  label: Free and anonymous — the UCP/MCP commerce endpoint at ridefox.com needs no account or key
  onboarding: unknown
  pricing: free
  public: true
  source:
  - '{''url'': ''https://ridefox.com/api/ucp/mcp'', ''status'': 200, ''note'': ''anonymous JSON-RPC tools/list returned 13 tools (probed 2026-09-14)''}'
  - '{''url'': ''https://www.foxfactory.com'', ''status'': 301, ''note'': ''declared website redirects to https://ridefox.com/ — the FOX brand storefront, which is where the API surface lives (probed 2026-09-14)''}'
  trial: false
  try_now: true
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
    idempotency: derived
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
  score: 27.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The FOX storefront's Universal Commerce Protocol service, transported over the Model Context Protocol at https://ridefox.com/api/ucp/mcp. Anonymous JSON-RPC; every tool call carries a UCP agent profil
  name: FOX Commerce API (UCP over MCP)
  slug: fox-factory-holding-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/fox-factory-holding/finops/fox-factory-holding-finops.yml
  title: ''
  type: FinOps
  url: finops/fox-factory-holding-finops.yml
- group: agent
  href: https://artifacts.apis.io/fox-factory-holding/mcp/fox-factory-holding-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fox-factory-holding-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fox-factory-holding/well-known/fox-factory-holding-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fox-factory-holding-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fox-factory-holding/llms/fox-factory-holding-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fox-factory-holding-llms.txt
- group: auth
  href: https://artifacts.apis.io/fox-factory-holding/authentication/fox-factory-holding-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fox-factory-holding-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fox-factory-holding/scopes/fox-factory-holding-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fox-factory-holding-scopes.yml
- group: design
  href: https://artifacts.apis.io/fox-factory-holding/conventions/fox-factory-holding-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fox-factory-holding-conventions.yml
- group: design
  href: https://artifacts.apis.io/fox-factory-holding/conventions/fox-factory-holding-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fox-factory-holding-conventions.yml
- group: design
  href: https://artifacts.apis.io/fox-factory-holding/errors/fox-factory-holding-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fox-factory-holding-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fox-factory-holding/lifecycle/fox-factory-holding-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fox-factory-holding-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fox-factory-holding/conformance/fox-factory-holding-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fox-factory-holding-conformance.yml
- group: design
  href: https://artifacts.apis.io/fox-factory-holding/data-model/fox-factory-holding-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fox-factory-holding-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fox-factory-holding/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/fox-factory-holding/packages/fox-factory-holding-packages.yml
  title: ''
  type: Packages
  url: packages/fox-factory-holding-packages.yml
- group: operate
  href: https://artifacts.apis.io/fox-factory-holding/rate-limits/fox-factory-holding-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fox-factory-holding-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fox-factory-holding/plans/fox-factory-holding-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fox-factory-holding-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/fox-factory-holding/security/fox-factory-holding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fox-factory-holding-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ridefox.com/agents.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ridefox
- group: company
  title: ''
  type: Blog
  url: https://ridefox.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://ridefox.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ridefox.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ridefox.com/policies/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/foxfactory
- group: company
  title: ''
  type: Website
  url: https://ridefox.com
- group: commercial
  href: https://artifacts.apis.io/fox-factory-holding/terms/fox-factory-holding-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fox-factory-holding-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fox-factory-holding/eligibility/fox-factory-holding-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fox-factory-holding-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fox-factory-holding/ai-preferences/fox-factory-holding-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fox-factory-holding-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fox-factory-holding/data-license/fox-factory-holding-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fox-factory-holding-data-license.yml
created: '2026-04-19'
description: 'Fox Factory Holding Corp. (NASDAQ: FOXF) designs and manufactures performance ride dynamics products — FOX suspension for mountain bikes, trucks and powersports vehicles, plus Race Face and Easton Cycling components, Method Race Wheels, Tensor Tire and Marucci Sports. It runs no developer program and publishes no OpenAPI, but its direct-to-consumer storefronts do expose a real, callable agent surface: ridefox.com serves a live Model Context Protocol endpoint implementing the Universal Commerce Protocol (UCP 2026-08-25) at https://ridefox.com/api/ucp/mcp, answering an anonymous tools/list with 13 tools for catalog search, product lookup, cart lifecycle, checkout lifecycle and order retrieval. The store also publishes llms.txt and agents.md agent instructions, a UCP merchant profile, and OpenID Connect / OAuth 2.0 discovery documents for customer accounts. The same surface is served by the Race Face, Easton Cycling and Method Race Wheels storefronts.'
finops:
- has_sources: true
  method: generated
  name: Fox Factory Holding Finops
  primary_unit: ''
  service_category: Manufacturing & Components
  slug: fox-factory-holding-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fox-factory-holding.png
layout: provider
mcp_servers:
- description: Fox Factory Holding's FOX storefront at ridefox.com serves a live, anonymous Model Context Protocol endpoint at https://ridefox.com/api/ucp/mcp implementing the Universal Commerce Protocol (UCP) shopp
  name: FOX Commerce MCP (UCP)
  slug: fox-commerce-mcp-ucp
modified: '2026-09-14'
name: Fox Factory Holding
nav: Providers
network: true
overview: 'Fox Factory Holding is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Suspension, Cycling, Power-Sports, Manufacturing, and E-Commerce.


  Fox Factory Holding''s developer surface includes authentication, documentation, engineering blog, support, and 25 more developer resources.'
plans:
- name: Fox Factory Holding Plans Pricing
  plan_count: 0
  slug: fox-factory-holding-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Fox Factory Holding Rate Limits
  slug: fox-factory-holding-rate-limits
scopes:
- name: Fox Factory Holding Scopes
  scope_count: 4
  slug: fox-factory-holding-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 13.2
      score: 25.5
      weight: 0.15
    base: 24.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.1
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 26.1
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fox-factory-holding/fox-factory-holding-2026-06-20T181504.png
security:
- kind: authentication
  name: Fox Factory Holding Authentication
  slug: fox-factory-holding-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Fox Factory Holding Domain Security
  slug: fox-factory-holding-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Build and revise a FOX cart
  slug: fox-factory-holding-build-a-cart
  url: https://artifacts.apis.io/fox-factory-holding/skills/fox-factory-holding-build-a-cart.md
- name: Check out on FOX with buyer approval
  slug: fox-factory-holding-checkout-with-buyer-approval
  url: https://artifacts.apis.io/fox-factory-holding/skills/fox-factory-holding-checkout-with-buyer-approval.md
- name: Find a FOX product
  slug: fox-factory-holding-find-a-product
  url: https://artifacts.apis.io/fox-factory-holding/skills/fox-factory-holding-find-a-product.md
slug: fox-factory-holding
tags:
- Suspension
- Cycling
- Power-Sports
- Manufacturing
- E-Commerce
- MCP
- Agentic Commerce
website: https://ridefox.com
---
