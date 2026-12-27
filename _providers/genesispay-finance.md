---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 41.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'GenesisPay API as documented publicly: 53 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: GenesisPay API
  slug: genesispay-finance-api
artifact_total: 12
asyncapis:
- description: ''
  name: Genesispay Finance Webhooks
  slug: genesispay-finance-webhooks
common:
- group: other
  href: https://artifacts.apis.io/genesispay-finance/capabilities/genesispay-finance-capability-edges.yml
  title: GenesisPay Business Capability Map
  type: CapabilityMap
  url: capabilities/genesispay-finance-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/genesispay-finance/rules/genesispay-finance-rules.yml
  title: ''
  type: Spectral
  url: rules/genesispay-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/genesispay-finance/json-ld/genesispay-finance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genesispay-finance-context.jsonld
- group: design
  href: https://artifacts.apis.io/genesispay-finance/vocabulary/genesispay-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genesispay-finance-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/genesispay-finance/asyncapi/genesispay-finance-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/genesispay-finance-webhooks.yml
- group: design
  href: https://artifacts.apis.io/genesispay-finance/data-model/genesispay-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genesispay-finance-data-model.yml
- group: design
  href: https://artifacts.apis.io/genesispay-finance/conventions/genesispay-finance-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/genesispay-finance-conventions.yml
- group: design
  href: https://artifacts.apis.io/genesispay-finance/conventions/genesispay-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/genesispay-finance-conventions.yml
- group: auth
  href: https://artifacts.apis.io/genesispay-finance/authentication/genesispay-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genesispay-finance-authentication.yml
- group: design
  href: https://artifacts.apis.io/genesispay-finance/errors/genesispay-finance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genesispay-finance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/genesispay-finance/conformance/genesispay-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genesispay-finance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genesispay-finance/llms/genesispay-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genesispay-finance-llms.txt
- group: agent
  href: https://artifacts.apis.io/genesispay-finance/well-known/genesispay-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genesispay-finance-well-known.yml
- group: other
  href: https://artifacts.apis.io/genesispay-finance/hosts/genesispay-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genesispay-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/genesispay-finance/vendors/genesispay-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genesispay-finance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genesispay.finance/terms
- group: operate
  title: ''
  type: Support
  url: https://genesispay.finance/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genesispay.finance/privacy
- group: start
  title: ''
  type: Login
  url: https://genesispay.finance/login
- group: company
  title: ''
  type: Blog
  url: https://genesispay.finance/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://genesispay.finance/docs/sellers
- group: docs
  title: ''
  type: Documentation
  url: https://dev.genesispay.finance/
- group: auth
  href: https://artifacts.apis.io/genesispay-finance/security/genesispay-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genesispay-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genesispay.finance/
created: '2026-11-09'
description: GenesisPay provides AI‑driven shopping assistance, enabling users to discover and purchase products from supported merchants via AI agents such as ChatGPT or Claude. The platform supports stablecoin payments (USDC, EURC) on Base and other networks, offering non‑custodial checkout, spending limits, and integration with popular e‑commerce platforms like Shopify and WooCommerce. It aims to give users control over AI‑mediated commerce while ensuring secure, transparent transactions.
image: https://genesispay.finance/og/genesispay-og.jpg
json_schemas:
- name: GetApiV1AgentAccountResponse
  property_count: 8
  slug: genesispay-finance-get-api-v1-agent-account-response
- name: PostApiV1FacilitatorSettleResponse
  property_count: 7
  slug: genesispay-finance-post-api-v1-facilitator-settle-response
- name: PostApiV1InvoicesResponse
  property_count: 19
  slug: genesispay-finance-post-api-v1-invoices-response
- name: PostApiV1LinksRequest
  property_count: 12
  slug: genesispay-finance-post-api-v1-links-request
- name: PostApiV1MandatesIdChargesProposeRequest
  property_count: 5
  slug: genesispay-finance-post-api-v1-mandates-id-charges-propose-request
- name: PostApiV1PlansRequest
  property_count: 7
  slug: genesispay-finance-post-api-v1-plans-request
jsonld:
- class_count: 59
  name: Genesispay Finance Context
  property_count: 131
  slug: genesispay-finance-context
layout: provider
modified: '2026-11-09'
name: GenesisPay
nav: Providers
network: true
overview: 'GenesisPay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Payments, E-Commerce, Stablecoins, and Non-custodial.


  The GenesisPay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GenesisPay''s developer surface includes authentication, support, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: GenesisPay API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 3
  slug: genesispay-finance-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 19.5
      score: 17.9
      weight: 0.15
    base: 30.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genesispay-finance/genesispay-finance-2026-12-08T211638.png
security:
- kind: authentication
  name: GenesisPay Authentication
  slug: genesispay-finance-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GenesisPay Domain Security
  slug: genesispay-finance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: genesispay-finance
tags:
- Artificial Intelligence
- Payments
- E-Commerce
- Stablecoins
- Non-custodial
website: https://genesispay.finance/
---
