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
    agentic_commerce: false
    auth_clarity: served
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: Cardcom Agentic Access
  operation_count: 62
  slug: cardcom-agentic-access
  summary_line: 62 operations · 38 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://secure.cardcom.solutions/
  baseurl_source: declared
  description: The Account API from Cardcom — 1 operation(s) for account.
  name: Cardcom Account API
  slug: cardcom-account-api
- baseURL: https://secure.cardcom.solutions/
  baseurl_source: declared
  description: The CompanyOperations API from Cardcom — 17 operation(s) for companyoperations.
  name: Cardcom Company Operations API
  slug: cardcom-companyoperations-api
- baseURL: https://secure.cardcom.solutions/
  baseurl_source: declared
  description: The Documents API from Cardcom — 7 operation(s) for documents.
  name: Cardcom Documents API
  slug: cardcom-documents-api
- baseURL: https://secure.cardcom.solutions/
  baseurl_source: declared
  description: The Financial API from Cardcom — 12 operation(s) for financial.
  name: Cardcom Financial API
  slug: cardcom-financial-api
- baseURL: https://secure.cardcom.solutions/
  baseurl_source: declared
  description: The LowProfile API from Cardcom — 2 operation(s) for lowprofile.
  name: Cardcom Low Profile API
  slug: cardcom-lowprofile-api
- baseURL: https://secure.cardcom.solutions/
  baseurl_source: declared
  description: The RecuringPayments API from Cardcom — 7 operation(s) for recuringpayments.
  name: Cardcom Recuring Payments API
  slug: cardcom-recuringpayments-api
- baseURL: https://secure.cardcom.solutions/
  baseurl_source: declared
  description: The SuspendedDealsJson API from Cardcom — 5 operation(s) for suspendeddealsjson.
  name: Cardcom Suspended Deals JSON API
  slug: cardcom-suspendeddealsjson-api
- baseURL: https://secure.cardcom.solutions/
  baseurl_source: declared
  description: The TapTransactions API from Cardcom — 5 operation(s) for taptransactions.
  name: Cardcom Tap Transactions API
  slug: cardcom-taptransactions-api
- baseURL: https://secure.cardcom.solutions/
  baseurl_source: declared
  description: The Transactions API from Cardcom — 6 operation(s) for transactions.
  name: Cardcom Transactions API
  slug: cardcom-transactions-api
artifact_total: 22
asyncapis:
- description: ''
  name: Cardcom Webhooks
  slug: cardcom-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cardcom/capabilities/cardcom-capability-edges.yml
  title: Cardcom Business Capability Map
  type: CapabilityMap
  url: capabilities/cardcom-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cardcom/agentic-access/cardcom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cardcom-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cardcom/rules/cardcom-rules.yml
  title: ''
  type: Spectral
  url: rules/cardcom-rules.yml
- group: design
  href: https://artifacts.apis.io/cardcom/json-ld/cardcom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cardcom-context.jsonld
- group: design
  href: https://artifacts.apis.io/cardcom/vocabulary/cardcom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cardcom-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cardcom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cardcom/asyncapi/cardcom-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cardcom-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cardcom/data-model/cardcom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cardcom-data-model.yml
- group: design
  href: https://artifacts.apis.io/cardcom/errors/cardcom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cardcom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cardcom/conformance/cardcom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardcom-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cardcom/well-known/cardcom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardcom-well-known.yml
- group: operate
  title: ''
  type: Support
  url: https://support.cardcom.solutions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cardcom.solutions/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.cardcom.solutions/media
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cardcom.solutions/developers
- group: company
  title: ''
  type: Blog
  url: https://www.cardcom.solutions/blog
- group: docs
  title: ''
  type: APIReference
  url: https://secure.cardcom.solutions/swagger/index.html?url=/swagger/v11/swagger.json
- group: other
  href: https://artifacts.apis.io/cardcom/hosts/cardcom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardcom-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardcom/vendors/cardcom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardcom-vendors.yml
- group: build
  href: https://artifacts.apis.io/cardcom/packages/cardcom-packages.yml
  title: ''
  type: SDKs
  url: packages/cardcom-packages.yml
- group: build
  href: https://artifacts.apis.io/cardcom/packages/cardcom-packages.yml
  title: ''
  type: Packages
  url: packages/cardcom-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CardCom
- group: auth
  href: https://artifacts.apis.io/cardcom/security/cardcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cardcom.solutions/
created: '2026-11-16'
description: Cardcom provides payment processing solutions and related services for merchants and financial institutions. The company offers a suite of APIs that enable integration of card payment acceptance, transaction management, reporting, and fraud detection. Cardcom’s platform supports multiple payment methods, currencies, and compliance standards, aiming to simplify payment workflows for businesses of all sizes. While the website currently experiences SSL handshake issues, the organization is listed as a payment technology provider.
image: https://www.cardcom.solutions/og-default.png
json_schemas:
- name: CreateLowProfile
  property_count: 16
  slug: cardcom-create-low-profile
- name: DigitalBankMoneyTransferRequest
  property_count: 15
  slug: cardcom-digital-bank-money-transfer-request
- name: ExtShvaParams
  property_count: 34
  slug: cardcom-ext-shva-params
- name: LowProfileResult
  property_count: 18
  slug: cardcom-low-profile-result
- name: TransactionInfo
  property_count: 44
  slug: cardcom-transaction-info
- name: TransactionReq
  property_count: 16
  slug: cardcom-transaction-req
jsonld:
- class_count: 120
  name: Cardcom Context
  property_count: 475
  slug: cardcom-context
layout: provider
modified: '2026-11-16'
name: Cardcom
nav: Providers
network: true
overview: 'Cardcom publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Company Operations API, Documents API, and 6 more. Tagged areas include Company, Payments, Fintech, and Merchant Services.


  The Cardcom catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cardcom''s developer surface includes support, engineering blog, API reference, and 21 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Cardcom API Rules
  rule_count: 36
  severity_counts:
    error: 25
    hint: 0
    info: 3
    warn: 8
  slug: cardcom-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 19.5
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.13
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 32.0
    discoverability: 58.9
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Cardcom Domain Security
  slug: cardcom-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: cardcom-do-transaction-and-retrieve-info
  slug: cardcom-do-transaction-and-retrieve-info
  url: https://artifacts.apis.io/cardcom/skills/cardcom-do-transaction-and-retrieve-info.md
- name: cardcom-tap-transaction-flow
  slug: cardcom-tap-transaction-flow
  url: https://artifacts.apis.io/cardcom/skills/cardcom-tap-transaction-flow.md
slug: cardcom
tags:
- Company
- Payments
- Fintech
- Merchant Services
website: https://www.cardcom.solutions/
---
