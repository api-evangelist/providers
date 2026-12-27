---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 310
  human_in_the_loop: 1
  name: PubFi Agentic Access
  operation_count: 1568
  slug: pubfi-ai-agentic-access
  summary_line: 1568 operations · 310 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The account_routes API from PubFi — 12 operation(s) for account_routes.
  name: PubFi Account Routes API
  slug: pubfi-ai-account-routes-api
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The capabilities API from PubFi — 2 operation(s) for capabilities.
  name: PubFi Capabilities API
  slug: pubfi-ai-capabilities-api
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The credit_auto_reload_routes API from PubFi — 3 operation(s) for credit_auto_reload_routes.
  name: PubFi Credit Auto Reload Routes API
  slug: pubfi-ai-credit-auto-reload-routes-api
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The docs API from PubFi — 2 operation(s) for docs.
  name: PubFi Docs API
  slug: pubfi-ai-docs-api
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The health API from PubFi — 3 operation(s) for health.
  name: PubFi Health API
  slug: pubfi-ai-health-api
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The mcp API from PubFi — 5 operation(s) for mcp.
  name: PubFi MCP API
  slug: pubfi-ai-mcp-api
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The operation_pricing_inventory API from PubFi — 1 operation(s) for operation_pricing_inventory.
  name: PubFi Operation Pricing Inventory API
  slug: pubfi-ai-operation-pricing-inventory-api
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The Registry v2 API from PubFi — 1524 operation(s) for registry v2.
  name: PubFi Registry v2 API
  slug: pubfi-ai-registry-v2-api
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The status::routes API from PubFi — 5 operation(s) for status::routes.
  name: PubFi Status::routes API
  slug: pubfi-ai-status-routes-api
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The usage_corrections API from PubFi — 1 operation(s) for usage_corrections.
  name: PubFi Usage Corrections API
  slug: pubfi-ai-usage-corrections-api
- baseURL: https://api.pubfi.ai
  baseurl_source: declared
  description: The x402_offer_receipt API from PubFi — 1 operation(s) for x402_offer_receipt.
  name: PubFi X402 Offer Receipt API
  slug: pubfi-ai-x402-offer-receipt-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/pubfi-ai/capabilities/pubfi-ai-capability-edges.yml
  title: PubFi Business Capability Map
  type: CapabilityMap
  url: capabilities/pubfi-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pubfi-ai/agentic-access/pubfi-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pubfi-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pubfi-ai/rules/pubfi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pubfi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pubfi-ai/json-ld/pubfi-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pubfi-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pubfi-ai/vocabulary/pubfi-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pubfi-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pubfi-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pubfi-ai/data-model/pubfi-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pubfi-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/pubfi-ai/conventions/pubfi-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pubfi-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/pubfi-ai/conventions/pubfi-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pubfi-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pubfi-ai/authentication/pubfi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pubfi-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/pubfi-ai/errors/pubfi-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pubfi-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pubfi-ai/conformance/pubfi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pubfi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pubfi-ai/llms/pubfi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pubfi-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pubfi-ai/well-known/pubfi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pubfi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pubfi-ai/hosts/pubfi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pubfi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pubfi-ai/vendors/pubfi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pubfi-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pubfi-ai/security/pubfi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pubfi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pubfi.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pubfi.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pubfi.ai
- group: docs
  title: ''
  type: APIReference
  url: https://api.pubfi.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pubfi.ai/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://pubfi.ai/blog
- group: start
  title: ''
  type: Login
  url: https://pubfi.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://pubfi.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pubfi.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://pubfi.ai/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pubfi.ai/terms-of-service
created: '2026-11-22'
description: PubFi provides an agent‑native crypto data layer that aggregates governance, market, and on‑chain analytics across dozens of blockchains. It offers a unified API for AI agents and applications to discover, query, and act on crypto data, with built‑in support for payment‑ready routes, scoped API keys, and customizable data pipelines. The platform includes a public discovery index, developer portal, and extensive documentation, enabling rapid integration of DeFi, market, and governance data into agent workflows.
image: https://pubfi.ai/og-cover-v2.png
json_schemas:
- name: pubfi_source_0e2b24f2b7028955ec7e22cf439979e5f981f2313cf1fc77188c8bccc34e07fc_BakerRewards
  property_count: 80
  slug: pubfi-ai-pubfi-source-0e2b24f2b7028955ec7e22cf439979e5f981f2313cf1fc77188c8bccc34e07fc-baker-rewards
- name: pubfi_source_0e2b24f2b7028955ec7e22cf439979e5f981f2313cf1fc77188c8bccc34e07fc_Block
  property_count: 78
  slug: pubfi-ai-pubfi-source-0e2b24f2b7028955ec7e22cf439979e5f981f2313cf1fc77188c8bccc34e07fc-block
- name: pubfi_source_0e2b24f2b7028955ec7e22cf439979e5f981f2313cf1fc77188c8bccc34e07fc_Delegate
  property_count: 106
  slug: pubfi-ai-pubfi-source-0e2b24f2b7028955ec7e22cf439979e5f981f2313cf1fc77188c8bccc34e07fc-delegate
- name: TransactionResponse
  property_count: 38
  slug: pubfi-ai-pubfi-source-4e7252e0c92629f5a1e840f8620b89988efd9c1ac14cc5402ee83bcc36890923-transaction-response
- name: Transaction
  property_count: 38
  slug: pubfi-ai-pubfi-source-4e7252e0c92629f5a1e840f8620b89988efd9c1ac14cc5402ee83bcc36890923-transaction
- name: UserOperation
  property_count: 38
  slug: pubfi-ai-pubfi-source-4e7252e0c92629f5a1e840f8620b89988efd9c1ac14cc5402ee83bcc36890923-user-operation
jsonld:
- class_count: 120
  name: Pubfi Ai Context
  property_count: 412
  slug: pubfi-ai-context
layout: provider
modified: '2026-11-22'
name: PubFi
nav: Providers
network: true
overview: 'PubFi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account Routes API, Capabilities API, Credit Auto Reload Routes API, and 8 more. Tagged areas include Cryptocurrency, Data, Artificial Intelligence, and Agent-Native.


  The PubFi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PubFi''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 22 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: PubFi API Rules
  rule_count: 65
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 20
  slug: pubfi-ai-rules
score:
  band: developing
  composite: 46.3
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
    base: 46.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.33
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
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
  name: PubFi Authentication
  slug: pubfi-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PubFi Domain Security
  slug: pubfi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: pubfi-ai-account-routes-list-keys
  slug: pubfi-ai-account-routes-list-keys
  url: https://artifacts.apis.io/pubfi-ai/skills/pubfi-ai-account-routes-list-keys.md
- name: pubfi-ai-credit-auto-reload-management
  slug: pubfi-ai-credit-auto-reload-management
  url: https://artifacts.apis.io/pubfi-ai/skills/pubfi-ai-credit-auto-reload-management.md
- name: pubfi-ai-get-chain-info
  slug: pubfi-ai-get-chain-info
  url: https://artifacts.apis.io/pubfi-ai/skills/pubfi-ai-get-chain-info.md
- name: pubfi-ai-mcp-execute
  slug: pubfi-ai-mcp-execute
  url: https://artifacts.apis.io/pubfi-ai/skills/pubfi-ai-mcp-execute.md
- name: pubfi-ai-status-sweep
  slug: pubfi-ai-status-sweep
  url: https://artifacts.apis.io/pubfi-ai/skills/pubfi-ai-status-sweep.md
slug: pubfi-ai
tags:
- Cryptocurrency
- Data
- Artificial Intelligence
- Agent-Native
website: https://pubfi.ai/
---
