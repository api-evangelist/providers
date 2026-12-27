---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Plastiq Agentic Access
  operation_count: 26
  slug: plastiq-agentic-access
  summary_line: 26 operations · 13 acting
api_count: 1
apis:
- baseURL: https://connect.plastiq.com/api
  baseurl_source: declared
  description: The Billers API from Plastiq, for billers.
  name: Plastiq Billers API
  slug: plastiq-billers-api
- baseURL: https://connect.plastiq.com/api
  baseurl_source: declared
  description: The Categories API from Plastiq, for categories.
  name: Plastiq Categories API
  slug: plastiq-categories-api
- baseURL: https://connect.plastiq.com/api
  baseurl_source: declared
  description: The ClientSecrets API from Plastiq, for clientsecrets.
  name: Plastiq Client Secrets API
  slug: plastiq-clientsecrets-api
- baseURL: https://connect.plastiq.com/api
  baseurl_source: declared
  description: The Documents API from Plastiq, for documents.
  name: Plastiq Documents API
  slug: plastiq-documents-api
- baseURL: https://connect.plastiq.com/api
  baseurl_source: declared
  description: The Payers API from Plastiq, for payers.
  name: Plastiq Payers API
  slug: plastiq-payers-api
- baseURL: https://connect.plastiq.com/api
  baseurl_source: declared
  description: The Payment Methods API from Plastiq, for payment methods.
  name: Plastiq Payment Methods API
  slug: plastiq-payment-methods-api
- baseURL: https://connect.plastiq.com/api
  baseurl_source: declared
  description: The Payments API from Plastiq, for payments.
  name: Plastiq Payments API
  slug: plastiq-payments-api
- baseURL: https://connect.plastiq.com/api
  baseurl_source: declared
  description: The recipient is the party (usually a business) to whom funds are sent. This is usually a business address or bank account.
  name: Plastiq Recipients API
  slug: plastiq-recipients-api
- baseURL: https://connect.plastiq.com/api
  baseurl_source: declared
  description: The Webhooks Notifications API from Plastiq, for webhooks notifications.
  name: Plastiq Webhooks Notifications API
  slug: plastiq-webhooks-notifications-api
artifact_total: 22
asyncapis:
- description: ''
  name: Plastiq Webhooks
  slug: plastiq-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/plastiq/agentic-access/plastiq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plastiq-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/plastiq/rate-limits/plastiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plastiq-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/plastiq/rules/plastiq-rules.yml
  title: ''
  type: Spectral
  url: rules/plastiq-rules.yml
- group: design
  href: https://artifacts.apis.io/plastiq/json-ld/plastiq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plastiq-context.jsonld
- group: design
  href: https://artifacts.apis.io/plastiq/vocabulary/plastiq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plastiq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plastiq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plastiq/asyncapi/plastiq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/plastiq-webhooks.yml
- group: design
  href: https://artifacts.apis.io/plastiq/data-model/plastiq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plastiq-data-model.yml
- group: design
  href: https://artifacts.apis.io/plastiq/conventions/plastiq-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plastiq-conventions.yml
- group: design
  href: https://artifacts.apis.io/plastiq/conventions/plastiq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plastiq-conventions.yml
- group: start
  href: https://artifacts.apis.io/plastiq/sandbox/plastiq-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/plastiq-sandbox.yml
- group: build
  href: https://artifacts.apis.io/plastiq/errors/plastiq-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/plastiq-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/plastiq/errors/plastiq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plastiq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plastiq/conformance/plastiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plastiq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plastiq/llms/plastiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plastiq-llms.txt
- group: agent
  href: https://artifacts.apis.io/plastiq/well-known/plastiq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plastiq-well-known.yml
- group: other
  href: https://artifacts.apis.io/plastiq/hosts/plastiq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plastiq-hosts.yml
- group: other
  href: https://artifacts.apis.io/plastiq/vendors/plastiq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plastiq-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.plastiq.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://plastiq.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://plastiq.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.developer.plastiq.com/docs/setup
- group: auth
  href: https://artifacts.apis.io/plastiq/authentication/plastiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plastiq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plastiq/security/plastiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plastiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plastiq.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developer.plastiq.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.developer.plastiq.com/reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.developer.plastiq.com
created: '2026-12-17'
description: Plastiq provides a business payment platform that enables companies to pay vendors, contractors, and other expenses using credit cards, even when merchants do not accept cards directly. The service offers extended payment terms, short‑term financing, global payments, and an embeddable B2B payment API for seamless integration. Targeted at e‑commerce, construction, logistics, manufacturing, and other B2B sectors, Plastiq helps improve cash flow and simplify accounts payable and receivable processes.
json_schemas:
- name: CreateRecipientRequest
  property_count: 9
  slug: plastiq-create-recipient-request
- name: Payer
  property_count: 10
  slug: plastiq-payer
- name: PaymentIntent
  property_count: 15
  slug: plastiq-payment-intent
- name: Payment
  property_count: 14
  slug: plastiq-payment
- name: Recipient
  property_count: 11
  slug: plastiq-recipient
- name: WireConfirmation
  property_count: 21
  slug: plastiq-wire-confirmation
jsonld:
- class_count: 66
  name: Plastiq Context
  property_count: 117
  slug: plastiq-context
layout: provider
modified: '2026-12-17'
name: Plastiq
nav: Providers
network: true
overview: 'Plastiq publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Billers API, Categories API, Client Secrets API, and 6 more. Tagged areas include Payments, B2B, Fintech, and Business.


  The Plastiq catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Plastiq''s developer surface includes sandbox, pricing, engineering blog, getting-started guide, authentication, documentation, API reference, and 21 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 2
  name: Plastiq Rate Limits
  slug: plastiq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Plastiq API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 6
  slug: plastiq-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 19.5
      score: 18.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.55
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 64.4
    discoverability: 71.4
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Plastiq Authentication
  slug: plastiq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Plastiq Domain Security
  slug: plastiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plastiq
tags:
- Payments
- B2B
- Fintech
- Business
website: https://plastiq.com
---
