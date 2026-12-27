---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 2
  name: Journey Foods Agentic Access
  operation_count: 57
  slug: journeyfoods-io-agentic-access
  summary_line: 57 operations · 19 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://devapi.journeyfoods.io/
  baseurl_source: declared
  description: Admin Dashboard Operations
  name: Journey Foods Admin API
  slug: journeyfoods-io-admin-api
- baseURL: https://devapi.journeyfoods.io/
  baseurl_source: declared
  description: Allergen Data APIs
  name: Journey Foods Allergens API
  slug: journeyfoods-io-allergens-api
- baseURL: https://developer-portal-backend-694046361762.northamerica-northeast1.run.app
  baseurl_source: declared
  description: The Authentication API from Journey Foods, for authentication.
  name: Journey Foods Authentication API
  slug: journeyfoods-io-authentication-api
- baseURL: https://devapi.journeyfoods.io/
  baseurl_source: declared
  description: Default namespace
  name: Journey Foods Default API
  slug: journeyfoods-io-default-api
- baseURL: https://devapi.journeyfoods.io/
  baseurl_source: declared
  description: Developer Portal Management
  name: Journey Foods Developer API
  slug: journeyfoods-io-developer-api
- baseURL: https://developer-portal-backend-694046361762.northamerica-northeast1.run.app
  baseurl_source: declared
  description: The Developer Management API from Journey Foods, for developer management.
  name: Journey Foods Developer Management API
  slug: journeyfoods-io-developer-management-api
- baseURL: https://devapi.journeyfoods.io/
  baseurl_source: declared
  description: Formulation API - Substitutes and Rationale
  name: Journey Foods Formulation API
  slug: journeyfoods-io-formulation-api
- baseURL: https://devapi.journeyfoods.io/
  baseurl_source: declared
  description: Ingredient Data APIs
  name: Journey Foods Ingredients API
  slug: journeyfoods-io-ingredients-api
- baseURL: https://devapi.journeyfoods.io/
  baseurl_source: declared
  description: Nutrient Data APIs
  name: Journey Foods Nutrients API
  slug: journeyfoods-io-nutrients-api
- baseURL: https://devapi.journeyfoods.io/
  baseurl_source: declared
  description: Product Data APIs
  name: Journey Foods Products API
  slug: journeyfoods-io-products-api
- baseURL: https://developer-portal-backend-694046361762.northamerica-northeast1.run.app
  baseurl_source: declared
  description: The Public Services API from Journey Foods, for public services.
  name: Journey Foods Public Services API
  slug: journeyfoods-io-public-services-api
- baseURL: https://devapi.journeyfoods.io/
  baseurl_source: declared
  description: Developer Authentication
  name: Journey Foods Users API
  slug: journeyfoods-io-users-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/journeyfoods-io/agentic-access/journeyfoods-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/journeyfoods-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/journeyfoods-io/rate-limits/journeyfoods-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/journeyfoods-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/journeyfoods-io/plans/journeyfoods-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/journeyfoods-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/journeyfoods-io/rules/journeyfoods-io-rules.yml
  title: ''
  type: Spectral
  url: rules/journeyfoods-io-rules.yml
- group: design
  href: https://artifacts.apis.io/journeyfoods-io/json-ld/journeyfoods-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/journeyfoods-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/journeyfoods-io/vocabulary/journeyfoods-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/journeyfoods-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/journeyfoods-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/journeyfoods-io/data-model/journeyfoods-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/journeyfoods-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/journeyfoods-io/changelog/journeyfoods-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/journeyfoods-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/journeyfoods-io/conventions/journeyfoods-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/journeyfoods-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/journeyfoods-io/lifecycle/journeyfoods-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/journeyfoods-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/journeyfoods-io/lifecycle/journeyfoods-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/journeyfoods-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/journeyfoods-io/errors/journeyfoods-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/journeyfoods-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/journeyfoods-io/conformance/journeyfoods-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/journeyfoods-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/journeyfoods-io/overlays/journeyfoods-io-developer-portal-backend-swagger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/journeyfoods-io-developer-portal-backend-swagger-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/journeyfoods-io/llms/journeyfoods-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/journeyfoods-io-llms.txt
