---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.spade.com/pricing
  - https://docs.spade.com/reference/integrate-with-spades-api
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: Spade Agentic Access
  operation_count: 74
  slug: spade-agentic-access
  summary_line: 74 operations · 51 acting
api_count: 1
apis:
- baseURL: https://east.api.spade.com
  baseurl_source: declared
  description: Enrich card transactions
  name: Spade Card Enrichment API
  phrasing_intents:
  - id: cardEnrich
    intent: Enrich a single card transaction
    question: How do I turn a raw card swipe into a clean merchant name, logo and category with Spade?
  - id: cardEnrichParse
    intent: Enrich a card transaction from a raw DE43 field
    question: Can I send the unparsed DE43 field instead of splitting out merchant name and city myself?
  - id: batchesTransactionsCardsEnrichOptions
    intent: Check the synchronous cap for card batch enrichment
    question: What is the current synchronousMax for enriching card transaction batches inline?
  - id: batchesTransactionsCardsEnrich
    intent: Submit a batch of card transactions for enrichment
    question: How do I enrich thousands of card transactions in one job instead of one at a time?
  - id: batchesTransactionsCardsEnrichParseOptions
    intent: Check the synchronous cap for DE43 batch enrichment
    question: What is the inline item limit for batch DE43 parse enrichment of card transactions?
  - id: batchesTransactionsCardsEnrichParse
    intent: Submit a batch of DE43 card transactions
    question: Can I batch-enrich card transactions that only carry raw DE43 strings?
  - id: batchesCardEnrichGetResults
    intent: Get results of a card enrichment batch
    question: How do I download the enriched transactions once my card batch job is finished?
  - id: batchesCardEnrichGetStatus
    intent: Check the status of a card enrichment batch
    question: Is my batch card enrichment job still running or has it completed?
  phrasing_ops: 10
  slug: spade-card-enrichment-api
- baseURL: https://east.api.spade.com
  baseurl_source: declared
  description: Register category action triggers and receive triggered actions in enrichment responses
  name: Spade Category Action Triggers API
  phrasing_intents:
  - id: categoryActionTriggersGet
    intent: Check account-wide category trigger status
    question: Have my account-wide category action triggers finished registering yet?
  - id: categoryActionTriggersPut
    intent: Replace account-wide category triggers
    question: How do I flag every transaction in a spending category across my whole account with Spade?
  - id: categoryActionTriggersPatch
    intent: Add or remove individual account category triggers
    question: Can I add one category trigger to my account without resending the whole list?
  - id: categoryActionTriggersDelete
    intent: Clear all account-wide category triggers
    question: How do I wipe every category trigger set at the account level?
  - id: programCategoryActionTriggersGet
    intent: Check a program's category trigger status
    question: Are the category triggers for one of my card programs active yet?
  - id: programCategoryActionTriggersPut
    intent: Replace a program's category triggers
    question: How do I attach category actions only to transactions tagged with one program?
  - id: programCategoryActionTriggersPatch
    intent: Add or remove a program's category triggers
    question: Can I add a single category trigger to a program incrementally?
  - id: programCategoryActionTriggersDelete
    intent: Clear a program's category triggers
    question: How do I remove every category trigger from a single program?
  phrasing_ops: 16
  slug: spade-category-action-triggers-api
- baseURL: https://east.api.spade.com
  baseurl_source: declared
  description: Create custom categories and personalize enrichments
  name: Spade Category Personalization API
  phrasing_intents:
  - id: categoriesGet
    intent: List default and custom integration categories
    question: What spending categories does Spade use by default, plus the ones I've added?
  - id: categoriesPost
    intent: Create a custom integration-level category
    question: How do I add my own spending category that every user of my integration sees?
  - id: categoriesDelete
    intent: Delete all custom integration-level categories
    question: How do I remove every custom category I created for my integration at once?
  - id: categoriesDetailDelete
    intent: Delete one custom integration-level category
    question: How do I delete a single integration-wide custom category by its ID?
  - id: counterpartyCategoryPersonalizationsGet
    intent: List integration-wide counterparty category overrides
    question: Which merchants have I re-categorized for my whole integration?
  - id: counterpartyCategoryPersonalizationsPut
    intent: Override a counterparty's category for all users
    question: How do I force a specific merchant to always map to my chosen category for every user?
  - id: counterpartyCategoryPersonalizationsDelete
    intent: Delete all integration counterparty category overrides
    question: How do I clear every integration-wide merchant category override at once?
  - id: counterpartyCategoryPersonalizationsDetailDelete
    intent: Remove an integration override for one counterparty
    question: How do I undo the integration-wide category override on a single merchant?
  phrasing_ops: 16
  slug: spade-category-personalization-api
