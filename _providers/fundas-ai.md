---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: Fundas Agentic Access
  operation_count: 113
  slug: fundas-ai-agentic-access
  summary_line: 113 operations · 41 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP) for Skyread, signed in with OAuth 2.1 or a Bearer API key. Its tools read Skyread's industry knowledge graph, briefings, local data and site screens, and create, li
  name: Skyread MCP Server
  slug: skyread-mcp
- description: Hosted remote MCP server (OAuth 2.1) for Deepread on BigCommerce. Lets an AI assistant read Deepread's analysis of the merchant's own store (churn risk, customer value, reorders, upsell, revenue and p
  name: Deepread MCP Server
  slug: deepread-mcp
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Account API from Fundas, for account.
  name: Fundas Account API
  slug: fundas-ai-account-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Alerts API from Fundas, for alerts.
  name: Fundas Alerts API
  slug: fundas-ai-alerts-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Answers API from Fundas, for answers.
  name: Fundas Answers API
  slug: fundas-ai-answers-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Any metric API from Fundas, for any metric.
  name: Fundas Any metric API
  slug: fundas-ai-any-metric-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Delta loads API from Fundas, for delta loads.
  name: Fundas Delta loads API
  slug: fundas-ai-delta-loads-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Freight & supply chains API from Fundas, for freight & supply chains.
  name: Fundas Freight & supply chains API
  slug: fundas-ai-freight-supply-chains-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Housing & construction API from Fundas, for housing & construction.
  name: Fundas Housing & construction API
  slug: fundas-ai-housing-construction-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The MCP API from Fundas, for mcp.
  name: Fundas MCP API
  slug: fundas-ai-mcp-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Metadata API from Fundas, for metadata.
  name: Fundas Metadata API
  slug: fundas-ai-metadata-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Public companies API from Fundas, for public companies.
  name: Fundas Public companies API
  slug: fundas-ai-public-companies-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Query API from Fundas, for query.
  name: Fundas Query API
  slug: fundas-ai-query-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Restaurants & food API from Fundas, for restaurants & food.
  name: Fundas Restaurants & food API
  slug: fundas-ai-restaurants-food-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Retail & e-commerce API from Fundas, for retail & e-commerce.
  name: Fundas Retail & e-commerce API
  slug: fundas-ai-retail-e-commerce-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Small business loans API from Fundas, for small business loans.
  name: Fundas Small business loans API
  slug: fundas-ai-small-business-loans-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The Travel & tourism API from Fundas, for travel & tourism.
  name: Fundas Travel & tourism API
  slug: fundas-ai-travel-tourism-api
- baseURL: https://skyread.fundas.ai
  baseurl_source: declared
  description: The World economy API from Fundas, for world economy.
  name: Fundas World economy API
  slug: fundas-ai-world-economy-api
artifact_total: 39
common:
- group: agent
  href: https://artifacts.apis.io/fundas-ai/agentic-access/fundas-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fundas-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fundas-ai/plans/fundas-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fundas-ai-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/fundas-ai/plans/fundas-ai-deepread-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fundas-ai-deepread-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fundas-ai/rules/fundas-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fundas-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fundas-ai/json-ld/fundas-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fundas-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fundas-ai/vocabulary/fundas-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fundas-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fundas-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fundas-ai/data-model/fundas-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fundas-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/fundas-ai/conventions/fundas-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fundas-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fundas-ai/authentication/fundas-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fundas-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fundas-ai/scopes/fundas-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fundas-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/fundas-ai/lifecycle/fundas-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fundas-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fundas-ai/lifecycle/fundas-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fundas-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fundas-ai/errors/fundas-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fundas-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fundas-ai/conformance/fundas-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fundas-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/fundas-ai/overlays/fundas-ai-skyread-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fundas-ai-skyread-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fundas-ai/llms/fundas-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundas-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/fundas-ai/mcp/fundas-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fundas-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fundas-ai/mcp/fundas-ai-deepread-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fundas-ai-deepread-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fundas-ai/well-known/fundas-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fundas-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fundas-ai/hosts/fundas-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fundas-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/fundas-ai/integrations/fundas-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fundas-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fundas-ai/vendors/fundas-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fundas-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.fundas.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://skyread.fundas.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://skyread.fundas.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://skyread.fundas.ai/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://skyread.fundas.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://skyread.fundas.ai/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FundasAI
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fundas.ai/privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fundas.ai/skyread-privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fundas.ai/terms-conditions
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fundas.ai/skyread-terms
- group: company
  title: ''
  type: About
  url: https://www.fundas.ai/about
- group: auth
  href: https://artifacts.apis.io/fundas-ai/security/fundas-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundas-ai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.fundas.ai/skyread-privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.fundas.ai/skyread-privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.fundas.ai/skyread-privacy
created: '2026-12-24'
description: 'Fundas (Fundas LLC, San Francisco) builds data products for operators and their AI assistants. Deepread is customer intelligence for Shopify and BigCommerce stores: it reads order history to predict churn risk, lifetime value and reorder timing, activates storefront recommendations and Klaviyo or Mailchimp emails, and exposes a hosted OAuth MCP server. Skyread is a subscription industry-analyst service over sourced official US public data (BLS, BEA, Census, Federal Reserve, EIA, USDA, SEC) with a REST API, read-only SQL, alerts and a remote MCP server.'
json_schemas:
- name: AlertCreate
  property_count: 8
  slug: fundas-ai-alert-create
- name: AuditDispute
  property_count: 9
  slug: fundas-ai-audit-dispute
- name: CheckoutRequest
  property_count: 9
  slug: fundas-ai-checkout-request
- name: LookalikeBody
  property_count: 10
  slug: fundas-ai-lookalike-body
- name: TradeAreaBody
  property_count: 7
  slug: fundas-ai-trade-area-body
- name: WhatIf
  property_count: 4
  slug: fundas-ai-what-if
jsonld:
- class_count: 33
  name: Fundas Ai Context
  property_count: 72
  slug: fundas-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at riseiq-bigcommerce-production.up.railway.app over streamable HTTP requiring OAuth; 137 tools listed.
  name: Deepread MCP Server
  slug: ai-fundas-deepread
- description: Remote MCP server at skyread.fundas.ai over streamable HTTP requiring OAuth; 31 tools listed.
  name: Skyread MCP Server
  slug: ai-fundas-skyread
modified: '2026-12-24'
name: Fundas
nav: Providers
network: true
overview: 'Fundas publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Alerts API, Answers API, and 15 more. Tagged areas include Company, Customer Intelligence, E-Commerce, Economic Data, and Public Data.


  The Fundas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fundas'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Fundas Deepread Plans Pricing
  plan_count: 3
  slug: fundas-ai-deepread-plans-pricing
- name: Fundas Plans Pricing
  plan_count: 2
  slug: fundas-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Fundas Rate Limits
  slug: fundas-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Fundas API Rules
  rule_count: 45
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 6
  slug: fundas-ai-rules
scopes:
- name: Fundas Scopes
  scope_count: 6
  slug: fundas-ai-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.2
      facet: regulatory
      mean: 13.3
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.2
    developer_ergonomics: 41.3
    discoverability: 81.7
    operational_transparency: 11.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fundas Authentication
  slug: fundas-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Fundas Domain Security
  slug: fundas-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: skyread-industry-briefing
  slug: fundas-ai-skyread-industry-briefing
  url: https://artifacts.apis.io/fundas-ai/skills/fundas-ai-skyread-industry-briefing.md
- name: skyread-local-market-profile
  slug: fundas-ai-skyread-local-market-profile
  url: https://artifacts.apis.io/fundas-ai/skills/fundas-ai-skyread-local-market-profile.md
- name: skyread-site-screen
  slug: fundas-ai-skyread-site-screen
  url: https://artifacts.apis.io/fundas-ai/skills/fundas-ai-skyread-site-screen.md
- name: skyread-supplier-price-check
  slug: fundas-ai-skyread-supplier-price-check
  url: https://artifacts.apis.io/fundas-ai/skills/fundas-ai-skyread-supplier-price-check.md
slug: fundas-ai
tags:
- Company
- Customer Intelligence
- E-Commerce
- Economic Data
- Public Data
- MCP
- Shopify
- BigCommerce
- Site Selection
- AI Agents
website: https://www.fundas.ai/
---
