---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 136
  human_in_the_loop: 0
  name: Shveik Agentic Access
  operation_count: 147
  slug: shveik-agentic-access
  summary_line: 147 operations · 136 acting
api_count: 13
apis:
- baseURL: https://agdata.shveik.dev/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Free, unpaid API metadata.
  name: shveik Discovery API
  slug: shveik-discovery-api
- baseURL: https://agdata.shveik.dev/v1
  baseurl_source: declared
  description: Synchronous data retrieval; each request completes in the HTTP response.
  name: shveik Scraping API
  slug: shveik-scraping-api
- baseURL: https://agdata.shveik.dev/v1
  baseurl_source: declared
  description: Browser session purchases and authenticated operations
  name: Shveik Browser API
  slug: shveik-browser-api
artifact_total: 20
common:
- group: auth
  href: https://artifacts.apis.io/shveik/well-known/shveik-agosint-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shveik-agosint-security.txt
- group: auth
  href: https://artifacts.apis.io/shveik/well-known/shveik-agbrowser-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shveik-agbrowser-security.txt
- group: other
  href: https://artifacts.apis.io/shveik/vendors/shveik-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shveik-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/shveik/finops/shveik-finops.yml
  title: ''
  type: FinOps
  url: finops/shveik-finops.yml
- group: agent
  href: https://artifacts.apis.io/shveik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/shveik/well-known/shveik-agvps-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shveik-agvps-security.txt
- group: auth
  href: https://artifacts.apis.io/shveik/well-known/shveik-agproxy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shveik-agproxy-security.txt
- group: auth
  href: https://artifacts.apis.io/shveik/well-known/shveik-agpay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shveik-agpay-security.txt
- group: auth
  href: https://artifacts.apis.io/shveik/well-known/shveik-agmail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shveik-agmail-security.txt
- group: auth
  href: https://artifacts.apis.io/shveik/well-known/shveik-agdata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shveik-agdata-security.txt
- group: build
  href: https://artifacts.apis.io/shveik/integrations/shveik-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/shveik-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shveik/capabilities/shveik-capability-edges.yml
  title: shveik Business Capability Map
  type: CapabilityMap
  url: capabilities/shveik-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://agdata.shveik.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://agproxy.shveik.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://agvps.shveik.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://agmail.shveik.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://agpay.shveik.dev/mcp
- group: agent
  title: dev.shveik/agbrowser
  type: MCPServer
  url: https://agbrowser.shveik.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://agosint.shveik.dev/mcp
- group: agent
  title: shveik agent-kit (provider-published client skills)
  type: AgentSkill
  url: https://github.com/shveik-dev/agent-kit
- group: operate
  href: https://artifacts.apis.io/shveik/rate-limits/shveik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shveik-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/shveik/agentic-access/shveik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shveik-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shveik/plans/shveik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shveik-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shveik/rules/shveik-rules.yml
  title: ''
  type: Spectral
  url: rules/shveik-rules.yml
- group: design
  href: https://artifacts.apis.io/shveik/json-ld/shveik-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shveik-context.jsonld
- group: design
  href: https://artifacts.apis.io/shveik/vocabulary/shveik-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shveik-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shveik/data-model/shveik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shveik-data-model.yml
- group: design
  href: https://artifacts.apis.io/shveik/conventions/shveik-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shveik-conventions.yml
- group: design
  href: https://artifacts.apis.io/shveik/conventions/shveik-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shveik-conventions.yml
- group: design
  href: https://artifacts.apis.io/shveik/errors/shveik-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shveik-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shveik/conformance/shveik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shveik-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shveik/llms/shveik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shveik-llms.txt
- group: other
  href: https://artifacts.apis.io/shveik/a2a/shveik-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shveik-a2a.yml
- group: agent
  href: https://artifacts.apis.io/shveik/well-known/shveik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shveik-well-known.yml
- group: other
  href: https://artifacts.apis.io/shveik/hosts/shveik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shveik-hosts.yml
