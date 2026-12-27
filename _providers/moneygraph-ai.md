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
  - sandbox
  trial: false
  try_now: false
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
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MoneyGraph.AI API as documented publicly: 40 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: MoneyGraph.AI API
  slug: moneygraph-ai-api
artifact_total: 12
asyncapis:
- description: ''
  name: Moneygraph Ai Webhooks
  slug: moneygraph-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/moneygraph-ai/rules/moneygraph-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/moneygraph-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/moneygraph-ai/json-ld/moneygraph-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moneygraph-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/moneygraph-ai/vocabulary/moneygraph-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moneygraph-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/moneygraph-ai/asyncapi/moneygraph-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moneygraph-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/moneygraph-ai/data-model/moneygraph-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moneygraph-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/moneygraph-ai/conventions/moneygraph-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/moneygraph-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/moneygraph-ai/conventions/moneygraph-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moneygraph-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/moneygraph-ai/sandbox/moneygraph-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/moneygraph-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/moneygraph-ai/authentication/moneygraph-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moneygraph-ai-authentication.yml
- group: build
  href: https://artifacts.apis.io/moneygraph-ai/errors/moneygraph-ai-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/moneygraph-ai-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/moneygraph-ai/conformance/moneygraph-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moneygraph-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/moneygraph-ai/hosts/moneygraph-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moneygraph-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/moneygraph-ai/vendors/moneygraph-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moneygraph-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/moneygraph-ai/packages/moneygraph-ai-packages.yml
  title: ''
  type: Packages
  url: packages/moneygraph-ai-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://moneygraph.ai/signup
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@moneygraph/sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://moneygraph.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moneygraphai
- group: docs
  title: ''
  type: Documentation
  url: https://app.moneygraph.ai/docs/guide/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.moneygraph.ai/user/developers/api-keys
- group: company
  title: ''
  type: Blog
  url: https://moneygraph.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://app.moneygraph.ai/docs/reference/lookups/countries
- group: start
  title: ''
  type: GettingStarted
  url: https://app.moneygraph.ai/docs/reference/customers/mfa-setup
- group: auth
  href: https://artifacts.apis.io/moneygraph-ai/security/moneygraph-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneygraph-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moneygraph.ai
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite documented API reference pages.
  evidence:
  - status: 200
    url: https://app.moneygraph.ai/docs/reference/lookups/countries
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: MoneyGraph.AI provides AI-native financial tools and a payment SDK enabling global payments, payouts, card issuance, and compliance features. The platform offers KYC management, multi‑currency wallets, crypto payouts, and AI integrations for ChatGPT, Claude, and other models. It serves enterprises seeking regulated fintech solutions with banking‑grade security and supports over 107 countries through local rails and automatic FX.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_25yj7h8tt68nvrngbddw4j8bsv/3c7efaccd03112615fe94b853f2bfbb8_1794332131313.png
json_schemas:
- name: GetApiV1AssetsResponse
  property_count: 62
  slug: moneygraph-ai-get-api-v1-assets-response
- name: PostApiV1CustomersRequest
  property_count: 18
  slug: moneygraph-ai-post-api-v1-customers-request
- name: PostApiV1InvoiceInvoiceCreateRequest
  property_count: 22
  slug: moneygraph-ai-post-api-v1-invoice-invoice-create-request
- name: PostApiV1PaymentSessionRequest
  property_count: 19
  slug: moneygraph-ai-post-api-v1-payment-session-request
- name: PutApiV1InvoiceInvoiceUpdateInvoiceidRequest
  property_count: 19
  slug: moneygraph-ai-put-api-v1-invoice-invoice-update-invoiceid-request
- name: PutApiV1InvoiceInvoiceUpdateInvoiceidResponse
  property_count: 26
  slug: moneygraph-ai-put-api-v1-invoice-invoice-update-invoiceid-response
jsonld:
- class_count: 57
  name: Moneygraph Ai Context
  property_count: 141
  slug: moneygraph-ai-context
layout: provider
modified: '2026-11-16'
name: MoneyGraph.AI
nav: Providers
network: true
overview: 'MoneyGraph.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Artificial Intelligence, SDK, and Global.


  The MoneyGraph.AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MoneyGraph.AI''s developer surface includes sandbox, authentication, signup flow, pricing, documentation, engineering blog, API reference, and 18 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: MoneyGraph.AI API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 2
  slug: moneygraph-ai-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 19.5
      score: 10.6
      weight: 0.15
    base: 35.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.33
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 65.1
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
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
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MoneyGraph.AI Authentication
  slug: moneygraph-ai-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: MoneyGraph.AI Domain Security
  slug: moneygraph-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moneygraph-ai
tags:
- Fintech
- Payments
- Artificial Intelligence
- SDK
- Global
website: https://moneygraph.ai
---
