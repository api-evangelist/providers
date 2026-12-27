---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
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
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Jockey Delivery Agentic Access
  operation_count: 22
  slug: jockeyvc-com-agentic-access
  summary_line: 22 operations · 6 acting
api_count: 1
apis:
- baseURL: https://delivery.jockeyvc.com
  baseurl_source: declared
  description: The Address API from Jockey Delivery — 2 operation(s) for address.
  name: Jockey Delivery Address API
  slug: jockeyvc-com-address-api
- baseURL: https://delivery.jockeyvc.com
  baseurl_source: declared
  description: The Checkout API from Jockey Delivery — 2 operation(s) for checkout.
  name: Jockey Delivery Checkout API
  slug: jockeyvc-com-checkout-api
- baseURL: https://delivery.jockeyvc.com
  baseurl_source: declared
  description: The Delivery API from Jockey Delivery — 2 operation(s) for delivery.
  name: Jockey Delivery Delivery API
  slug: jockeyvc-com-delivery-api
- baseURL: https://delivery.jockeyvc.com
  baseurl_source: declared
  description: The Mcp API from Jockey Delivery — 1 operation(s) for mcp.
  name: Jockey Delivery MCP API
  slug: jockeyvc-com-mcp-api
- baseURL: https://delivery.jockeyvc.com
  baseurl_source: declared
  description: The Orders API from Jockey Delivery — 1 operation(s) for orders.
  name: Jockey Delivery Orders API
  slug: jockeyvc-com-orders-api
- baseURL: https://delivery.jockeyvc.com
  baseurl_source: declared
  description: The Products API from Jockey Delivery — 1 operation(s) for products.
  name: Jockey Delivery Products API
  slug: jockeyvc-com-products-api
- baseURL: https://delivery.jockeyvc.com
  baseurl_source: declared
  description: The Search API from Jockey Delivery — 1 operation(s) for search.
  name: Jockey Delivery Search API
  slug: jockeyvc-com-search-api
- baseURL: https://delivery.jockeyvc.com
  baseurl_source: declared
  description: The .well Known API from Jockey Delivery — 1 operation(s) for .well known.
  name: Jockey Delivery .well Known API
  slug: jockeyvc-com-well-known-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/jockeyvc-com/capabilities/jockeyvc-com-capability-edges.yml
  title: Jockey Delivery Business Capability Map
  type: CapabilityMap
  url: capabilities/jockeyvc-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jockeyvc-com/agentic-access/jockeyvc-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jockeyvc-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jockeyvc-com/rules/jockeyvc-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jockeyvc-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/jockeyvc-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jockeyvc-com/errors/jockeyvc-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jockeyvc-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jockeyvc-com/conformance/jockeyvc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jockeyvc-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jockeyvc-com/llms/jockeyvc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jockeyvc-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jockeyvc-com/mcp/jockeyvc-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jockeyvc-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jockeyvc-com/well-known/jockeyvc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jockeyvc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jockeyvc-com/hosts/jockeyvc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jockeyvc-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jockeyvc.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jockeyvc.com/privacy
- group: auth
  href: https://artifacts.apis.io/jockeyvc-com/security/jockeyvc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jockeyvc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://delivery.jockeyvc.com/
created: '2026-11-13'
description: Jockey Delivery provides same‑day local retail delivery in San Antonio, offering customers a wide selection of over 670,000 products from real stores. Shoppers can pick items up at the shelf and have a local courier deliver them for a flat $9.99 fee. The service emphasizes fast, convenient fulfillment and integrates with local merchants to bring in‑store inventory to customers’ doors quickly.
layout: provider
mcp_servers:
- description: Remote MCP server at jockeyvc.com.
  name: Jockey Delivery MCP Server
  slug: jockeyvc-com-mcp-yml
modified: '2026-11-13'
name: Jockey Delivery
nav: Providers
network: true
overview: 'Jockey Delivery publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Address API, Checkout API, Delivery API, and 5 more. Tagged areas include Delivery, E-Commerce, Local Services, Same-Day Delivery, and San Antonio.


  The Jockey Delivery catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Jockey Delivery API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: jockeyvc-com-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.56
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 53.0
    developer_ergonomics: 1.7
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 24.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jockeyvc-com/jockeyvc-com-2026-12-08T221933.png
security:
- kind: domain-security
  name: Jockey Delivery Domain Security
  slug: jockeyvc-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: jockeyvc-com-checkout-flow
  slug: jockeyvc-com-checkout-flow
  url: https://artifacts.apis.io/jockeyvc-com/skills/jockeyvc-com-checkout-flow.md
slug: jockeyvc-com
tags:
- Delivery
- E-Commerce
- Local Services
- Same-Day Delivery
- San Antonio
website: https://delivery.jockeyvc.com/
---
