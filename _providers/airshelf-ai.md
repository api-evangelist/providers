---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AirShelf Agentic Access
  operation_count: 16
  slug: airshelf-ai-agentic-access
  summary_line: 16 operations · 2 acting
api_count: 2
apis:
- description: 'Single-merchant agent endpoints on agents.airshelf.ai: an ACP manifest of each merchant capabilities, its product feed with Decision Packs, in-merchant search, and checkout-session creation for mercha'
  name: AirShelf Merchant Agent API
  slug: airshelf-merchant-agent-api
- description: 'Hosted Streamable HTTP MCP server for the AirShelf catalog with no install and no account: annotated read-only tools for catalog search, product discovery, golden records, comparison, evidence and mer'
  name: AirShelf Catalog MCP Server
  slug: airshelf-catalog-mcp
- description: 'toolbox is a pay-per-call tool door for AI coding agents over one MCP connection and one balance: web search, fetch, screenshots, browser sessions, document reading, transcripts, quote checking, groun'
  name: toolbox
  slug: toolbox
- baseURL: https://dashboard.airshelf.ai
  baseurl_source: declared
  description: The Catalog API from AirShelf, for catalog.
  name: AirShelf Catalog API
  slug: airshelf-ai-catalog-api
- baseURL: https://dashboard.airshelf.ai
  baseurl_source: declared
  description: The Shop API from AirShelf, for shop.
  name: AirShelf Shop API
  slug: airshelf-ai-shop-api
artifact_total: 23
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airshelf.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.airshelf.ai/
- group: agent
  href: https://artifacts.apis.io/airshelf-ai/agentic-access/airshelf-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airshelf-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/airshelf-ai/rate-limits/airshelf-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airshelf-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airshelf-ai/plans/airshelf-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airshelf-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/airshelf-ai/rules/airshelf-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/airshelf-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/airshelf-ai/json-ld/airshelf-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/airshelf-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/airshelf-ai/vocabulary/airshelf-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/airshelf-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/airshelf-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/airshelf-ai/data-model/airshelf-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airshelf-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/airshelf-ai/cli/airshelf-ai-cli.yml
  title: ''
  type: CLI
  url: cli/airshelf-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/airshelf-ai/conventions/airshelf-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/airshelf-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/airshelf-ai/conventions/airshelf-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airshelf-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://airshelf.com/security
- group: auth
  href: https://artifacts.apis.io/airshelf-ai/security/airshelf-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airshelf-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airshelf-ai/authentication/airshelf-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airshelf-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/airshelf-ai/errors/airshelf-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/airshelf-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/airshelf-ai/errors/airshelf-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airshelf-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airshelf-ai/conformance/airshelf-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airshelf-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/airshelf-ai/overlays/airshelf-ai-catalog-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airshelf-ai-catalog-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/airshelf-ai/llms/airshelf-ai-toolbox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airshelf-ai-toolbox-llms.txt
- group: agent
  href: https://artifacts.apis.io/airshelf-ai/llms/airshelf-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airshelf-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/airshelf-ai/llms/airshelf-ai-catalog-mcp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airshelf-ai-catalog-mcp-llms.txt
- group: build
  href: https://artifacts.apis.io/airshelf-ai/mcp/airshelf-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/airshelf-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/airshelf-ai/mcp/airshelf-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/airshelf-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/airshelf-ai/well-known/airshelf-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airshelf-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/airshelf-ai/hosts/airshelf-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/airshelf-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/airshelf-ai/integrations/airshelf-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/airshelf-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/airshelf-ai/vendors/airshelf-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/airshelf-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/airshelf-ai/security/airshelf-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airshelf-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airshelf.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.airshelf.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://airshelf.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://airshelf.com/agents
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/airshelf
- group: company
  title: ''
  type: Blog
  url: https://airshelf.com/resources
- group: operate
  title: ''
  type: Support
  url: https://airshelf.com/contact
- group: start
  title: ''
  type: Login
  url: https://dashboard.airshelf.ai/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://tools.airshelf.ai/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://airshelf.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airshelf.com/privacy
- group: company
  title: ''
  type: About
  url: https://airshelf.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airshelfai/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AirShelfAI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@airshelf
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://airshelf.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://airshelf.com/privacy
created: '2026-12-24'
description: AirShelf (AirShelf Pte Ltd, Singapore) is an agentic commerce optimisation platform that helps brands, retailers and manufacturers sell to AI agents. It builds datasheet-grounded Golden Record product data with per-field provenance, publishes a cross-vendor B2B catalog as a public read-only REST API and a hosted Model Context Protocol server, runs a Shop API for cross-market price search across Asia-Pacific stores, exposes merchant-scoped ACP feeds and quote endpoints, and operates toolbox, a pay-per-call MCP door that gives coding agents search, fetch, document reading, quote checking and model tools on one balance.
image: https://airshelf.com/off-the-shelf-episode-2.jpg
json_schemas:
- name: CompareRequest
  property_count: 1
  slug: airshelf-ai-compare-request
- name: CompareResponse
  property_count: 2
  slug: airshelf-ai-compare-response
- name: Product
  property_count: 14
  slug: airshelf-ai-product
- name: SearchResponse
  property_count: 5
  slug: airshelf-ai-search-response
- name: ShopRequest
  property_count: 4
  slug: airshelf-ai-shop-request
- name: ShopResponse
  property_count: 12
  slug: airshelf-ai-shop-response
jsonld:
- class_count: 8
  name: Airshelf Ai Context
  property_count: 43
  slug: airshelf-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.airshelf.ai over streamable HTTP; 8 tools listed.
  name: AirShelf MCP servers
  slug: ai-airshelf-catalog
modified: '2026-12-24'
name: AirShelf
nav: Providers
network: true
overview: 'AirShelf publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Shop API, and 3 more. Tagged areas include Agentic Commerce, Product Catalog, MCP, Product Data, and E-Commerce.


  The AirShelf catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AirShelf''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 40 more developer resources.'
plans:
- name: AirShelf Plans Pricing
  plan_count: 1
  slug: airshelf-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 6
  name: AirShelf Rate Limits
  slug: airshelf-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: AirShelf API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 1
  slug: airshelf-ai-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.83
      facet: regulatory
      mean: 15.1
      score: 40.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.93
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AirShelf Authentication
  slug: airshelf-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: AirShelf Domain Security
  slug: airshelf-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AirShelf Vulnerability Disclosure
  slug: airshelf-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: cross-market-price-search
  slug: airshelf-ai-cross-market-price-search
  url: https://artifacts.apis.io/airshelf-ai/skills/airshelf-ai-cross-market-price-search.md
- name: find-and-compare-products
  slug: airshelf-ai-find-and-compare-products
  url: https://artifacts.apis.io/airshelf-ai/skills/airshelf-ai-find-and-compare-products.md
- name: verify-product-evidence
  slug: airshelf-ai-verify-product-evidence
  url: https://artifacts.apis.io/airshelf-ai/skills/airshelf-ai-verify-product-evidence.md
slug: airshelf-ai
tags:
- Agentic Commerce
- Product Catalog
- MCP
- Product Data
- E-Commerce
- AI Agents
- Price Comparison
- B2B
website: https://airshelf.ai/
---
