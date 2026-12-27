---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: China Marketing AI Agentic Access
  operation_count: 26
  slug: chinamarketing-ai-agentic-access
  summary_line: 26 operations
api_count: 2
apis:
- baseURL: https://api.chinamarketing.ai
  baseurl_source: declared
  description: Pay-per-request REST API at api.chinamarketing.ai for China card spending indicators, flight schedule capacity and passenger estimates, China retail and HS8 import observations, and published CTD evid
  name: China Marketing AI Market Data and Research API
  slug: chinamarketing-ai-market-data-research-api
- description: 'Remote Streamable HTTP MCP server (registry name ai.chinamarketing/intelligence) exposing the same research, retail and imports, spending and flight catalogue as tools: free discovery and listing tool'
  name: China Marketing AI Intelligence MCP
  slug: chinamarketing-ai-intelligence-mcp
- description: Free remote MCP server for searching published China Trading Desk surveys, guides and forecasts on outbound travel and consumers, and reading issued outbound forecasts, in English and Simplified Chine
  name: China Marketing AI Public Intelligence MCP
  slug: chinamarketing-ai-public-intelligence-mcp
- baseURL: https://www.chinamarketing.ai
  baseurl_source: declared
  description: Public read-only search endpoint returning Markdown passages and source URLs from approved public pages on chinamarketing.ai covering products, APTRA research and selected case studies.
  name: China Marketing AI Site Search API
  slug: chinamarketing-ai-site-search-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/chinamarketing-ai/agentic-access/chinamarketing-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chinamarketing-ai-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/chinamarketing-ai/integrations/chinamarketing-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chinamarketing-ai-integration-edges.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.chinamarketing.ai/mcp/trust
- group: commercial
  href: https://artifacts.apis.io/chinamarketing-ai/plans/chinamarketing-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chinamarketing-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chinamarketing-ai/rules/chinamarketing-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/chinamarketing-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/chinamarketing-ai/json-ld/chinamarketing-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chinamarketing-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/chinamarketing-ai/vocabulary/chinamarketing-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chinamarketing-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chinamarketing-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chinamarketing-ai/data-model/chinamarketing-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chinamarketing-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/chinamarketing-ai/conventions/chinamarketing-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chinamarketing-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chinamarketing-ai/authentication/chinamarketing-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chinamarketing-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/chinamarketing-ai/lifecycle/chinamarketing-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chinamarketing-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chinamarketing-ai/errors/chinamarketing-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chinamarketing-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chinamarketing-ai/conformance/chinamarketing-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chinamarketing-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chinamarketing-ai/llms/chinamarketing-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chinamarketing-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/chinamarketing-ai/mcp/chinamarketing-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chinamarketing-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chinamarketing-ai/mcp/chinamarketing-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chinamarketing-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chinamarketing-ai/well-known/chinamarketing-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chinamarketing-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/chinamarketing-ai/hosts/chinamarketing-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chinamarketing-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/chinamarketing-ai/vendors/chinamarketing-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chinamarketing-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chinamarketing-ai/security/chinamarketing-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinamarketing-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chinamarketing.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.chinamarketing.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.chinamarketing.ai/developers/docs
- group: agent
  title: ''
  type: MCP
  url: https://www.chinamarketing.ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chinamarketing.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.chinamarketing.ai/sign-in?returnTo=%2Fapp
- group: start
  title: ''
  type: SignUp
  url: https://www.chinamarketing.ai/app/start-trial
- group: operate
  title: ''
  type: Contact
  url: https://www.chinamarketing.ai/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.chinamarketing.ai/faq
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.chinamarketing.ai/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chinamarketing.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chinamarketing.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/china-marketing-ai
- group: commercial
  href: https://artifacts.apis.io/chinamarketing-ai/terms/chinamarketing-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chinamarketing-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chinamarketing-ai/privacy/chinamarketing-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chinamarketing-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chinamarketing-ai/eligibility/chinamarketing-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chinamarketing-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chinamarketing-ai/ai-preferences/chinamarketing-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chinamarketing-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chinamarketing-ai/data-license/chinamarketing-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chinamarketing-ai-data-license.yml
- group: other
  title: ''
  type: APICatalog
  url: https://www.chinamarketing.ai/.well-known/api-catalog
