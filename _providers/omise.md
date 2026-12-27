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
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Omise Agentic Access
  operation_count: 52
  slug: omise-agentic-access
  summary_line: 52 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Account profile and balance.
  name: Omise Account API
  slug: omise-account-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Cards saved against a customer.
  name: Omise Cards API
  slug: omise-cards-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Core payment object - authorize, capture, reverse, expire.
  name: Omise Charges API
  slug: omise-charges-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Saved customers and their reusable cards.
  name: Omise Customers API
  slug: omise-customers-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Cardholder chargebacks and evidence.
  name: Omise Disputes API
  slug: omise-disputes-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Account events backing webhooks.
  name: Omise Events API
  slug: omise-events-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Shareable payment links.
  name: Omise Links API
  slug: omise-links-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Bank-account recipients that transfers pay out to.
  name: Omise Recipients API
  slug: omise-recipients-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Full or partial refunds against a charge.
  name: Omise Refunds API
  slug: omise-refunds-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Recurring charges and transfers.
  name: Omise Schedules API
  slug: omise-schedules-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Non-card / local payment method sources.
  name: Omise Sources API
  slug: omise-sources-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Single-use card tokenization on the vault host.
  name: Omise Tokens API
  slug: omise-tokens-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Payouts from your balance to a recipient bank account.
  name: Omise Transfers API
  slug: omise-transfers-api
artifact_total: 64
asyncapis:
- description: ''
  name: Omise Webhooks
  slug: omise-webhooks
collections:
- collection_type: open
  name: Omise (Opn Payments) Account API
  slug: open-omise-account-api
- collection_type: open
  name: Omise (Opn Payments) Account Cards API
  slug: open-omise-cards-api
- collection_type: open
  name: Omise (Opn Payments) Account Charges API
  slug: open-omise-charges-api
- collection_type: open
  name: Omise (Opn Payments) Account Customers API
  slug: open-omise-customers-api
- collection_type: open
  name: Omise (Opn Payments) Account Disputes API
  slug: open-omise-disputes-api
- collection_type: open
  name: Omise (Opn Payments) Account Events API
  slug: open-omise-events-api
- collection_type: open
  name: Omise (Opn Payments) Account Links API
  slug: open-omise-links-api
- collection_type: open
  name: Omise (Opn Payments) Account Recipients API
  slug: open-omise-recipients-api
- collection_type: open
  name: Omise (Opn Payments) Account Refunds API
  slug: open-omise-refunds-api
- collection_type: open
  name: Omise (Opn Payments) Account Schedules API
  slug: open-omise-schedules-api
- collection_type: open
  name: Omise (Opn Payments) Account Sources API
  slug: open-omise-sources-api
- collection_type: open
  name: Omise (Opn Payments) Account Tokens API
  slug: open-omise-tokens-api
- collection_type: open
  name: Omise (Opn Payments) Account Transfers API
  slug: open-omise-transfers-api
- collection_type: open
  name: Omise (Opn Payments) API
  slug: open-omise
common:
- group: agent
  href: https://artifacts.apis.io/omise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/omise/rules/omise-rules.yml
  title: ''
  type: Spectral
  url: rules/omise-rules.yml
- group: design
  href: https://artifacts.apis.io/omise/json-ld/omise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/omise-context.jsonld
- group: design
  href: https://artifacts.apis.io/omise/vocabulary/omise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/omise-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/omise/asyncapi/omise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/omise-webhooks.yml
- group: design
  href: https://artifacts.apis.io/omise/data-model/omise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/omise-data-model.yml
- group: operate
  href: https://artifacts.apis.io/omise/changelog/omise-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/omise-changelog.yml
- group: design
  href: https://artifacts.apis.io/omise/conventions/omise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/omise-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.omise.co/security-overview
- group: auth
  href: https://artifacts.apis.io/omise/security/omise-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/omise-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/omise/lifecycle/omise-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/omise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/omise/lifecycle/omise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/omise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/omise/errors/omise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/omise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/omise/conformance/omise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omise-conformance.yml
- group: other
  href: https://artifacts.apis.io/omise/hosts/omise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omise-hosts.yml
- group: build
  href: https://artifacts.apis.io/omise/integrations/omise-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/omise-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/omise/vendors/omise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omise-vendors.yml
- group: build
  href: https://artifacts.apis.io/omise/packages/omise-packages.yml
  title: ''
  type: SDKs
  url: packages/omise-packages.yml
- group: build
  href: https://artifacts.apis.io/omise/packages/omise-packages.yml
  title: ''
  type: Packages
  url: packages/omise-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.omise.co/terms
- group: operate
  title: ''
  type: Support
  url: https://omise.co/th/contact-support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.omise.co
- group: company
  title: ''
  type: Newsroom
  url: https://www.omise.co/en/newsroom
- group: start
  title: ''
  type: Login
  url: https://dashboard.omise.co/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.omise.co/en/release-notes/international
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.omise.co/en/docs/international
- group: auth
  href: https://artifacts.apis.io/omise/security/omise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/omise-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/omise/security/omise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/omise-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/omise/capabilities/omise-capability-edges.yml
  title: Omise Business Capability Map
  type: CapabilityMap
  url: capabilities/omise-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/omise/agentic-access/omise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/omise-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/omise/security/omise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/omise/authentication/omise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/omise-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omise
