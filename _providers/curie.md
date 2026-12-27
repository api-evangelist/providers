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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: self
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://chat.curie.app
  baseurl_source: declared
  conformant_ops: 1
  description: The Catalog API from Curie — 1 operation(s) for catalog.
  name: Curie Catalog API
  slug: curie-catalog-api
- baseURL: https://chat.curie.app
  baseurl_source: declared
  description: The Products API from Curie — 6 operation(s) for products.
  name: Curie Products API
  slug: curie-products-api
artifact_total: 11
collections:
- collection_type: open
  name: Curie 3D Product Commerce Catalog API
  slug: open-curie-catalog-api
- collection_type: open
  name: Curie 3D Product Commerce Catalog Products API
  slug: open-curie-products-api
common:
- group: company
  title: ''
  type: Blog
  url: https://curie.co/blog/
- group: company
  title: ''
  type: Website
  url: https://curie.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://chat.curie.app
- group: docs
  title: ''
  type: Documentation
  url: https://chat.curie.app/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://chat.curie.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chat.curie.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chat.curie.app/privacy
- group: agent
  href: https://artifacts.apis.io/curie/mcp/curie-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/curie-mcp.yml
- group: agent
  href: https://artifacts.apis.io/curie/llms/curie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curie-llms.txt
- group: agent
  href: https://artifacts.apis.io/curie/well-known/curie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/curie-well-known.yml
- group: auth
  href: https://artifacts.apis.io/curie/authentication/curie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/curie/scopes/curie-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/curie-scopes.yml
- group: auth
  href: https://artifacts.apis.io/curie/security/curie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curie-domain-security.yml
- group: design
  href: https://artifacts.apis.io/curie/errors/curie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/curie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/curie/conventions/curie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curie-conventions.yml
- group: design
  href: https://artifacts.apis.io/curie/data-model/curie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/curie-data-model.yml
- group: design
  href: https://artifacts.apis.io/curie/conformance/curie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curie-conformance.yml
- group: design
  href: https://artifacts.apis.io/curie/lifecycle/curie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/curie-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/curie/overlays/curie-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/curie-overlay.yaml
- group: design
  href: https://artifacts.apis.io/curie/components/curie-components.yml
  title: ''
  type: Components
  url: components/curie-components.yml
- group: agent
  href: https://artifacts.apis.io/curie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/curie/terms/curie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curie/privacy/curie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curie/eligibility/curie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/curie/ai-preferences/curie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/curie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/curie/data-license/curie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curie-data-license.yml
created: '2026-07-17'
description: Curie (Curie Vision, Inc.) is the commerce layer for AI — it connects AI assistants like ChatGPT, Claude, and Gemini to real product catalogs from 5.6M+ Shopify stores via the Model Context Protocol (MCP). Results carry live prices, real inventory, affiliate purchase links, and interactive 3D digital twins (GLB/USDZ) that shoppers can rotate and view in AR. Curie publishes a public REST catalog API, a hosted MCP server exposing 30 commerce tools, and cross-protocol discovery profiles (MCP, UCP, A2A, OpenAI Apps SDK). Most discovery and tool calls run on a free public tier with no auth; a Pro Bearer is required only for premium tools such as checkout. Backed by 500 Global.
image: https://cdn.prod.website-files.com/631a7e6c04b8fc3228d60317/631a7e6c04b8fc759ad60333_App%20Icon%20Main%20-%2032x32.png
layout: provider
mcp_servers:
- description: AI commerce layer for Shopify — search, compare, view 3D models, and buy products from 5.6M+ stores. Free public tier (matches Shopify Storefront MCP behaviour); Pro Bearer required only for premium t
  name: Curie Commerce
  slug: curie-commerce
modified: '2026-10-06'
name: Curie
nav: Providers
network: true
overview: 'Curie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Catalog API and Products API. Tagged areas include Company, Commerce, E-Commerce, Shopify, and Artificial Intelligence.


  The Curie catalog on APIs.io includes 1 Spectral governance ruleset.


  Curie''s developer surface includes engineering blog, documentation, pricing, authentication, and 22 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Curie API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: curie-rules
scopes:
- name: Curie Scopes
  scope_count: 1
  slug: curie-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    base: 43.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.59
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 65.2
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 45.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/curie/curie-2026-07-25T210955.png
security:
- kind: authentication
  name: Curie Authentication
  slug: curie-authentication
  summary_line: none/http-bearer/oauth2 · 1 scheme
- kind: domain-security
  name: Curie Domain Security
  slug: curie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Shop and check out via the Curie MCP server
  slug: curie-agentic-commerce
  url: https://artifacts.apis.io/curie/skills/curie-agentic-commerce.md
- name: Discover Curie products and 3D models
  slug: curie-discover-products
  url: https://artifacts.apis.io/curie/skills/curie-discover-products.md
slug: curie
tags:
- Company
- Commerce
- E-Commerce
- Shopify
- Artificial Intelligence
- MCP
- Agentic Commerce
- Product Discovery
- 3D
website: https://curie.co
---
