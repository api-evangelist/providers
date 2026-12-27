---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cofinal Agentic Access
  operation_count: 1
  slug: cofinal-io-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server for a merchant''s Cofinal fulfilment account: orders, stock, inbound shipments, returns, quality holds, disposals, delivery setup and invoices. Agents connect with OAu'
  name: Cofinal MCP Server
  slug: mcp-server
- baseURL: https://cofinal.io
  baseurl_source: declared
  description: The Pricing API from Cofinal, for pricing.
  name: Cofinal Pricing API
  slug: cofinal-io-pricing-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/cofinal-io/agentic-access/cofinal-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cofinal-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cofinal-io/rate-limits/cofinal-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cofinal-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cofinal-io/plans/cofinal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cofinal-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cofinal-io/rules/cofinal-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cofinal-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cofinal-io/json-ld/cofinal-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cofinal-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cofinal-io/vocabulary/cofinal-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cofinal-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cofinal-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cofinal-io/data-model/cofinal-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cofinal-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/cofinal-io/conventions/cofinal-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cofinal-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cofinal-io/conventions/cofinal-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cofinal-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cofinal-io/authentication/cofinal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cofinal-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cofinal-io/scopes/cofinal-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cofinal-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/cofinal-io/lifecycle/cofinal-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cofinal-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cofinal-io/errors/cofinal-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cofinal-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cofinal-io/conformance/cofinal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cofinal-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cofinal-io/overlays/cofinal-io-pricing-quote-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cofinal-io-pricing-quote-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cofinal-io/llms/cofinal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cofinal-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cofinal-io/mcp/cofinal-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cofinal-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cofinal-io/mcp/cofinal-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cofinal-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cofinal-io/well-known/cofinal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cofinal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cofinal-io/hosts/cofinal-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cofinal-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cofinal-io/integrations/cofinal-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cofinal-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/cofinal-io/security/cofinal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofinal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cofinal.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cofinal.io/docs
- group: company
  title: ''
  type: Blog
  url: https://cofinal.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cofinal.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cofinal.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cofinal.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://cofinal.io/create-account?lang=en
- group: start
  title: ''
  type: Login
  url: https://cofinal.io/login?lang=en
- group: operate
  title: ''
  type: Support
  url: https://cofinal.io/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://cofinal.io/auth.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cofinal.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://cofinal.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://cofinal.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://cofinal.io/terms
created: '2026-12-24'
description: Cofinal is a Danish fulfilment warehouse for small Shopify webshops (Cofinal, CVR 41289864, Rødovre, Denmark). Merchants send stock to Cofinal's warehouse, where it is received, quality-checked, stored, picked, packed and shipped via GLS as orders arrive in the merchant's Shopify store, with returns handling and usage-based billing per order, return and storage day. Cofinal publishes an anonymous pricing quote API with an OpenAPI description, an RFC 9727 API catalog, llms.txt with markdown twins of every page, and a remote OAuth-protected MCP server that lets AI agents manage a merchant's orders, stock, inbound shipments, returns and invoices.
image: https://cofinal.io/static/website/brand/og-image.png
json_schemas:
- name: QuoteResponse
  property_count: 5
  slug: cofinal-io-quote-response
jsonld:
- class_count: 4
  name: Cofinal Io Context
  property_count: 17
  slug: cofinal-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at account.cofinal.io over streamable HTTP requiring OAuth; 58 tools listed.
  name: Cofinal MCP server
  slug: io-cofinal-cofinal
modified: '2026-12-24'
name: Cofinal
nav: Providers
network: true
overview: 'Cofinal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Pricing API, and 1 more. Tagged areas include Company, Fulfillment, Warehousing, Logistics, and E-Commerce.


  The Cofinal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cofinal''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, getting-started guide, and 30 more developer resources.'
plans:
- name: Cofinal Plans Pricing
  plan_count: 4
  slug: cofinal-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Cofinal Rate Limits
  slug: cofinal-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Cofinal API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: cofinal-io-rules
scopes:
- name: Cofinal Scopes
  scope_count: 2
  slug: cofinal-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    base: 52.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.08
  coverage:
    artifact_dirs: 27
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Cofinal Authentication
  slug: cofinal-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cofinal Domain Security
  slug: cofinal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: quote-fulfilment-price
  slug: cofinal-io-quote-fulfilment-price
  url: https://artifacts.apis.io/cofinal-io/skills/cofinal-io-quote-fulfilment-price.md
slug: cofinal-io
tags:
- Company
- Fulfillment
- Warehousing
- Logistics
- E-Commerce
- Shopify
- Shipping
- MCP
- Denmark
website: https://cofinal.io/
---
