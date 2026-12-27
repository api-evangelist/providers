---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only shopping tools for product recommendations and shopping decisions, grouped-product search, current Greek merchant offers and delivered totals, and price history.
  name: BestPrice Shopping MCP
  slug: shopping-mcp
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/bestprice/finops/bestprice-finops.yml
  title: ''
  type: FinOps
  url: finops/bestprice-finops.yml
- group: build
  href: https://artifacts.apis.io/bestprice/mcp/bestprice-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bestprice-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/bestprice/integrations/bestprice-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bestprice-integration-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bestprice.gr/en/mcp
- group: other
  href: https://artifacts.apis.io/bestprice/hosts/bestprice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bestprice-hosts.yml
- group: build
  href: https://artifacts.apis.io/bestprice/packages/bestprice-packages.yml
  title: ''
  type: SDKs
  url: packages/bestprice-packages.yml
- group: company
  title: ''
  type: Website
  url: https://bestprice.gr
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/TheBestCo/bestprice-mcp/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/bestprice/security/bestprice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bestprice-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bestprice/mcp/bestprice-mcp.yml
  title: BestPrice Shopping MCP (probed profile)
  type: MCPServer
  url: mcp/bestprice-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bestprice/mcp/bestprice-webmcp.yml
  title: BestPrice WebMCP browser-tab tool surface
  type: WebMCP
  url: mcp/bestprice-webmcp.yml
- group: agent
  href: https://artifacts.apis.io/bestprice/well-known/bestprice-well-known.yml
  title: Probed /.well-known/ index (6 served documents across 2 hosts)
  type: WellKnown
  url: well-known/bestprice-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bestprice/well-known/bestprice-security.txt
  title: security.txt (verbatim, RFC 9116)
  type: SecurityTxt
  url: well-known/bestprice-security.txt
- group: other
  href: https://artifacts.apis.io/bestprice/well-known/bestprice-ard.json
  title: Agentic Resource Discovery manifest (verbatim)
  type: APICatalog
  url: well-known/bestprice-ard.json
- group: agent
  href: https://artifacts.apis.io/bestprice/llms/bestprice-llms.txt
  title: llms.txt (verbatim)
  type: LLMsTxt
  url: llms/bestprice-llms.txt
- group: auth
  href: https://artifacts.apis.io/bestprice/authentication/bestprice-authentication.yml
  title: Authentication profile
  type: Authentication
  url: authentication/bestprice-authentication.yml
- group: design
  href: https://artifacts.apis.io/bestprice/conformance/bestprice-conformance.yml
  title: Standards conformance assertions with evidence
  type: Conformance
  url: conformance/bestprice-conformance.yml
- group: design
  href: https://artifacts.apis.io/bestprice/conventions/bestprice-conventions.yml
  title: Cross-cutting runtime semantics and reversibility
  type: Conventions
  url: conventions/bestprice-conventions.yml
- group: design
  href: https://artifacts.apis.io/bestprice/errors/bestprice-problem-types.yml
  title: Error catalog
  type: ErrorCatalog
  url: errors/bestprice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bestprice/lifecycle/bestprice-lifecycle.yml
  title: Versioning and support lifecycle
  type: Lifecycle
  url: lifecycle/bestprice-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bestprice/changelog/bestprice-changelog.yml
  title: Version history (MCP Registry + extension releases)
  type: ChangeLog
  url: changelog/bestprice-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/bestprice/plans/bestprice-plans-pricing.yml
  title: Plans and pricing (free public, no plans published)
  type: Plans
  url: plans/bestprice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bestprice/rate-limits/bestprice-rate-limits.yml
  title: Rate limits and result caps
  type: RateLimits
  url: rate-limits/bestprice-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/bestprice/packages/bestprice-packages.yml
  title: Distribution and client extension manifests
  type: Packages
  url: packages/bestprice-packages.yml
- group: design
  href: https://artifacts.apis.io/bestprice/components/bestprice-components.yml
  title: MCP Apps UI card
  type: Components
  url: components/bestprice-components.yml
- group: design
  href: https://artifacts.apis.io/bestprice/data-model/bestprice-data-model.yml
  title: Entity graph
  type: DataModel
  url: data-model/bestprice-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bestprice/security/bestprice-vulnerability-disclosure.yml
  title: Vulnerability disclosure program
  type: Security
  url: security/bestprice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bestprice/security/bestprice-vulnerability-disclosure.yml
  title: Vulnerability disclosure detail
  type: VulnerabilityDisclosure
  url: security/bestprice-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/bestprice/skills/_index.yml
  title: Packaged agent skills for the BestPrice MCP tools
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: TheBestCo on GitHub
  type: GitHubOrganization
  url: https://github.com/TheBestCo
- group: build
  title: BestPrice MCP integration repository
  type: GitHubRepository
  url: https://github.com/TheBestCo/bestprice-mcp
- group: start
  title: BestPrice for AI
  type: DeveloperPortal
  url: https://www.bestprice.gr/mcp
