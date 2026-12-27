---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Comparr Agentic Access
  operation_count: 10
  slug: comparr-fr-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, no auth) advertised in the Comparr llms.txt, exposing the Comparr comparison catalogue to AI agents.
  name: Comparr MCP Server
  slug: comparr-mcp-server
- baseURL: https://www.comparr.fr/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The comparatifs API from Comparr — 2 operation(s) for comparatifs.
  name: Comparr Comparatifs API
  slug: comparr-fr-comparatifs-api
- baseURL: https://www.comparr.fr/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The deals API from Comparr — 1 operation(s) for deals.
  name: Comparr Deals API
  slug: comparr-fr-deals-api
- baseURL: https://www.comparr.fr/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The discovery API from Comparr — 1 operation(s) for discovery.
  name: Comparr Discovery API
  slug: comparr-fr-discovery-api
- baseURL: https://www.comparr.fr/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The products API from Comparr — 2 operation(s) for products.
  name: Comparr Products API
  slug: comparr-fr-products-api
- baseURL: https://www.comparr.fr/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The searches API from Comparr — 2 operation(s) for searches.
  name: Comparr Searches API
  slug: comparr-fr-searches-api
- baseURL: https://www.comparr.fr/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The versus API from Comparr — 2 operation(s) for versus.
  name: Comparr Versus API
  slug: comparr-fr-versus-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/comparr-fr/agentic-access/comparr-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comparr-fr-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/comparr-fr/rate-limits/comparr-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/comparr-fr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/comparr-fr/rules/comparr-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/comparr-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/comparr-fr/vocabulary/comparr-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comparr-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/comparr-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/comparr-fr/conventions/comparr-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/comparr-fr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/comparr-fr/authentication/comparr-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comparr-fr-authentication.yml
- group: operate
  href: https://artifacts.apis.io/comparr-fr/lifecycle/comparr-fr-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/comparr-fr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comparr-fr/lifecycle/comparr-fr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/comparr-fr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comparr-fr/errors/comparr-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/comparr-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/comparr-fr/conformance/comparr-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comparr-fr-conformance.yml
- group: other
  href: https://artifacts.apis.io/comparr-fr/overlays/comparr-fr-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/comparr-fr-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/comparr-fr/llms/comparr-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comparr-fr-llms.txt
- group: build
  href: https://artifacts.apis.io/comparr-fr/mcp/comparr-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/comparr-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/comparr-fr/mcp/comparr-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comparr-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/comparr-fr/well-known/comparr-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comparr-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/comparr-fr/hosts/comparr-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comparr-fr-hosts.yml
- group: build
  href: https://artifacts.apis.io/comparr-fr/integrations/comparr-fr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/comparr-fr-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.comparr.fr/
- group: auth
  href: https://artifacts.apis.io/comparr-fr/security/comparr-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comparr-fr-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.comparr.fr/api/docs
- group: company
  title: ''
  type: Blog
  url: https://www.comparr.fr/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.comparr.fr/conditions-utilisation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.comparr.fr/confidentialite
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.comparr.fr/mentions-legales
- group: commercial
  href: https://artifacts.apis.io/comparr-fr/terms/comparr-fr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comparr-fr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comparr-fr/privacy/comparr-fr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comparr-fr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comparr-fr/eligibility/comparr-fr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comparr-fr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comparr-fr/ai-preferences/comparr-fr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comparr-fr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comparr-fr/data-license/comparr-fr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comparr-fr-data-license.yml
created: '2026-11-04'
description: Comparr (www.comparr.fr) is a French AI-powered product and price comparison site that analyses, ranks and summarises the best products in a category (best budget, best value, best premium) with prices refreshed in real time across merchants such as Amazon, Fnac, Cdiscount, Darty, ManoMano and Back Market, plus verified price-drop deals, head-to-head 'versus' pages and a promo checker. It publishes a public JSON API for AI agents with an OpenAPI 3.1 contract, an MCP server and agent discovery documents. Comparr is the trade name of Sofyan Achalhi EI, a French sole proprietorship (RCS Montpellier 131 538 787) based in Lunel, France.
image: https://www.comparr.fr/og/site/home.png?v=4-20261104
layout: provider
mcp_servers:
- description: Remote MCP server at www.comparr.fr over streamable HTTP; 4 tools listed.
  name: Comparr MCP Server
  slug: comparr
modified: '2026-11-04'
name: Comparr
nav: Providers
network: true
overview: 'Comparr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Comparatifs API, Deals API, Discovery API, and 4 more. Tagged areas include Company, Price Comparison, E-Commerce, Shopping, and Artificial Intelligence.


  The Comparr catalog on APIs.io includes 1 Spectral governance ruleset.


  Comparr''s developer surface includes authentication, documentation, engineering blog, and 27 more developer resources.'
plans:
- name: Comparr Plans Pricing
  plan_count: 0
  slug: comparr-fr-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Comparr Rate Limits
  slug: comparr-fr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Comparr API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: comparr-fr-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.2
  coverage:
    artifact_dirs: 31
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 49.6
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Comparr Authentication
  slug: comparr-fr-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Comparr Domain Security
  slug: comparr-fr-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: comparr-fr-browse-comparisons-and-versus
  slug: comparr-fr-browse-comparisons-and-versus
  url: https://artifacts.apis.io/comparr-fr/skills/comparr-fr-browse-comparisons-and-versus.md
- name: comparr-fr-check-if-price-is-good
  slug: comparr-fr-check-if-price-is-good
  url: https://artifacts.apis.io/comparr-fr/skills/comparr-fr-check-if-price-is-good.md
- name: comparr-fr-compare-products-by-query
  slug: comparr-fr-compare-products-by-query
  url: https://artifacts.apis.io/comparr-fr/skills/comparr-fr-compare-products-by-query.md
slug: comparr-fr
tags:
- Company
- Price Comparison
- E-Commerce
- Shopping
- Artificial Intelligence
- Product Reviews
- AI Agents
- MCP
- France
website: https://www.comparr.fr/
---