created: '2026-11-03'
description: China Marketing AI ("China Marketing AI By China Trading Desk") is an intelligence and diagnostic product by China Trading Desk that helps brands, destinations, hospitality groups and commercial teams understand China-facing demand and execution readiness. Its current agent and developer catalogue covers published CTD evidence research, China retail and import indicators, card spending indicators and flight schedule data, served over a pay-per-call REST API and remote MCP servers settled in USDC on Base via x402, alongside a free Public Intelligence MCP for published research and forecasts and a GEO Workspace for testing visibility across Chinese AI engines.
examples:
- key_count: 4
  name: China Marketing AI Brand Visibility Example
  slug: chinamarketing-ai-brand-visibility-example
- key_count: 4
  name: China Marketing AI Destination Demand Example
  slug: chinamarketing-ai-destination-demand-example
- key_count: 4
  name: China Marketing AI Kol Shortlist Example
  slug: chinamarketing-ai-kol-shortlist-example
image: https://www.chinamarketing.ai/CTD_Button.jpg
json_schemas:
- name: Assessment
  property_count: 10
  slug: chinamarketing-ai-assessment
- name: Chinamarketing Ai Brand Visibility Input
  property_count: 0
  slug: chinamarketing-ai-brand-visibility-input
- name: Chinamarketing Ai Brand Visibility Output
  property_count: 0
  slug: chinamarketing-ai-brand-visibility-output
- name: Coverage
  property_count: 6
  slug: chinamarketing-ai-coverage
- name: Chinamarketing Ai Destination Demand Input
  property_count: 0
  slug: chinamarketing-ai-destination-demand-input
- name: Chinamarketing Ai Destination Demand Output
  property_count: 0
  slug: chinamarketing-ai-destination-demand-output
- name: Finding
  property_count: 6
  slug: chinamarketing-ai-finding
- name: Chinamarketing Ai Kol Shortlist Input
  property_count: 0
  slug: chinamarketing-ai-kol-shortlist-input
- name: Chinamarketing Ai Kol Shortlist Output
  property_count: 0
  slug: chinamarketing-ai-kol-shortlist-output
- name: Page
  property_count: 5
  slug: chinamarketing-ai-page
- name: Pending
  property_count: 3
  slug: chinamarketing-ai-pending
- name: Preview
  property_count: 12
  slug: chinamarketing-ai-preview
jsonld:
- class_count: 10
  name: Chinamarketing Ai Context
  property_count: 50
  slug: chinamarketing-ai-context
layout: provider
mcp_servers:
- description: Remote MCP servers for China retail and imports, published CTD evidence research, card spending indicators and flight schedule data. The paid Intelligence server (v1.4.0) offers free discovery tools a
  name: China Marketing AI Intelligence MCP
  slug: china-marketing-ai-intelligence-mcp
modified: '2026-12-17'
name: China Marketing AI
nav: Providers
network: true
overview: 'China Marketing AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Market Data and Research API, Site Search API, and 2 more. Tagged areas include Company, Marketing, China, Generative Engine Optimization, and Market Intelligence.


  The China Marketing AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  China Marketing AI''s developer surface includes authentication, documentation, pricing, signup flow, FAQ, and 35 more developer resources.'
plans:
- name: China Marketing AI Plans Pricing
  plan_count: 22
  slug: chinamarketing-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: China Marketing AI Rate Limits
  slug: chinamarketing-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: China Marketing AI API Rules
  rule_count: 54
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 14
  slug: chinamarketing-ai-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 20.6
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.8
  coverage:
    artifact_dirs: 34
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chinamarketing-ai/chinamarketing-ai-2026-12-08T195938.png
security:
- kind: authentication
  name: China Marketing AI Authentication
  slug: chinamarketing-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: China Marketing AI Domain Security
  slug: chinamarketing-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: china-evidence-research
  slug: chinamarketing-ai-china-research
  url: https://artifacts.apis.io/chinamarketing-ai/skills/chinamarketing-ai-china-research.md
- name: china-trends-lookup
  slug: chinamarketing-ai-china-trends-lookup
  url: https://artifacts.apis.io/chinamarketing-ai/skills/chinamarketing-ai-china-trends-lookup.md
- name: china-flight-demand
  slug: chinamarketing-ai-flight-demand
  url: https://artifacts.apis.io/chinamarketing-ai/skills/chinamarketing-ai-flight-demand.md
- name: china-spending-summary
  slug: chinamarketing-ai-spending-summary
  url: https://artifacts.apis.io/chinamarketing-ai/skills/chinamarketing-ai-spending-summary.md
slug: chinamarketing-ai
tags:
- Company
- Marketing
- China
- Generative Engine Optimization
- Market Intelligence
- MCP
- AI Agents
- Market Data
- x402
website: https://www.chinamarketing.ai/
---