- baseURL: https://east.api.spade.com
  baseurl_source: declared
  description: Provide feedback on card events or report enrichment errors
  name: Spade Feedback and Reporting API
  phrasing_intents:
  - id: cardReport
    intent: Report an incorrect card enrichment
    question: How do I tell Spade an enriched card transaction got the wrong merchant or category?
  - id: enrichmentChargeback
    intent: Report a chargeback on an enriched transaction
    question: How do I let Spade know a cardholder disputed a transaction with a chargeback?
  - id: enrichmentDecline
    intent: Report a card decline on an enriched transaction
    question: How do I send Spade the decline code when a card authorization is refused?
  - id: enrichmentRefund
    intent: Report a refund on an enriched transaction
    question: How do I tell Spade a merchant refunded a transaction it already enriched?
  - id: enrichmentOtherFraud
    intent: Report suspected fraud on a transaction
    question: Where do I report fraud that didn't involve a chargeback, decline or refund?
  phrasing_ops: 5
  slug: spade-feedback-and-reporting-api
- baseURL: https://east.api.spade.com
  baseurl_source: declared
  description: Register merchant action triggers and receive triggered actions in enrichment responses
  name: Spade Merchant Action Triggers API
  phrasing_intents:
  - id: merchantActionTriggersGet
    intent: Check account-wide merchant trigger status
    question: Has my account-wide merchant trigger registration finished processing?
  - id: merchantActionTriggersPut
    intent: Replace account-wide merchant triggers
    question: How do I flag transactions at specific merchants for all users in my Spade account?
  - id: merchantActionTriggersPatch
    intent: Add or remove individual account merchant triggers
    question: Can I add a few merchants to my account triggers without resending the whole list?
  - id: merchantActionTriggersDelete
    intent: Clear all account-wide merchant triggers
    question: How do I remove every merchant trigger registered at the account level?
  - id: programMerchantActionTriggersGet
    intent: Check a program's merchant trigger status
    question: Are the merchant triggers for one of my programs active yet?
  - id: programMerchantActionTriggersPut
    intent: Replace a program's merchant triggers
    question: How do I attach merchant actions only to transactions tagged with one program?
  - id: programMerchantActionTriggersPatch
    intent: Add or remove a program's merchant triggers
    question: How many merchant triggers can I add to a program in one incremental request?
  - id: programMerchantActionTriggersDelete
    intent: Clear a program's merchant triggers
    question: How do I remove every merchant trigger from a single program?
  phrasing_ops: 16
  slug: spade-merchant-action-triggers-api
- baseURL: https://east.api.spade.com
  baseurl_source: declared
  description: Search for Spade merchants
  name: Spade Merchant Search API
  phrasing_intents:
  - id: merchantSearch
    intent: Look up detailed merchant information by name
    question: How do I get full details on a merchant that shows up as a counterparty in my enrichments?
  - id: corporationSearch
    intent: Autocomplete merchant names with logos
    question: How can I power a merchant autocomplete box with names, logos and websites?
  phrasing_ops: 2
  slug: spade-merchant-search-api