- group: auth
  href: https://artifacts.apis.io/shveik/authentication/shveik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shveik-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shveik/security/shveik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shveik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shveik.dev
- group: docs
  title: ''
  type: Documentation
  url: https://agdata.shveik.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://agdata.shveik.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agdata.shveik.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agdata.shveik.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://agdata.shveik.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.shveik.dev
- group: docs
  title: ''
  type: APIReference
  url: https://agdata.shveik.dev/docs
- group: commercial
  href: https://artifacts.apis.io/shveik/terms/shveik-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shveik-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shveik/privacy/shveik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shveik-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agdata.shveik.dev/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-09'
  detail: agmail.shveik.dev does not provide an OpenAPI spec despite having documentation.
  evidence:
  - status: 0
    url: https://agmail.shveik.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-09'
description: Shveik (operator https://shveik.dev) crafts quality software and runs a family of pay-per-call APIs for AI agents, billed in stablecoins via x402 and MPP on Base, with no account or subscription. Products include agdata (web data extraction), agproxy (residential proxy packs), agvps (monthly Linux servers), agmail (hourly email inboxes with OTP extraction), agpay (escrow-style holds between agents), agbrowser (hosted browser sessions for AI agents -- navigate, interact, read pages and take screenshots; sessions bought via x402 or MPP, browser operations use private session credentials) and agosint (company and domain due diligence from official registers, LEI, VAT, sanctions lists and domain records). Each product publishes an OpenAPI 3.1 contract and a remote MCP server.
finops:
- has_sources: true
  method: derived
  name: Shveik Finops
  primary_unit: ''
  service_category: ''
  slug: shveik-finops
  template: true
json_schemas:
- name: Error
  property_count: 2
  slug: shveik-error
jsonld:
- class_count: 1
  name: Shveik Context
  property_count: 2
  slug: shveik-context
layout: provider
mcp_servers:
- description: ''
  name: Shveik MCP Server
  slug: mcp
- description: ''
  name: Shveik MCP Server
  slug: mcp-2
- description: ''
  name: Shveik MCP Server
  slug: mcp-3
- description: ''
  name: Shveik MCP Server
  slug: mcp-4
- description: ''
  name: Shveik MCP Server
  slug: mcp-5
- description: ''
  name: dev.shveik/agbrowser
  slug: dev-shveik-agbrowser
- description: ''
  name: Shveik MCP Server
  slug: mcp-6
modified: '2026-11-09'
name: Shveik
nav: Providers
network: true
overview: 'Shveik publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Discovery API, Scraping API, and Browser API. Tagged areas include Company, AI Agents, x402, Web Scraping, and Proxies.


  The Shveik catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shveik''s developer surface includes authentication, documentation, pricing, support, engineering blog, API reference, and 42 more developer resources.'
plans:
- name: Shveik Plans Pricing
  plan_count: 1
  slug: shveik-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Shveik Rate Limits
  slug: shveik-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Shveik API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: shveik-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.85
  coverage:
    artifact_dirs: 36
    catalog_earned: 70.2
    catalog_earned_first_party: 16.0
    catalog_gap: 44.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 35.5
    discoverability: 86.7
    operational_transparency: 28.6
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 66.7
      derived: 0
      marker_coverage: 33.3
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shveik/shveik-2026-10-11T125832.png
security:
- kind: authentication
  name: Shveik Authentication
  slug: shveik-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Shveik Domain Security
  slug: shveik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: shveik-scrape-amazon-product-and-reviews
  slug: shveik-scrape-amazon-product-and-reviews
  url: https://artifacts.apis.io/shveik/skills/shveik-scrape-amazon-product-and-reviews.md
slug: shveik
tags:
- Company
- AI Agents
- x402
- Web Scraping
- Proxies
- Email
- VPS
- Escrow
- MCP
- Stablecoins
website: https://shveik.dev
---