- group: docs
  title: BestPrice MCP documentation
  type: Documentation
  url: https://www.bestprice.gr/mcp
- group: company
  title: BestPrice Stories
  type: Blog
  url: https://www.bestprice.gr/stories
- group: operate
  title: BestPrice contact
  type: Support
  url: https://www.bestprice.gr/contact
- group: commercial
  title: Terms of service
  type: TermsOfService
  url: https://www.bestprice.gr/policies/terms
- group: commercial
  title: Privacy policy
  type: PrivacyPolicy
  url: https://www.bestprice.gr/policies/privacy
- group: commercial
  href: https://artifacts.apis.io/bestprice/terms/bestprice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bestprice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bestprice/privacy/bestprice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bestprice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bestprice/eligibility/bestprice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bestprice-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bestprice/data-license/bestprice-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bestprice-data-license.yml
created: '2026-08-27'
description: 'BestPrice.gr is Greece''s largest price-comparison marketplace, run by The Best Company S.A., covering roughly 25.7 million products from about 3,650 merchants and 42,000 manufacturers with hourly merchant-feed refreshes. Its developer surface is not a REST API but a public, keyless, read-only MCP server at https://mcp.bestprice.gr/mcp (server 1.8.1, MCP Registry id gr.bestprice/mcp), exposing four tools - get_shopping_decision (the BestPrice Shopping Brain: recommendations, need-based comparisons and read-only basket plans), search_products, compare_offers and get_price_history - whose JSON Schema 2020-12 input and output contracts are served live and anonymously. Alongside it BestPrice publishes a provider-authored Agent Skill, an APIs.json 0.23 index, an llms.txt, an RFC 9116 security.txt, an Agentic Resource Discovery manifest, an AI catalog, an MCP server card, a stdio bridge for hosts that cannot speak HTTP, and an experimental WebMCP manifest of 16 browser-tab tools.'
finops:
- has_sources: true
  method: derived
  name: BestPrice Agent Commerce Finops
  primary_unit: ''
  service_category: ''
  slug: bestprice-finops
  template: true
image: https://www.bestprice.gr/images/logo.svg
json_schemas:
- name: Bestprice Compare Offers Input
  property_count: 6
  slug: bestprice-compare-offers-input
- name: Bestprice Compare Offers Output
  property_count: 0
  slug: bestprice-compare-offers-output
- name: Bestprice Get Price History Input
  property_count: 2
  slug: bestprice-get-price-history-input
- name: Bestprice Get Price History Output
  property_count: 0
  slug: bestprice-get-price-history-output
- name: Bestprice Get Shopping Decision Input
  property_count: 4
  slug: bestprice-get-shopping-decision-input
- name: Bestprice Get Shopping Decision Output
  property_count: 0
  slug: bestprice-get-shopping-decision-output
- name: Bestprice Search Products Input
  property_count: 8
  slug: bestprice-search-products-input
- name: Bestprice Search Products Output
  property_count: 0
  slug: bestprice-search-products-output
layout: provider
mcp_servers:
- description: Read-only shopping decisions, product search, offers, and price history for Greece.
  name: BestPrice Shopping MCP (probed profile)
  slug: bestprice-agent-commerce
modified: '2026-09-25'
name: BestPrice Agent Commerce
nav: Providers
network: true
overview: 'BestPrice Agent Commerce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shopping, Price Comparison, E-Commerce, Retail, and MCP.


  BestPrice Agent Commerce''s developer surface includes pricing, authentication, changelog, documentation, engineering blog, support, and 35 more developer resources.'
plans:
- name: BestPrice Agent Commerce Plans Pricing
  plan_count: 1
  slug: bestprice-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: BestPrice Agent Commerce Rate Limits
  slug: bestprice-rate-limits
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    base: 44.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.7
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.0
    catalog_earned_first_party: 16.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 64.5
    discoverability: 91.7
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - greece
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 46.7
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bestprice/bestprice-2026-09-02T144927.png
security:
- kind: authentication
  name: BestPrice Agent Commerce Authentication
  slug: bestprice-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BestPrice Agent Commerce Domain Security
  slug: bestprice-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: BestPrice Agent Commerce Vulnerability Disclosure
  slug: bestprice-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: bestprice-best-total-price
  slug: bestprice-best-total-price
  url: https://artifacts.apis.io/bestprice/skills/bestprice-best-total-price.md
- name: bestprice-budget-shortlist
  slug: bestprice-budget-shortlist
  url: https://artifacts.apis.io/bestprice/skills/bestprice-budget-shortlist.md
- name: bestprice-price-timing
  slug: bestprice-price-timing
  url: https://artifacts.apis.io/bestprice/skills/bestprice-price-timing.md
slug: bestprice
tags:
- Shopping
- Price Comparison
- E-Commerce
- Retail
- MCP
- WebMCP
- Agentic Commerce
- Greece
- Product Recommendations
- Shopping Decisions
- Delivered Price
website: https://bestprice.gr
---
