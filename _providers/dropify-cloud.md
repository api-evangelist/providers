---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Dropify Agentic Access
  operation_count: 11
  slug: dropify-cloud-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- description: Hosted MCP server (streamable HTTP) over the same official-store product, stock and restock data as the REST API, documented on dropify.cloud/developers and described in the OpenAPI as POST /mcp and P
  name: Dropify MCP Server
  slug: dropify-mcp-server
- baseURL: https://production.dropify.cloud/api/v1
  baseurl_source: declared
  description: The Artists API from Dropify, for artists.
  name: Dropify Artists API
  slug: dropify-cloud-artists-api
- baseURL: https://production.dropify.cloud/api/v1
  baseurl_source: declared
  description: The Changes API from Dropify, for changes.
  name: Dropify Changes API
  slug: dropify-cloud-changes-api
- baseURL: https://production.dropify.cloud/api/v1
  baseurl_source: declared
  description: The Dropify API API from Dropify, for dropify api.
  name: Dropify Dropify API
  slug: dropify-cloud-dropify-api-api
- baseURL: https://production.dropify.cloud/api/v1
  baseurl_source: declared
  description: The Mcp API from Dropify, for mcp.
  name: Dropify MCP API
  slug: dropify-cloud-mcp-api
- baseURL: https://production.dropify.cloud/api/v1
  baseurl_source: declared
  description: The Me API from Dropify, for me.
  name: Dropify Me API
  slug: dropify-cloud-me-api
- baseURL: https://production.dropify.cloud/api/v1
  baseurl_source: declared
  description: The Openapi.json API from Dropify, for openapi.json.
  name: Dropify Openapi.json API
  slug: dropify-cloud-openapi-json-api
- baseURL: https://production.dropify.cloud/api/v1
  baseurl_source: declared
  description: The Products API from Dropify, for products.
  name: Dropify Products API
  slug: dropify-cloud-products-api
- baseURL: https://production.dropify.cloud/api/v1
  baseurl_source: declared
  description: The Search API from Dropify, for search.
  name: Dropify Search API
  slug: dropify-cloud-search-api
- baseURL: https://production.dropify.cloud/api/v1
  baseurl_source: declared
  description: The Stores API from Dropify, for stores.
  name: Dropify Stores API
  slug: dropify-cloud-stores-api
artifact_total: 26
common:
- group: build
  href: https://artifacts.apis.io/dropify-cloud/integrations/dropify-cloud-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dropify-cloud-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/dropify-cloud/agentic-access/dropify-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dropify-cloud-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dropify-cloud/rate-limits/dropify-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dropify-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dropify-cloud/plans/dropify-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dropify-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dropify-cloud/rules/dropify-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/dropify-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/dropify-cloud/json-ld/dropify-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dropify-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/dropify-cloud/vocabulary/dropify-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dropify-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dropify-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dropify-cloud/data-model/dropify-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dropify-cloud-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dropify-cloud/changelog/dropify-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dropify-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/dropify-cloud/conventions/dropify-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dropify-cloud-conventions.yml
- group: operate
  href: https://artifacts.apis.io/dropify-cloud/lifecycle/dropify-cloud-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dropify-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dropify-cloud/lifecycle/dropify-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dropify-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dropify-cloud/errors/dropify-cloud-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dropify-cloud-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dropify-cloud/errors/dropify-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dropify-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dropify-cloud/conformance/dropify-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dropify-cloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/dropify-cloud/overlays/dropify-cloud-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dropify-cloud-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dropify-cloud/llms/dropify-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dropify-cloud-llms.txt
- group: build
  href: https://artifacts.apis.io/dropify-cloud/mcp/dropify-cloud-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dropify-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dropify-cloud/mcp/dropify-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dropify-cloud-mcp.yml
- group: other
  href: https://artifacts.apis.io/dropify-cloud/hosts/dropify-cloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dropify-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/dropify-cloud/packages/dropify-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/dropify-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/dropify-cloud/packages/dropify-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/dropify-cloud-packages.yml
