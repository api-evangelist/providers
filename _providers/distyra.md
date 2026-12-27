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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 3
  name: Distyra Agentic Access
  operation_count: 50
  slug: distyra-agentic-access
  summary_line: 50 operations · 26 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.distyra.com
  baseurl_source: declared
  description: Distyra API authentication, exchanging credentials for access to the Enrichment, Connect and Underwriting products.
  name: Distyra Authentication API
  phrasing_intents:
  - id: rotateApiKey
    intent: Rotate the current API key
    question: How do I rotate my API key with a 14-day overlap?
  phrasing_ops: 1
  slug: distyra-authentication-api
- baseURL: https://api.distyra.com
  baseurl_source: declared
  description: Distyra billing and usage for an organization's Enrichment, Connect and Underwriting subscriptions.
  name: Distyra Billing API
  phrasing_intents:
  - id: getBillingInvoicePdf
    intent: Download an invoice or credit note PDF
    question: Can I download the PDF of an invoice or credit note?
  - id: getBillingPayment
    intent: Check the Mollie payment behind a ledger entry
    question: What is the Mollie payment status behind a ledger entry?
  phrasing_ops: 2
  slug: distyra-billing-api
- baseURL: https://api.distyra.com
  baseurl_source: declared
  description: Read access to merchant catalog + taxonomy
  name: Distyra Catalog API
  phrasing_intents:
  - id: getMerchant
    intent: Look up a merchant by catalog id
    question: How do I find the canonical merchant row for a catalog id?
  - id: getCategories
    intent: List the industry and subindustry categories
    question: What industry and subindustry categories can merchant enrichment return?
  phrasing_ops: 2
  slug: distyra-catalog-api
- baseURL: https://api.distyra.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'Live PSD2/AIS bank connections (Distyra Connect). Fetch normalized transactions from a bank account on demand. Nothing is stored. `mode` says whose account it is: `own` (your organization’s), `end_use'
  name: Distyra Connect API
  phrasing_intents:
  - id: connectCoverage
    intent: List the banks Connect covers
    question: Which European banks can Connect connect to?
  - id: listAspsps
    intent: List banks available in a country
    question: Which banks can I open a connection to in a given country?
  - id: createConnection
    intent: Open a bank connection
    question: How do I open a PSD2 connection to a bank for a user?
  - id: listConnections
    intent: List my bank connections
    question: Which of my bank connections are still active?
  - id: getConnection
    intent: Check a bank connection's status
    question: Has the user finished authorizing their bank connection?
  - id: revokeConnection
    intent: Revoke a bank connection
    question: How do I end a bank connection so the user's consent is withdrawn?
  - id: getConnectionAccounts
    intent: List the accounts on a connection
    question: Which accounts did the user authorize on a connection?
  - id: getConnectionIdentity
    intent: Verify account-holder identity
    question: How do I confirm the bank-reported name matches the applicant's name?
  phrasing_ops: 11
  slug: distyra-connect-api
- baseURL: https://api.distyra.com
  baseurl_source: declared
  description: Single + batch enrichment
  name: Distyra Enrichment API
  phrasing_intents:
  - id: enrichSingle
    intent: Enrich one bank transaction descriptor
    question: How do I identify the merchant behind a single bank descriptor?
  - id: enrichBatch
    intent: Enrich up to 100 transactions at once
    question: Can I enrich a batch of transactions in one call?
  - id: enrichBatchAsync
    intent: Submit a large batch for background enrichment
    question: How do I submit a huge batch of transactions for enrichment?
  - id: enrichBatchAsyncStatus
    intent: Check a submitted batch enrichment job
    question: Has my submitted batch enrichment finished?
  phrasing_ops: 4
  slug: distyra-enrichment-api
- baseURL: https://api.distyra.com
  baseurl_source: declared
  description: Customer corrections + confirmations
  name: Distyra Feedback API
  phrasing_intents:
  - id: submitCorrection
    intent: Submit a correction to a transaction enrichment
    question: A customer says the merchant name on a transaction was wrong; how do I record that?
  - id: submitConfirmation
    intent: Confirm a transaction enrichment was correct
    question: How do I tell Distyra the merchant name on a transaction was right?
  phrasing_ops: 2
  slug: distyra-feedback-api
