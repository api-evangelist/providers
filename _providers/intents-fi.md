---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Intents Checkout providing payment processing for crypto assets.
  name: Intents Checkout API
  slug: intents-checkout-api
- baseURL: https://api.intents.fi
  baseurl_source: declared
  description: Intents Checkout API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Intents Checkout API
  slug: intents-fi-api
artifact_total: 18
asyncapis:
- description: ''
  name: Intents Fi Webhooks
  slug: intents-fi-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/intents-fi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/intents-fi/plans/intents-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intents-fi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intents-fi/rules/intents-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/intents-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/intents-fi/json-ld/intents-fi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intents-fi-context.jsonld
- group: design
  href: https://artifacts.apis.io/intents-fi/vocabulary/intents-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intents-fi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/intents-fi/asyncapi/intents-fi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/intents-fi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/intents-fi/data-model/intents-fi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intents-fi-data-model.yml
- group: operate
  href: https://artifacts.apis.io/intents-fi/changelog/intents-fi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/intents-fi-changelog.yml
- group: design
  href: https://artifacts.apis.io/intents-fi/conventions/intents-fi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/intents-fi-conventions.yml
- group: design
  href: https://artifacts.apis.io/intents-fi/conventions/intents-fi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intents-fi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/intents-fi/authentication/intents-fi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intents-fi-authentication.yml
- group: design
  href: https://artifacts.apis.io/intents-fi/conformance/intents-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intents-fi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intents-fi/llms/intents-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intents-fi-llms.txt
- group: agent
  href: https://artifacts.apis.io/intents-fi/mcp/intents-fi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/intents-fi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/intents-fi/well-known/intents-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intents-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/intents-fi/hosts/intents-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intents-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/intents-fi/vendors/intents-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intents-fi-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@intents-fi/sdk
- group: start
  title: ''
  type: Login
  url: https://dashboard.intents.fi/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.intents.fi</code
- group: auth
  href: https://artifacts.apis.io/intents-fi/security/intents-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intents-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intents.fi
- group: docs
  title: ''
  type: Documentation
  url: https://intents.fi/docs
- group: docs
  title: ''
  type: APIReference
  url: https://intents.fi/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://intents.fi/docs/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://intents.fi/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intents.fi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intents.fi/privacy
- group: operate
  title: ''
  type: Support
  url: https://intents.fi/docs/status
coverage:
  checked: '2026-11-29'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://intents.fi/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Intents Checkout is a non‑custodial crypto payment gateway that enables merchants to accept a wide range of digital assets—including stablecoins, Bitcoin, Ethereum, Solana and thousands of other tokens—through a simple, developer‑friendly API. The platform provides checkout widgets, headless integration, payment links, and cross‑chain routing without ever holding user funds, emphasizing low fees, easy integration, test mode, and AI‑driven checkout experiences for businesses of any size.
image: https://intents.fi/og/index.png
json_schemas:
- name: GetV0CheckoutInvoiceidAgentResponse
  property_count: 3
  slug: intents-fi-get-v0-checkout-invoiceid-agent-response
- name: PostV0CheckoutInvoiceidAgentRequest
  property_count: 4
  slug: intents-fi-post-v0-checkout-invoiceid-agent-request
- name: PostV0CheckoutInvoiceidAgentResponse
  property_count: 2
  slug: intents-fi-post-v0-checkout-invoiceid-agent-response
- name: PostV0CheckoutInvoiceidAttemptsRequest
  property_count: 4
  slug: intents-fi-post-v0-checkout-invoiceid-attempts-request
- name: PostV0InvoicesRequest
  property_count: 6
  slug: intents-fi-post-v0-invoices-request
- name: PostV0QuotesRequest
  property_count: 5
  slug: intents-fi-post-v0-quotes-request
jsonld:
- class_count: 29
  name: Intents Fi Context
  property_count: 32
  slug: intents-fi-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.intents.fi.
  name: Intents Checkout MCP Server
  slug: intents-fi-mcp-yml
modified: '2026-11-29'
name: Intents Checkout
nav: Providers
network: true
overview: 'Intents Checkout is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Cryptocurrency, Checkout, Swap, and Non-custodial.


  The Intents Checkout catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Intents Checkout''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 22 more developer resources.'
plans:
- name: Intents Checkout Plans Pricing
  plan_count: 1
  slug: intents-fi-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Intents Checkout API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: intents-fi-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 43.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.24
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 57.6
    discoverability: 66.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intents-fi/intents-fi-2026-12-08T220927.png
security:
- kind: authentication
  name: Intents Checkout Authentication
  slug: intents-fi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Intents Checkout Domain Security
  slug: intents-fi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: intents-fi-connect-oauth-flow
  slug: intents-fi-connect-oauth-flow
  url: https://artifacts.apis.io/intents-fi/skills/intents-fi-connect-oauth-flow.md
- name: intents-fi-create-and-submit-order
  slug: intents-fi-create-and-submit-order
  url: https://artifacts.apis.io/intents-fi/skills/intents-fi-create-and-submit-order.md
- name: intents-fi-pay-invoice
  slug: intents-fi-pay-invoice
  url: https://artifacts.apis.io/intents-fi/skills/intents-fi-pay-invoice.md
slug: intents-fi
tags:
- Payments
- Cryptocurrency
- Checkout
- Swap
- Non-custodial
- Settlement
- Developer Tools
website: https://intents.fi
---
