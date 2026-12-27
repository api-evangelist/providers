---
access_model:
  confidence: high
  label: Per-transaction pricing, risk-classified; API access follows merchant account approval
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  trial: false
  try_now: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Genome Agentic Access
  operation_count: 2
  slug: genome-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: The Genome merchant payments programme as a whole — hosted payment pages, host-to-host card processing, payouts, reporting and the PSD2 dedicated interface, all documented at developers.genome.eu.
  name: Genome
  slug: genome
- baseURL: https://api.genome.eu
  baseurl_source: declared
  description: Direct card processing. One endpoint dispatching eight transaction types — AUTH, AUTH3D, SALE, SALE3D, SETTLE, REFUND, VOID and CHECK — accepting form-encoded or JSON bodies.
  name: Genome Host-to-Host API
  phrasing_intents:
  - id: processTransaction
    intent: Process a card transaction
    question: How do I authorize a card payment over the host-to-host API?
  phrasing_ops: 1
  slug: genome-host-to-host-api
- baseURL: https://api.genome.eu
  baseurl_source: declared
  description: Send funds to cardholders using full card data or a tokenized card. The synchronous response is pending; the final status arrives on the merchant callback. No reversal operation exists.
  name: Genome Payouts API
  phrasing_intents:
  - id: initPayout
    intent: Send a payout to a cardholder
    question: How do I pay out funds to a cardholder?
  phrasing_ops: 1
  slug: genome-payouts-api
- description: SEPA credit transfer payouts by IBAN, with a companion transaction-status surface. Amounts can be read including or excluding the SEPA payout fee. No OpenAPI is published for this surface.
  name: Genome SEPA Payout API
  slug: genome-sepa-payout-api
- description: Historical transaction and chargeback reporting over a required unix time window, paged by page and limit with a 1,000-record page ceiling. No OpenAPI is published for this surface.
  name: Genome Query on Demand API
  slug: genome-query-on-demand-api
- description: Check a SEPA beneficiary's name or identifier against the account before sending a payment. Returns the EPC VOP scheme outcomes — match, close match, no match, no applicable — with a suggested payee n
  name: Genome Verification of Payee API
  slug: genome-verification-of-payee-api
- description: Berlin Group NextGenPSD2 dedicated interface. Account Information Services, Payment Initiation Services for SEPA credit transfers, and Confirmation of Funds, secured with OAuth 2.0, Strong Customer Au
  name: Genome PSD2 API
  slug: genome-psd2-api
- description: Redirect checkout hosted by Genome, opened with an HS256 JWT signed with the SHA-256 digest of the payment page secret. Keeps card data out of merchant scope. Supports card and Pay by Bank.
  name: Genome Hosted Payment Page
  slug: genome-hosted-payment-page
artifact_total: 29
asyncapis:
- description: ''
  name: Genome Webhooks
  slug: genome-webhooks
collections:
- collection_type: open
  name: Genome Payments Host-to-Host API
  slug: open-genome-host-to-host-api
- collection_type: open
  name: Genome Payments Host-to-Host Payouts API
  slug: open-genome-payouts-api
- collection_type: open
  name: Genome Payments API
  slug: open-genome
common:
- group: other
  href: https://artifacts.apis.io/genome/capabilities/genome-capability-edges.yml
  title: Genome Business Capability Map
  type: CapabilityMap
  url: capabilities/genome-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/genome/rules/genome-rules.yml
  title: ''
  type: Spectral
  url: rules/genome-rules.yml
- group: design
  href: https://artifacts.apis.io/genome/json-ld/genome-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genome-context.jsonld
- group: design
  href: https://artifacts.apis.io/genome/vocabulary/genome-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genome-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/genome/lifecycle/genome-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/genome-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/genome/errors/genome-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genome-problem-types.yml
- group: other
  href: https://artifacts.apis.io/genome/hosts/genome-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genome-hosts.yml
- group: other
  href: https://artifacts.apis.io/genome/vendors/genome-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genome-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://blog.genome.eu/category/security/
- group: company
  title: ''
  type: Website
  url: https://genome.eu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.genome.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.genome.eu/
- group: docs
  title: ''
  type: APIReference
  url: https://gateway.genome.eu/help/cc
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.genome.eu/merchants/hosted-payment-page/
- group: operate
  title: ''
  type: Support
  url: https://support.genome.eu/hc/en-us/
- group: company
  title: ''
  type: Blog
  url: https://blog.genome.eu
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genome-eu
- group: commercial
  title: ''
  type: Pricing
  url: https://genome.eu/low-risk-merchant-account-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://my.genome.eu/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genome.eu/merchant-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genome.eu/privacy-notice/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.genome.eu
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/genome-europe/
- group: auth
  href: https://artifacts.apis.io/genome/authentication/genome-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genome-authentication.yml
- group: design
  href: https://artifacts.apis.io/genome/conventions/genome-conventions.yml
  title: ''
  type: Conventions
  url: conventions/genome-conventions.yml
- group: design
  href: https://artifacts.apis.io/genome/conventions/genome-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/genome-conventions.yml
- group: design
  href: https://artifacts.apis.io/genome/errors/genome-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/genome-error-codes.yml