- baseURL: https://api.distyra.com
  baseurl_source: declared
  conformant_ops: 1
  description: Health, version, status
  name: Distyra System API
  phrasing_intents:
  - id: getHealth
    intent: Check liveness and dependency health
    question: Is the transaction enrichment service up?
  phrasing_ops: 1
  slug: distyra-system-api
- baseURL: https://api.distyra.com
  baseurl_source: declared
  description: 'Applicant-level underwriting feature layer: turnover, recurring revenue, debt service, customer concentration, tax payments, statutory contributions. Lender-side persistence only (7-day re-fetch windo'
  name: Distyra Underwriting API
  phrasing_intents:
  - id: analyzeApplicant
    intent: Run underwriting on pre-enriched transactions
    question: How do I run underwriting on transactions I already enriched?
  - id: analyzeApplicantFromStatement
    intent: Run underwriting on uploaded bank statement files
    question: Can I upload a CAMT.053 or MT940 bank statement and get underwriting in one go?
  - id: analyzeApplicantFromStatementAsync
    intent: Submit a PDF for async underwriting
    question: Can I submit a large PDF bank statement for underwriting in the background?
  - id: analyzeApplicantFromStatementAsyncStatus
    intent: Poll an async statement analysis job
    question: Has my submitted async PDF analysis finished?
  - id: analyzeApplicantFromParsedStatement
    intent: Run underwriting on a parsed PDF statement
    question: Can I submit a PDF statement that was parsed client-side?
  - id: analyzeApplicantFromParsedStatementAsync
    intent: Submit a parsed PDF for async analysis
    question: Can I submit a parsed PDF statement from a browser client?
  - id: submitUnderwritingFeedback
    intent: Correct a previous underwriting analysis
    question: Can I correct a counterparty role in an underwriting result?
  - id: getUnderwritingAnalysis
    intent: Re-fetch an underwriting analysis
    question: Can I re-pull an underwriting result after a network drop?
  phrasing_ops: 20
  slug: distyra-underwriting-api
- baseURL: https://api.distyra.com
  baseurl_source: declared
  description: 'Webhook endpoint management (register, list, rotate signing secret). What arrives at your URL is the `WebhookDelivery` schema: the envelope, the fields on each event, the retry schedule, and how to ve'
  name: Distyra Webhooks API
  phrasing_intents:
  - id: createWebhookEndpoint
    intent: Register a webhook endpoint
    question: How do I get transaction enrichment events pushed to my server?
  - id: listWebhookEndpoints
    intent: List my webhook endpoints
    question: Which webhook endpoints have I registered for event delivery?
  - id: getWebhookEndpoint
    intent: Get a webhook endpoint
    question: What events does a specific endpoint subscribe to?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL an endpoint delivers to?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop event deliveries to an endpoint for good?
  - id: rotateWebhookEndpointSecret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret on an existing endpoint?
  - id: listWebhookDeliveries
    intent: List webhook delivery attempts
    question: Did my webhook endpoint receive any deliveries, and did they succeed?
  phrasing_ops: 7
  slug: distyra-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Distyra Webhooks
  slug: distyra-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/distyra/finops/distyra-finops.yml
  title: ''
  type: FinOps
  url: finops/distyra-finops.yml
- group: design
  href: https://artifacts.apis.io/distyra/asyncapi/distyra-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/distyra-webhooks.yml
- group: design
  href: https://artifacts.apis.io/distyra/conventions/distyra-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/distyra-conventions.yml
- group: design
  href: https://artifacts.apis.io/distyra/conventions/distyra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/distyra-conventions.yml
- group: other
  href: https://artifacts.apis.io/distyra/overlays/distyra-authentication-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/distyra-authentication-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/distyra/llms/distyra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/distyra-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Distyra
- group: other
  href: https://artifacts.apis.io/distyra/capabilities/distyra-capability-edges.yml
  title: Distyra Business Capability Map
  type: X-CapabilityMap
  url: capabilities/distyra-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/distyra/agentic-access/distyra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/distyra-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/distyra/plans/distyra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/distyra-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/distyra/rules/distyra-rules.yml
  title: ''
  type: Spectral
  url: rules/distyra-rules.yml
- group: design
  href: https://artifacts.apis.io/distyra/json-ld/distyra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/distyra-context.jsonld
- group: design
  href: https://artifacts.apis.io/distyra/vocabulary/distyra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/distyra-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/distyra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/distyra/data-model/distyra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/distyra-data-model.yml