- baseURL: https://east.api.spade.com
  baseurl_source: declared
  description: Enrich transfers
  name: Spade Transfer Enrichment API
  phrasing_intents:
  - id: transferEnrich
    intent: Enrich a single ACH or wire transfer
    question: How do I identify who's behind an ACH deposit or wire transfer description?
  - id: batchesTransferEnrichOptions
    intent: Check the synchronous cap for transfer batches
    question: What is the current synchronousMax for enriching transfer batches inline?
  - id: batchesTransferEnrich
    intent: Submit a batch of transfers for enrichment
    question: How do I enrich a large file of ACH and wire transfers in one job?
  - id: batchesTransactionsTransfersEnrichGetResults
    intent: Get results of a transfer enrichment batch
    question: How do I download the enriched transfers once my batch job is done?
  - id: batchesTransactionsTransfersEnrichGetStatus
    intent: Check the status of a transfer enrichment batch
    question: Is my transfer enrichment batch still processing?
  phrasing_ops: 5
  slug: spade-transfer-enrichment-api
- baseURL: https://east.api.spade.com
  baseurl_source: declared
  description: The Universal Enrichment API from Spade — 3 operation(s) for universal enrichment.
  name: Spade Universal Enrichment API
  phrasing_intents:
  - id: universalEnrich
    intent: Enrich a transaction of any type
    question: Can I enrich aggregator, card and ACH transactions through one endpoint without knowing the type?
  - id: batchesUniversalEnrichOptions
    intent: Check the synchronous cap for universal batches
    question: What is the current synchronousMax for universal enrichment batches?
  - id: batchesUniversalEnrich
    intent: Submit a batch of mixed transactions for enrichment
    question: How do I enrich a large mixed set of bank and card transactions in a single job?
  - id: batchesUniversalEnrichGetResults
    intent: Get results of a universal enrichment batch
    question: How do I retrieve enriched transactions from a finished universal batch?
  phrasing_ops: 4
  slug: spade-universal-enrichment-api
artifact_total: 30
asyncapis:
- description: ''
  name: Spade Webhooks
  slug: spade-webhooks
collections:
- collection_type: open
  name: Spade Card Enrichment API
  slug: open-spade-card-enrichment-api
- collection_type: open
  name: Spade Card Enrichment Category Action Triggers API
  slug: open-spade-category-action-triggers-api
- collection_type: open
  name: Spade Card Enrichment Category Personalization API
  slug: open-spade-category-personalization-api
- collection_type: open
  name: Spade Card Enrichment Feedback and Reporting API
  slug: open-spade-feedback-and-reporting-api
- collection_type: open
  name: Spade Card Enrichment Merchant Action Triggers API
  slug: open-spade-merchant-action-triggers-api
- collection_type: open
  name: Spade Card Enrichment Merchant Search API
  slug: open-spade-merchant-search-api
- collection_type: open
  name: Spade Card Enrichment Transfer Enrichment API
  slug: open-spade-transfer-enrichment-api
- collection_type: open
  name: Spade Card Enrichment Universal Enrichment API
  slug: open-spade-universal-enrichment-api
common:
- group: other
  href: https://artifacts.apis.io/spade/capabilities/spade-capability-edges.yml
  title: Spade Business Capability Map
  type: CapabilityMap
  url: capabilities/spade-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.spade.com/
- group: other
  href: https://artifacts.apis.io/spade/overlays/spade-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spade-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spade.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spade.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spade.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spade.com/reference/integrate-with-spades-api
- group: operate
  title: ''
  type: Support
  url: https://www.spade.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spade.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spade.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spade.com/privacy
- group: operate
  title: ''
  type: SLA
  url: https://www.spade.com/sla
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.spade.com/changelog/changelog
- group: operate
  href: https://artifacts.apis.io/spade/changelog/spade-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spade-changelog.yml
- group: auth
  href: https://artifacts.apis.io/spade/authentication/spade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spade-authentication.yml
- group: design
  href: https://artifacts.apis.io/spade/conventions/spade-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spade-conventions.yml
- group: start
  href: https://artifacts.apis.io/spade/sandbox/spade-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spade-sandbox.yml
- group: design
  href: https://artifacts.apis.io/spade/errors/spade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spade/lifecycle/spade-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spade-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spade/data-model/spade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spade-data-model.yml
- group: agent
  href: https://artifacts.apis.io/spade/llms/spade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spade-llms.txt
- group: agent
  href: https://artifacts.apis.io/spade/mcp/spade-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spade-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spade/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spade/asyncapi/spade-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spade-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/spade/agentic-access/spade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spade-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/spade/conformance/spade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spade-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.spade.com/security