- group: company
  title: ''
  type: Website
  url: https://www.omise.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.omise.co
- group: commercial
  href: https://artifacts.apis.io/omise/plans/omise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/omise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/omise/rate-limits/omise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/omise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/omise/finops/omise-finops.yml
  title: ''
  type: FinOps
  url: finops/omise-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.omise.co/blog
- group: company
  title: ''
  type: Blog
  url: https://omise.co/en/blog
- group: company
  title: ''
  type: Website
  url: https://omise.co
coverage:
  checked: '2026-12-10'
  detail: Docs are publicly available but no OpenAPI/AsyncAPI/GraphQL/WSDL spec could be retrieved.
  evidence:
  - status: 200
    url: https://docs.omise.co
  - status: 404
    url: https://api.omise.co/openapi.json
  - status: 404
    url: https://api.omise.co/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-12'
description: Omise (now Opn Payments, part of Opn) is a Southeast Asian online payment gateway serving Thailand, Japan, and Singapore. Its REST API lets developers accept card payments and local methods - PromptPay, TrueMoney, internet and mobile banking, installments, and QR wallets - through Charges, Tokens, Sources, and Customers, plus Refunds, Disputes, Transfers, Recipients, Schedules, Links, and Events/webhooks. Card data is tokenized on a separate PCI-scoped vault host. The company rebranded from Omise to Opn in 2022; the API keeps the api.omise.co and vault.omise.co hosts.
finops:
- has_sources: true
  method: generated
  name: Omise Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: omise-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omise.png
json_schemas:
- name: Account
  property_count: 10
  slug: omise-account
- name: Balance
  property_count: 7
  slug: omise-balance
- name: CardInput
  property_count: 7
  slug: omise-card-input
- name: Card
  property_count: 13
  slug: omise-card
- name: ChargeCreate
  property_count: 9
  slug: omise-charge-create
- name: Charge
  property_count: 19
  slug: omise-charge
- name: CustomerInput
  property_count: 4
  slug: omise-customer-input
- name: Customer
  property_count: 9
  slug: omise-customer
- name: Deleted
  property_count: 3
  slug: omise-deleted
- name: Dispute
  property_count: 12
  slug: omise-dispute
- name: Event
  property_count: 6
  slug: omise-event
- name: Link
  property_count: 12
  slug: omise-link
- name: List
  property_count: 7
  slug: omise-list
- name: RecipientInput
  property_count: 5
  slug: omise-recipient-input
- name: Recipient
  property_count: 11
  slug: omise-recipient
- name: Refund
  property_count: 12
  slug: omise-refund
- name: ScheduleInput
  property_count: 7
  slug: omise-schedule-input
- name: Schedule
  property_count: 10
  slug: omise-schedule
- name: SourceCreate
  property_count: 5
  slug: omise-source-create
- name: Source
  property_count: 9
  slug: omise-source
- name: Token
  property_count: 6
  slug: omise-token
- name: Transfer
  property_count: 14
  slug: omise-transfer
jsonld:
- class_count: 24
  name: Omise Context
  property_count: 88
  slug: omise-context
layout: provider
modified: '2026-07-12'
name: Omise
nav: Providers
network: true
overview: 'Omise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Cards API, Charges API, and 10 more. Tagged areas include Payments, Payment Gateway, Thailand, Southeast Asia, and Charges.


  The Omise catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Omise''s developer surface includes changelog, support, getting-started guide, authentication, documentation, engineering blog, and 35 more developer resources.'
plans:
- name: Omise Plans Pricing
  plan_count: 3
  slug: omise-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Omise Rate Limits
  slug: omise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Omise API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: omise-rules
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 19.5
      score: 38.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.44
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 73.7
    developer_ergonomics: 60.9
    discoverability: 67.9
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/omise/omise-2026-08-07T190141.png
security:
- kind: authentication
  name: Omise Authentication
  slug: omise-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Omise Domain Security
  slug: omise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Omise Vulnerability Disclosure
  slug: omise-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Omise Trust Center
  slug: omise-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 4
skills:
- name: omise-create-token
  slug: omise-create-token
  url: https://artifacts.apis.io/omise/skills/omise-create-token.md
- name: omise-manage-customer
  slug: omise-manage-customer
  url: https://artifacts.apis.io/omise/skills/omise-manage-customer.md
- name: omise-refund-create-and-retrieve
  slug: omise-refund-create-and-retrieve
  url: https://artifacts.apis.io/omise/skills/omise-refund-create-and-retrieve.md
- name: omise-transfer-create-and-retrieve
  slug: omise-transfer-create-and-retrieve
  url: https://artifacts.apis.io/omise/skills/omise-transfer-create-and-retrieve.md
slug: omise
tags:
- Payments
- Payment Gateway
- Thailand
- Southeast Asia
- Charges
- Tokens
- Sources
- Prompt Pay
- Cards
- Fintech
website: https://www.omise.co
---