- group: operate
  href: https://artifacts.apis.io/distyra/changelog/distyra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/distyra-changelog.yml
- group: operate
  href: https://artifacts.apis.io/distyra/lifecycle/distyra-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/distyra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/distyra/lifecycle/distyra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/distyra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/distyra/errors/distyra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/distyra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/distyra/conformance/distyra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/distyra-conformance.yml
- group: auth
  href: https://artifacts.apis.io/distyra/well-known/distyra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/distyra-security.txt
- group: auth
  href: https://artifacts.apis.io/distyra/well-known/distyra-distyra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/distyra-distyra-security.txt
- group: agent
  href: https://artifacts.apis.io/distyra/well-known/distyra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/distyra-well-known.yml
- group: other
  href: https://artifacts.apis.io/distyra/hosts/distyra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/distyra-hosts.yml
- group: build
  href: https://artifacts.apis.io/distyra/packages/distyra-packages.yml
  title: ''
  type: SDKs
  url: packages/distyra-packages.yml
- group: build
  href: https://artifacts.apis.io/distyra/packages/distyra-packages.yml
  title: ''
  type: Packages
  url: packages/distyra-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.distyra.eu/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.distyra.eu/changelog
- group: auth
  href: https://artifacts.apis.io/distyra/authentication/distyra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/distyra-authentication.yml
- group: auth
  href: https://artifacts.apis.io/distyra/security/distyra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/distyra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/distyra/security/distyra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/distyra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://distyra.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://www.distyra.eu/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.distyra.eu/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.distyra.eu/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.distyra.eu/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://www.distyra.eu/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.distyra.eu/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.distyra.eu/tos
- group: operate
  title: ''
  type: Support
  url: https://www.distyra.eu/contact
- group: commercial
  href: https://artifacts.apis.io/distyra/terms/distyra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/distyra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/distyra/privacy/distyra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/distyra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/distyra/eligibility/distyra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/distyra-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/distyra/data-license/distyra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/distyra-data-license.yml
created: '2026-10-16'
description: Distyra is the EU bank-data API product of Brightfield Software, a company in the Netherlands. It ships three products. Enrichment resolves bank transactions to merchants, logos and categories. Connect retrieves PSD2 account data through Enable Banking's licensed account-information service (Distyra is not itself an AISP). Underwriting turns statements or Connect data into lender features and is priced per applicant. EU-hosted, with every sub-processor established in the EU or the EEA.
finops:
- has_sources: true
  method: derived
  name: Distyra Finops
  primary_unit: ''
  service_category: ''
  slug: distyra-finops
  template: true
image: https://www.distyra.eu/assets/og/distyra-og.png
jsonld:
- class_count: 1
  name: Distyra Context
  property_count: 27
  slug: distyra-context
layout: provider
modified: '2026-12-23'
name: Distyra
nav: Providers
network: true
overview: 'Distyra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Billing API, Catalog API, and 6 more. Tagged areas include Company, Banking, Fintech, European, and Open Banking.


  The Distyra catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Distyra''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 37 more developer resources.'
plans:
- name: Distyra Plans Pricing
  plan_count: 7
  slug: distyra-plans-pricing
- name: Distyra Price Estimates
  plan_count: 0
  slug: distyra-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Distyra API Rules
  rule_count: 72
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 14
  slug: distyra-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 20.4
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.81
  coverage:
    artifact_dirs: 38
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 65.6
    developer_ergonomics: 52.9
    discoverability: 91.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/distyra/distyra-2026-11-03T130806.png
security:
- kind: authentication
  name: Distyra Authentication
  slug: distyra-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Distyra Domain Security
  slug: distyra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Distyra Vulnerability Disclosure
  slug: distyra-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: distyra-connect-open-and-fetch-accounts
  slug: distyra-connect-open-and-fetch-accounts
  url: https://artifacts.apis.io/distyra/skills/distyra-connect-open-and-fetch-accounts.md
- name: distyra-feedback-submit-correction-and-confirmation
  slug: distyra-feedback-submit-correction-and-confirmation
  url: https://artifacts.apis.io/distyra/skills/distyra-feedback-submit-correction-and-confirmation.md
slug: distyra
tags:
- Company
- Banking
- Fintech
- European
- Open Banking
- PSD2
- Transaction Enrichment
website: https://distyra.eu/
---
