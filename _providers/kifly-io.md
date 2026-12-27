---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The HTTP surface behind every Kifly integration, supporting search, store lookups, carts, payment links, order status, and checkout management.
  name: Kifly REST API
  slug: kifly-rest-api
- baseURL: https://kifly.ai
  baseurl_source: declared
  description: Kifly — Agentic Commerce & Payments API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Kifly — Agentic Commerce & Payments API
  slug: kifly-io-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/kifly-io/plans/kifly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kifly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kifly-io/rules/kifly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kifly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kifly-io/json-ld/kifly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kifly-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kifly-io/vocabulary/kifly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kifly-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kifly-io/data-model/kifly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kifly-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/kifly-io/conventions/kifly-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kifly-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/kifly-io/conventions/kifly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kifly-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kifly-io/authentication/kifly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kifly-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/kifly-io/conformance/kifly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kifly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kifly-io/llms/kifly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kifly-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kifly-io/mcp/kifly-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kifly-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/kifly-io/hosts/kifly-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kifly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kifly-io/vendors/kifly-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kifly-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kifly.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://kifly.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kifly.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kifly.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://kifly.ai/news
- group: start
  title: ''
  type: Login
  url: https://kifly.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://kifly.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://kifly.ai/docs/autonomous-agent-quickstart
- group: auth
  href: https://artifacts.apis.io/kifly-io/scopes/kifly-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kifly-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/kifly-io/security/kifly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kifly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kifly.io/
coverage:
  checked: '2026-12-25'
  detail: No OpenAPI or other machine‑readable contract was found; only HTML docs are provided.
  evidence:
  - status: 404
    url: https://kifly.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Kifly enables merchants to sell products inside AI assistants like ChatGPT, Claude, Gemini, and Muse. It offers an open commerce network where AI agents can search a catalog, build carts, and generate payment links. No API key is required for basic operations, and OAuth 2.1 or email code verification unlocks advanced features. Supported platforms include Shopify, WooCommerce, and custom feeds, providing AI‑referenced revenue for each sale.
image: https://kifly.ai/og
json_schemas:
- name: GetApiAgentErrorsResponse
  property_count: 6
  slug: kifly-io-get-api-agent-errors-response
- name: PostApiAgentOperatorsHostsRequestRequest
  property_count: 2
  slug: kifly-io-post-api-agent-operators-hosts-request-request
- name: PostApiAgentPaymentLinkRequest
  property_count: 1
  slug: kifly-io-post-api-agent-payment-link-request
- name: PostCatalogLookupRequest
  property_count: 1
  slug: kifly-io-post-catalog-lookup-request
- name: PostCatalogProductRequest
  property_count: 1
  slug: kifly-io-post-catalog-product-request
- name: PutCartsIdRequest
  property_count: 1
  slug: kifly-io-put-carts-id-request
jsonld:
- class_count: 10
  name: Kifly Io Context
  property_count: 13
  slug: kifly-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at kifly.ai.
  name: Kifly — Agentic Commerce & Payments MCP Server
  slug: kifly-io-mcp-yml
modified: '2026-12-25'
name: Kifly — Agentic Commerce & Payments
nav: Providers
network: true
overview: 'Kifly — Agentic Commerce & Payments is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, AI Checkout, E‑commerce Integration, and Merchant Tools.


  The Kifly — Agentic Commerce & Payments catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kifly — Agentic Commerce & Payments'' developer surface includes authentication, support, pricing, documentation, getting-started guide, and 19 more developer resources.'
plans:
- name: Kifly — Agentic Commerce & Payments Plans Pricing
  plan_count: 4
  slug: kifly-io-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Kifly — Agentic Commerce & Payments API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: kifly-io-rules
scopes:
- name: Kifly — Agentic Commerce & Payments Scopes
  scope_count: 1
  slug: kifly-io-scopes
  summary_line: 1 scope · clientCredentials/authorizationCode
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 36.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 37.2
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Kifly — Agentic Commerce & Payments Authentication
  slug: kifly-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Kifly — Agentic Commerce & Payments Domain Security
  slug: kifly-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kifly-io
tags:
- Payments
- AI Checkout
- E‑commerce Integration
- Merchant Tools
website: https://kifly.io/
---
