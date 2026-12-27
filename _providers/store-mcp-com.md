---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://store-mcp.com
  baseurl_source: declared
  description: Store MCP API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Store MCP API
  slug: store-mcp-com-api
artifact_total: 6
asyncapis:
- description: ''
  name: Store Mcp Com Webhooks
  slug: store-mcp-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/store-mcp-com/capabilities/store-mcp-com-capability-edges.yml
  title: Store MCP Business Capability Map
  type: CapabilityMap
  url: capabilities/store-mcp-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/store-mcp-com/plans/store-mcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/store-mcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/store-mcp-com/rules/store-mcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/store-mcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/store-mcp-com/vocabulary/store-mcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/store-mcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/store-mcp-com/asyncapi/store-mcp-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/store-mcp-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/store-mcp-com/conventions/store-mcp-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/store-mcp-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/store-mcp-com/conventions/store-mcp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/store-mcp-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/store-mcp-com/authentication/store-mcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/store-mcp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/store-mcp-com/conformance/store-mcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/store-mcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/store-mcp-com/llms/store-mcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/store-mcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/store-mcp-com/well-known/store-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/store-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/store-mcp-com/hosts/store-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/store-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/store-mcp-com/vendors/store-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/store-mcp-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://store-mcp.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://store-mcp.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/store-mcp-com/security/store-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/store-mcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://store-mcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://store-mcp.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://store-mcp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://store-mcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://store-mcp.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://store-mcp.com/support
- group: auth
  href: https://artifacts.apis.io/store-mcp-com/security/store-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/store-mcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://store-mcp.com/
coverage:
  checked: '2026-11-26'
  detail: Documentation is provided as HTML pages without any OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://store-mcp.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Store MCP provides an AI‑powered chat interface that integrates with major e‑commerce platforms such as Shopify, eBay, Square, WooCommerce and Etsy. Sellers can manage orders, listings, inventory and pricing across all stores from a single conversational UI, using tools like ChatGPT, Claude, Codex and other AI assistants. The service offers a free tier for up to 20 stores and paid plans for larger operations, with granular permissions, approval workflows, and data‑privacy controls. Store MCP is operated by Moss Systems LLC and emphasizes secure, auditable AI actions on e‑commerce data.
image: https://store-mcp.com/logo.png?v=2
layout: provider
modified: '2026-11-26'
name: Store MCP
nav: Providers
network: true
overview: 'Store MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Artificial Intelligence, Integration, and Automation.


  The Store MCP catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Store MCP''s developer surface includes authentication, getting-started guide, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: Store MCP Plans Pricing
  plan_count: 4
  slug: store-mcp-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Store MCP API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: store-mcp-com-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 35.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 20.3
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Store MCP Authentication
  slug: store-mcp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Store MCP Domain Security
  slug: store-mcp-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: store-mcp-com
tags:
- Company
- E-Commerce
- Artificial Intelligence
- Integration
- Automation
website: https://store-mcp.com/
---