- group: auth
  href: https://artifacts.apis.io/spade/security/spade-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spade-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spade/security/spade-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spade-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.spade.com/security
- group: auth
  href: https://artifacts.apis.io/spade/security/spade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spade-domain-security.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spadeapi.com
- group: company
  title: ''
  type: Blog
  url: https://blog.spade.com
- group: build
  title: ''
  type: Postman
  url: https://app.getpostman.com/run-collection/45578594-3ac97973-91ba-4d95-ad07-c058a347bddc
- group: agent
  href: https://artifacts.apis.io/spade/well-known/spade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spade-well-known.yml
- group: other
  href: https://artifacts.apis.io/spade/well-known/spade-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/spade-api-catalog.json
- group: other
  href: https://artifacts.apis.io/spade/a2a/spade-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/spade-a2a.yml
- group: operate
  href: https://artifacts.apis.io/spade/rate-limits/spade-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spade-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spade/plans/spade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spade-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/spade/terms/spade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spade/privacy/spade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spade/compliance/spade-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spade-compliance.yml
- group: other
  href: https://artifacts.apis.io/spade/eligibility/spade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spade-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/spade/data-license/spade-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spade-data-license.yml
created: '2026-07-17'
description: Spade is a real-time transaction enrichment and merchant intelligence platform for financial services. Its API transforms raw, messy card, transfer, and universal transaction records into clean, structured, verified merchant, location, and category data with sub-50ms latency. Fintechs, banks, and card issuers use Spade for authorization decisions, rewards attribution, recurring-payment detection, risk and fraud signals, spend analytics, and category personalization, plus merchant search and account/program/user/card-scoped action triggers. Spade operates east and west US sandbox and production environments and is SOC 2 Type II certified.
finops:
- has_sources: true
  method: derived
  name: Spade Finops
  primary_unit: ''
  service_category: ''
  slug: spade-finops
  template: true
image: https://spadewp.wpenginepowered.com/wp-content/uploads/2025/07/OpenGraph.webp
layout: provider
modified: '2026-08-14'
name: Spade
nav: Providers
network: true
overview: 'Spade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Card Enrichment API, Category Action Triggers API, Category Personalization API, and 5 more. Tagged areas include Company, Financial Services, Transaction Enrichment, Merchant Intelligence, and Payments.


  The Spade catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spade''s developer surface includes documentation, API reference, getting-started guide, support, pricing, changelog, authentication, and 37 more developer resources.'
plans:
- name: Spade Plans Pricing
  plan_count: 3
  slug: spade-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Spade Rate Limits
  slug: spade-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Spade API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 9
  slug: spade-rules
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.24
  coverage:
    artifact_dirs: 40
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 68.6
    developer_ergonomics: 67.4
    discoverability: 83.9
    operational_transparency: 73.8
  previous_composite: 69.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/spade/spade-2026-08-17T080423.png
security:
- kind: authentication
  name: Spade Authentication
  slug: spade-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Spade Domain Security
  slug: spade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spade Vulnerability Disclosure
  slug: spade-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Spade Trust Center
  slug: spade-trust-center
  summary_line: SOC 2 Type II
skill_count: 4
skills:
- name: Batch-enrich transactions with Spade
  slug: spade-batch-enrich
  url: https://artifacts.apis.io/spade/skills/spade-batch-enrich.md
- name: Enrich a card transaction with Spade
  slug: spade-enrich-card-transaction
  url: https://artifacts.apis.io/spade/skills/spade-enrich-card-transaction.md
- name: Search Spade's merchant database
  slug: spade-merchant-search
  url: https://artifacts.apis.io/spade/skills/spade-merchant-search.md
- name: Spade
  slug: spade-skill
  url: https://artifacts.apis.io/spade/skills/spade-skill.md
slug: spade
tags:
- Company
- Financial Services
- Transaction Enrichment
- Merchant Intelligence
- Payments
- Data Enrichment
- Fraud and Risk
- Fintech
- A2A
website: https://www.spade.com/
---