- group: build
  href: https://artifacts.apis.io/genome/errors/genome-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/genome-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/genome/asyncapi/genome-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/genome-webhooks.yml
- group: design
  href: https://artifacts.apis.io/genome/lifecycle/genome-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/genome-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/genome/conformance/genome-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genome-conformance.yml
- group: auth
  href: https://artifacts.apis.io/genome/conformance/genome-conformance.yml
  title: ''
  type: Compliance
  url: conformance/genome-conformance.yml
- group: auth
  href: https://artifacts.apis.io/genome/security/genome-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/genome-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/genome/security/genome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genome-domain-security.yml
- group: build
  href: https://artifacts.apis.io/genome/packages/genome-packages.yml
  title: ''
  type: Packages
  url: packages/genome-packages.yml
- group: build
  href: https://artifacts.apis.io/genome/packages/genome-packages.yml
  title: ''
  type: SDKs
  url: packages/genome-packages.yml
- group: design
  href: https://artifacts.apis.io/genome/components/genome-components.yml
  title: ''
  type: Components
  url: components/genome-components.yml
- group: design
  href: https://artifacts.apis.io/genome/data-model/genome-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genome-data-model.yml
- group: start
  href: https://artifacts.apis.io/genome/sandbox/genome-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/genome-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/genome/plans/genome-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genome-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/genome/rate-limits/genome-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/genome-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/genome/finops/genome-finops.yml
  title: ''
  type: FinOps
  url: finops/genome-finops.yml
- group: agent
  href: https://artifacts.apis.io/genome/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/genome/agentic-access/genome-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genome-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/genome/mcp/genome-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/genome-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/genome/terms/genome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genome/privacy/genome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/genome/eligibility/genome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genome-eligibility.yml
created: '2025-03-01'
description: 'Genome, operated by UAB "Maneuver LT" of Vilnius, is an Electronic Money Institution licensed and supervised by the Bank of Lithuania. It runs multi-currency personal and business accounts, issues Visa cards, and sells a merchant payments stack that is documented as six public API surfaces: the Host-to-Host API for direct card processing (AUTH, AUTH3D, SALE, SALE3D, SETTLE, REFUND, VOID and CHECK), the Payout API for sending funds to cardholders, the SEPA Payout API, the Query on Demand reporting API, a Verification of Payee API returning the EPC scheme''s match outcomes, and a Berlin Group NextGenPSD2 dedicated interface offered free of charge to registered AISPs and PISPs. Batch transfers are submitted as ISO 20022 pain.001.001.03. Outcomes are carried in a proprietary 137-code response envelope rather than HTTP status codes, and Genome publishes no OpenAPI, AsyncAPI, MCP server or /.well-known/ document on any of its hosts.'
finops:
- has_sources: true
  method: derived
  name: Genome Finops
  primary_unit: transaction
  service_category: ''
  slug: genome-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/genome.png
json_schemas:
- name: HostToHostRequest
  property_count: 12
  slug: genome-host-to-host-request
- name: PayoutRequest
  property_count: 16
  slug: genome-payout-request
- name: PayoutResponse
  property_count: 5
  slug: genome-payout-response
- name: TransactionResponse
  property_count: 6
  slug: genome-transaction-response
jsonld:
- class_count: 5
  name: Genome Context
  property_count: 19
  slug: genome-context
layout: provider
modified: '2026-09-12'
name: Genome
nav: Providers
network: true
overview: 'Genome publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Host-to-Host API, Payouts API, and 6 more. Tagged areas include Finance, Payments, Banking, Open Banking, and PSD2.


  The Genome catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Genome''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Genome Plans Pricing
  plan_count: 22
  slug: genome-plans-pricing
- name: Genome Price Estimates
  plan_count: 0
  slug: genome-price-estimates
random_paper: 35
rate_limits:
- limit_count: 0
  name: Genome Rate Limits
  slug: genome-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Genome API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: genome-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 20.4
      score: 36.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.29
  coverage:
    artifact_dirs: 42
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 72.2
    developer_ergonomics: 71.5
    discoverability: 66.1
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 67.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: berlin-group-nextgenpsd2
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/genome/genome-2026-06-20T181737.png
security:
- kind: authentication
  name: Genome Authentication
  slug: genome-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: Genome Domain Security
  slug: genome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Genome Trust Center
  slug: genome-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27701:2019, PCI DSS
skill_count: 3
skills:
- name: genome-card-authorize-and-capture
  slug: genome-card-authorize-and-capture
  url: https://artifacts.apis.io/genome/skills/genome-card-authorize-and-capture.md
- name: genome-card-payout
  slug: genome-card-payout
  url: https://artifacts.apis.io/genome/skills/genome-card-payout.md
- name: genome-reconcile-transactions
  slug: genome-reconcile-transactions
  url: https://artifacts.apis.io/genome/skills/genome-reconcile-transactions.md
slug: genome
tags:
- Finance
- Payments
- Banking
- Open Banking
- PSD2
- SEPA
- Card Processing
- Payouts
- Electronic Money Institution
- Europe
website: https://genome.eu/
---
