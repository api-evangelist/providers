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
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API documentation for Kifly, describing endpoints for merchants and agents.
  name: Kifly REST API
  slug: rest
- description: 'Kifly API as documented publicly: 32 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Kifly API
  slug: kifly-ai-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/kifly-ai/capabilities/kifly-ai-capability-edges.yml
  title: Kifly Business Capability Map
  type: CapabilityMap
  url: capabilities/kifly-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/kifly-ai/plans/kifly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kifly-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kifly-ai/rules/kifly-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kifly-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kifly-ai/json-ld/kifly-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kifly-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/kifly-ai/vocabulary/kifly-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kifly-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kifly-ai/data-model/kifly-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kifly-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kifly-ai/authentication/kifly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kifly-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/kifly-ai/errors/kifly-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kifly-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kifly-ai/conformance/kifly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kifly-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kifly-ai/llms/kifly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kifly-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kifly-ai/well-known/kifly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kifly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kifly-ai/hosts/kifly-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kifly-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kifly-ai/vendors/kifly-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kifly-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://kifly.ai/login
- group: auth
  href: https://artifacts.apis.io/kifly-ai/security/kifly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kifly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kifly.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://kifly.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kifly.ai/docs/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://kifly.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: https://kifly.ai/support
- group: commercial
  title: ''
  type: Pricing
  url: https://kifly.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kifly.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kifly.ai/privacy
coverage:
  checked: '2026-11-13'
  detail: Documentation pages exist but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://kifly.ai/docs/rest
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kifly provides a platform that enables merchants to sell products through AI agents such as ChatGPT, Claude, and Gemini. By connecting product catalogs to these large language models, Kifly turns conversational queries into paid orders, handling checkout, payment, and fulfillment. The service offers both a Model Context Protocol (MCP) for seamless agent integration and a REST API for custom implementations, supporting multiple runtimes and providing tools for product search, cart creation, and payment processing.
image: https://kifly.ai/og
json_schemas:
- name: GetApiAgentErrorsResponse
  property_count: 11
  slug: kifly-ai-get-api-agent-errors-response
- name: PostApiUcpRestCatalogSearchRequest
  property_count: 1
  slug: kifly-ai-post-api-ucp-rest-catalog-search-request
jsonld:
- class_count: 2
  name: Kifly Ai Context
  property_count: 12
  slug: kifly-ai-context
layout: provider
modified: '2026-11-13'
name: Kifly
nav: Providers
network: true
overview: 'Kifly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Commerce, Catalog Integration, Shopify, WooCommerce, and Agent Checkout.


  The Kifly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kifly''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 17 more developer resources.'
plans:
- name: Kifly Plans Pricing
  plan_count: 4
  slug: kifly-ai-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Kifly API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 5
  slug: kifly-ai-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    base: 36.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.36
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kifly-ai/kifly-ai-2026-12-08T222741.png
security:
- kind: authentication
  name: Kifly Authentication
  slug: kifly-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Kifly Domain Security
  slug: kifly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kifly-ai
tags:
- AI Commerce
- Catalog Integration
- Shopify
- WooCommerce
- Agent Checkout
- Payments
- AI Agents
website: https://kifly.ai/
---