- group: build
  href: https://artifacts.apis.io/journeyfoods-io/mcp/journeyfoods-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/journeyfoods-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/journeyfoods-io/mcp/journeyfoods-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/journeyfoods-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/journeyfoods-io/well-known/journeyfoods-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/journeyfoods-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/journeyfoods-io/hosts/journeyfoods-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/journeyfoods-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/journeyfoods-io/integrations/journeyfoods-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/journeyfoods-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/journeyfoods-io/vendors/journeyfoods-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/journeyfoods-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/journeyfoods-io/packages/journeyfoods-io-packages.yml
  title: ''
  type: SDKs
  url: packages/journeyfoods-io-packages.yml
- group: build
  href: https://artifacts.apis.io/journeyfoods-io/packages/journeyfoods-io-packages.yml
  title: ''
  type: Packages
  url: packages/journeyfoods-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/journeyfoods-io/authentication/journeyfoods-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/journeyfoods-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/journeyfoods-io/security/journeyfoods-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/journeyfoods-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.journeyfoods.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.journeyfoods.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.journeyfoods.io
- group: docs
  title: ''
  type: APIReference
  url: https://developers.journeyfoods.io/dashboard/api-ingredients
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.journeyfoods.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.journeyfoods.io/contact
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/4GuEPqGpw3
- group: company
  title: ''
  type: Blog
  url: https://www.journeyfoods.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.journeyfoods.io/news
- group: other
  title: ''
  type: Leadership
  url: https://www.journeyfoods.io/team
- group: commercial
  title: ''
  type: Pricing
  url: https://www.journeyfoods.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.journeyfoods.io/auth/register
- group: start
  title: ''
  type: Login
  url: https://app.journeyfoods.io/auth/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.journeyfoods.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.journeyfoods.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.journeyfoods.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/journey-foods
- group: other
  title: ''
  type: X
  url: https://x.com/journeyfoods
created: '2026-12-25'
description: Journey Foods is an Atlanta-based AI ingredient and supply chain platform for food and CPG (consumer packaged goods) teams. It positions itself as an AI agent for food supply chains that connects the systems a company already runs to find ingredients and suppliers, track nutrition, and monitor the supply chain with connected data for every product, ingredient, supplier and package. It publishes a developer portal with an ingredients API reference, a help center, an MCP page and a public status page.
image: https://www.journeyfoods.io/og/default-fields.png
json_schemas:
- name: Allergen
  property_count: 4
  slug: journeyfoods-io-allergen
- name: Ingredient
  property_count: 11
  slug: journeyfoods-io-ingredient
- name: Nutrient
  property_count: 9
  slug: journeyfoods-io-nutrient
- name: Product
  property_count: 7
  slug: journeyfoods-io-product
jsonld:
- class_count: 4
  name: Journeyfoods Io Context
  property_count: 19
  slug: journeyfoods-io-context
layout: provider
mcp_servers:
- description: Official Model Context Protocol server from Journey Foods ("Journey", registry name io.journeyfoods/journey-ai, latest registry version 0.2.2 published 2026-12-18). Gives agents supplier search and co
  name: Journey MCP Server
  slug: journey-mcp-server
modified: '2026-12-25'
name: Journey Foods
nav: Providers
network: true
overview: 'Journey Foods publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Admin API, Allergens API, Authentication API, and 9 more. Tagged areas include Company, Food, Consumer Packaged Goods, Supply Chain, and Ingredients.


  The Journey Foods catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Journey Foods'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 37 more developer resources.'
plans:
- name: Journey Foods Plans Pricing
  plan_count: 6
  slug: journeyfoods-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: Journey Foods Rate Limits
  slug: journeyfoods-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Journey Foods API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 4
  slug: journeyfoods-io-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.88
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 62.9
    developer_ergonomics: 64.5
    discoverability: 83.3
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Journey Foods Authentication
  slug: journeyfoods-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Journey Foods Domain Security
  slug: journeyfoods-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: formulation-substitutes
  slug: journeyfoods-io-formulation-substitutes
  url: https://artifacts.apis.io/journeyfoods-io/skills/journeyfoods-io-formulation-substitutes.md
- name: ingredient-profile
  slug: journeyfoods-io-ingredient-profile
  url: https://artifacts.apis.io/journeyfoods-io/skills/journeyfoods-io-ingredient-profile.md
- name: product-cost-sustainability
  slug: journeyfoods-io-product-cost-sustainability
  url: https://artifacts.apis.io/journeyfoods-io/skills/journeyfoods-io-product-cost-sustainability.md
slug: journeyfoods-io
tags:
- Company
- Food
- Consumer Packaged Goods
- Supply Chain
- Ingredients
- Nutrition
- Artificial Intelligence
website: https://www.journeyfoods.io/
---