- group: auth
  href: https://artifacts.apis.io/dropify-cloud/authentication/dropify-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dropify-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dropify-cloud/security/dropify-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dropify-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dropify.cloud/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dropify.cloud/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dropify.cloud/developers
- group: docs
  title: ''
  type: Guides
  url: https://dropify.cloud/guides
- group: company
  title: ''
  type: About
  url: https://dropify.cloud/about
- group: commercial
  title: ''
  type: Pricing
  url: https://dropify.cloud/pricing
- group: operate
  title: ''
  type: Support
  url: https://dropify.cloud/help
- group: company
  title: ''
  type: Newsroom
  url: https://dropify.cloud/press
- group: start
  title: ''
  type: SignUp
  url: https://app.dropify.cloud/feed
- group: start
  title: ''
  type: Login
  url: https://app.dropify.cloud/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dropify.cloud/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dropify.cloud/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/xozxro/dropify-mcp
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/xozxro/dropify-examples
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@dropify.alerts
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/dCgg7nucpE
- group: other
  title: ''
  type: X
  url: https://x.com/merch_alerts
- group: agent
  title: ''
  type: LlmsTxt
  url: https://dropify.cloud/llms.txt
created: '2026-12-24'
description: Dropify (dropify.cloud) tracks the official online stores of artists and brands across regions and sends alerts that users configure for new drops, restocks, sell-outs and price changes. Alerts go to the Dropify web app, its Discord and a Discord bot. For developers, Dropify offers a read-only REST API and a hosted MCP server (streamable HTTP) covering official-store products, stock and restocks. Both use an API key that comes with the All Access plan. Dropify is run by Benjamin Capital Ventures LLC, a Wyoming company. It was founded in November 2024 and opened to everyone in May 2025. It is not affiliated with dropify.shop or the jQuery Dropify upload plugin.
image: https://dropify.cloud/og/home-1200x630.png
json_schemas:
- name: Artist
  property_count: 7
  slug: dropify-cloud-artist
- name: Change
  property_count: 7
  slug: dropify-cloud-change
- name: Me
  property_count: 3
  slug: dropify-cloud-me
- name: ProductDetail
  property_count: 14
  slug: dropify-cloud-product-detail
- name: Product
  property_count: 13
  slug: dropify-cloud-product
- name: Store
  property_count: 7
  slug: dropify-cloud-store
jsonld:
- class_count: 9
  name: Dropify Cloud Context
  property_count: 26
  slug: dropify-cloud-context
layout: provider
mcp_servers:
- description: Dropify's hosted MCP server (streamable HTTP) over the same read-only data as the REST API, covering official artist and brand merch stores, their products, stock and changes. It is described in the O
  name: Dropify MCP Server
  slug: dropify-mcp-server
modified: '2026-12-24'
name: Dropify
nav: Providers
network: true
overview: 'Dropify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Artists API, Changes API, Dropify API, and 7 more. Tagged areas include Company, Merchandise, E-Commerce, Inventory, and Restock Alerts.


  The Dropify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dropify''s developer surface includes changelog, authentication, documentation, pricing, support, signup flow, engineering blog, and 36 more developer resources.'
plans:
- name: Dropify Plans Pricing
  plan_count: 2
  slug: dropify-cloud-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Dropify Rate Limits
  slug: dropify-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Dropify API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 1
  slug: dropify-cloud-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.54
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dropify Authentication
  slug: dropify-cloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dropify Domain Security
  slug: dropify-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: dropify-find-in-stock-merch
  slug: dropify-cloud-find-in-stock-merch
  url: https://artifacts.apis.io/dropify-cloud/skills/dropify-cloud-find-in-stock-merch.md
- name: dropify-track-restocks
  slug: dropify-cloud-track-restocks
  url: https://artifacts.apis.io/dropify-cloud/skills/dropify-cloud-track-restocks.md
slug: dropify-cloud
tags:
- Company
- Merchandise
- E-Commerce
- Inventory
- Restock Alerts
- Product Data
- MCP
- Discord
website: https://dropify.cloud/
---
