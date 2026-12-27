---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Itaú Unibanco Agentic Access
  operation_count: 19
  slug: itau-unibanco-agentic-access
  summary_line: 19 operations
api_count: 16
apis:
- description: 'Itaú''s corporate API catalog on Itaú for Developers: Pix receipts and payments, payment initiation, payroll-deductible credit (consignado), credit recovery, collateral lookup, treasury bank cash suppl'
  name: Itaú for Developers Corporate APIs
  slug: corporate-apis
- baseURL: https://api.itau/open-banking/channels/v2
  baseurl_source: declared
  description: Operações para listagem de contas.
  name: Itaú Unibanco Accounts API
  phrasing_intents:
  - id: getPersonalAccounts
    intent: List a natural person's accounts
    question: What accounts does a natural person have?
  - id: getBusinessAccounts
    intent: List a legal entity's accounts
    question: What accounts does a business have?
  phrasing_ops: 2
  slug: itau-unibanco-accounts-api
- baseURL: https://api.itau/open-banking/channels/v2
  baseurl_source: declared
  description: Operações para listagem de canais de atendimento
  name: Itaú Unibanco Channels API
  phrasing_intents:
  - id: getBankingAgents
    intent: List the bank's correspondents
    question: Which correspondents does the bank have?
  - id: getBranches
    intent: List the bank's branches
    question: Where are the bank's branches located?
  - id: getElectronicChannels
    intent: List the bank's electronic channels
    question: What electronic channels does the bank offer?
  - id: getPhoneChannels
    intent: List the bank's phone channels
    question: Which phone lines can customers call?
  - id: getSharedAutomatedTellerMachines
    intent: List shared ATMs
    question: Where are the shared ATMs located?
  phrasing_ops: 5
  slug: itau-unibanco-channels-api
- baseURL: https://api.itau/open-banking/channels/v2
  baseurl_source: declared
  description: Operações para listagem de cartões de crédito.
  name: Itaú Unibanco Credit Cards API
  phrasing_intents:
  - id: getPersonalCreditCards
    intent: List personal credit cards
    question: Which credit cards are issued to me as an individual?
  - id: getBusinessCreditCards
    intent: List business credit cards
    question: Which credit cards are issued to my company?
  phrasing_ops: 2
  slug: itau-unibanco-credit-cards-api
- baseURL: https://api.itau/open-banking/channels/v2
  baseurl_source: declared
  description: The Discovery API from Itaú Unibanco — 2 operation(s) for discovery.
  name: Itaú Unibanco Discovery API
  phrasing_intents:
  - id: getStatus
    intent: Check the status of the Open Finance APIs
    question: Is the Open Finance API up and running?
  - id: getOutage
    intent: List outages affecting the Open Finance APIs
    question: Which Open Finance APIs are currently down?
  phrasing_ops: 2
  slug: itau-unibanco-discovery-api
- baseURL: https://api.itau/open-banking/channels/v2
  baseurl_source: declared
  description: Operações para listagem financiamentos
  name: Itaú Unibanco Financings API
  phrasing_intents:
  - id: getPersonalFinancings
    intent: List personal loans
    question: Which personal financing products are available to individuals?
  - id: getBusinessFinancings
    intent: List business loans
    question: What business financing products exist?
  phrasing_ops: 2
  slug: itau-unibanco-financings-api
- baseURL: https://api.itau/open-banking/channels/v2
  baseurl_source: declared
  description: Operações para listagem de Direitos Creditórios Descontados.
  name: Itaú Unibanco Invoice Financings API
  phrasing_intents:
  - id: getPersonalInvoiceFinancings
    intent: List a natural person's discounted receivables
    question: Which discounted receivables does a natural person have?
  - id: getBusinessInvoiceFinancings
    intent: List a legal entity's discounted receivables
    question: What discounted receivables does a company hold?
  phrasing_ops: 2
  slug: itau-unibanco-invoice-financings-api
- baseURL: https://api.itau/open-banking/channels/v2
  baseurl_source: declared
  description: Operações para listagem empréstimos
  name: Itaú Unibanco Loans API
  phrasing_intents:
  - id: getPersonalLoans
    intent: List personal loans
    question: Which personal loans does a natural person have?
  - id: getBusinessLoans
    intent: List business loans
    question: Which business loans does a legal entity have?
  phrasing_ops: 2
  slug: itau-unibanco-loans-api
- baseURL: https://api.itau/open-banking/channels/v2
  baseurl_source: declared
  description: The Unarranged Account Overdraft API from Itaú Unibanco — 2 operation(s) for unarranged account overdraft.
  name: Itaú Unibanco Unarranged Account Overdraft API
  phrasing_intents:
  - id: getPersonalUnarrangedAccountOverdraft
    intent: List personal unarranged overdrafts
    question: Which unarranged overdrafts has a natural person had?
  - id: getBusinessUnarrangedAccountOverdraft
    intent: List business unarranged overdrafts
    question: What unarranged overdrafts has a legal entity had?
  phrasing_ops: 2
  slug: itau-unibanco-unarranged-account-overdraft-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/itau-unibanco/capabilities/itau-unibanco-capability-edges.yml
  title: Itaú Unibanco Business Capability Map
  type: CapabilityMap
  url: capabilities/itau-unibanco-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/itau-unibanco/agentic-access/itau-unibanco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/itau-unibanco-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/itau-unibanco/rules/itau-unibanco-rules.yml
  title: ''
  type: Spectral
  url: rules/itau-unibanco-rules.yml
- group: design
  href: https://artifacts.apis.io/itau-unibanco/json-ld/itau-unibanco-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/itau-unibanco-context.jsonld
- group: design
  href: https://artifacts.apis.io/itau-unibanco/vocabulary/itau-unibanco-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/itau-unibanco-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/itau-unibanco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/itau-unibanco/data-model/itau-unibanco-data-model.yml
  title: ''
  type: DataModel
  url: data-model/itau-unibanco-data-model.yml
- group: design
  href: https://artifacts.apis.io/itau-unibanco/conventions/itau-unibanco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/itau-unibanco-conventions.yml
- group: start
  href: https://artifacts.apis.io/itau-unibanco/sandbox/itau-unibanco-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/itau-unibanco-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/itau-unibanco/lifecycle/itau-unibanco-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/itau-unibanco-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://devportal.itau.com.br/nossas-apis/openfinance
- group: design
  href: https://artifacts.apis.io/itau-unibanco/lifecycle/itau-unibanco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/itau-unibanco-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/itau-unibanco/errors/itau-unibanco-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/itau-unibanco-problem-types.yml
- group: design
  href: https://artifacts.apis.io/itau-unibanco/conformance/itau-unibanco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itau-unibanco-conformance.yml
- group: other
  href: https://artifacts.apis.io/itau-unibanco/overlays/itau-unibanco-open-finance-channels-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/itau-unibanco-open-finance-channels-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/itau-unibanco/llms/itau-unibanco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itau-unibanco-llms.txt
- group: other
  href: https://artifacts.apis.io/itau-unibanco/hosts/itau-unibanco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itau-unibanco-hosts.yml
- group: other
  href: https://artifacts.apis.io/itau-unibanco/vendors/itau-unibanco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itau-unibanco-vendors.yml
- group: auth
  href: https://artifacts.apis.io/itau-unibanco/authentication/itau-unibanco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/itau-unibanco-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.itau.com.br
- group: auth
  href: https://artifacts.apis.io/itau-unibanco/security/itau-unibanco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itau-unibanco-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devportal.itau.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://devportal.itau.com.br/conheca-o-portal
- group: start
  title: ''
  type: GettingStarted
  url: https://devportal.itau.com.br/como-se-conectar-as-apis-itau
- group: operate
  title: ''
  type: Support
  url: https://devportal.itau.com.br/suportefaq
- group: start
  title: ''
  type: SignUp
  url: https://devportal.itau.com.br/baas/#/create-account/personal-information
- group: start
  title: ''
  type: Login
  url: https://devportal.itau.com.br/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devportal.itau.com.br/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devportal.itau.com.br/politicas
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/itau
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/itau
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/itau
- group: commercial
  href: https://artifacts.apis.io/itau-unibanco/terms/itau-unibanco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/itau-unibanco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/itau-unibanco/privacy/itau-unibanco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/itau-unibanco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/itau-unibanco/eligibility/itau-unibanco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/itau-unibanco-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/itau-unibanco/ai-preferences/itau-unibanco-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/itau-unibanco-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/itau-unibanco/data-license/itau-unibanco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/itau-unibanco-data-license.yml
created: '2026-10-18'
description: Itaú Unibanco Holding S.A. (CNPJ 60.872.504/0001-23, São Paulo, Brazil) is Brazil's largest private bank, describing itself as the largest bank in Latin America. Through its developer portal, Itaú for Developers (devportal.itau.com.br), it offers companies APIs for Pix receipts and payments, payment initiation, payroll-deductible credit (consignado), credit recovery, collateral lookup, treasury bank cash supply, third-party fund custody, foreign exchange and trade, plus Open Finance and managed file transfer, with a sandbox environment, self-registration and getting-started guides covering credentials and dynamic certificates.
finops:
- has_sources: true
  method: derived
  name: Itaú Unibanco Finops
  primary_unit: ''
  service_category: ''
  slug: itau-unibanco-finops
  template: true
image: https://avatars.githubusercontent.com/u/74078611?v=4
json_schemas:
- name: BusinessCreditCardResponse
  property_count: 3
  slug: itau-unibanco-business-credit-card-response
- name: PersonalCreditCardResponse
  property_count: 3
  slug: itau-unibanco-personal-credit-card-response
- name: ResponseBankingAgentsList
  property_count: 3
  slug: itau-unibanco-response-banking-agents-list
- name: ResponseBranchesList
  property_count: 3
  slug: itau-unibanco-response-branches-list
- name: ResponseBusinessAccounts
  property_count: 3
  slug: itau-unibanco-response-business-accounts
- name: ResponseBusinessFinancings
  property_count: 3
  slug: itau-unibanco-response-business-financings
- name: ResponseBusinessInvoiceFinancings
  property_count: 3
  slug: itau-unibanco-response-business-invoice-financings
- name: ResponseBusinessLoans
  property_count: 3
  slug: itau-unibanco-response-business-loans
- name: ResponseBusinessUnarrangedAccountOverdraft
  property_count: 3
  slug: itau-unibanco-response-business-unarranged-account-overdraft
- name: ResponseDiscoveryOutageList
  property_count: 3
  slug: itau-unibanco-response-discovery-outage-list
- name: ResponseDiscoveryStatusList
  property_count: 3
  slug: itau-unibanco-response-discovery-status-list
- name: ResponseElectronicChannelsList
  property_count: 3
  slug: itau-unibanco-response-electronic-channels-list
- name: ResponsePersonalAccounts
  property_count: 3
  slug: itau-unibanco-response-personal-accounts
- name: ResponsePersonalFinancings
  property_count: 3
  slug: itau-unibanco-response-personal-financings
- name: ResponsePersonalLoans
  property_count: 3
  slug: itau-unibanco-response-personal-loans
- name: ResponsePersonalUnarrangedAccountOverdraft
  property_count: 3
  slug: itau-unibanco-response-personal-unarranged-account-overdraft
- name: ResponsePhoneChannelsList
  property_count: 3
  slug: itau-unibanco-response-phone-channels-list
jsonld:
- class_count: 119
  name: Itau Unibanco Context
  property_count: 101
  slug: itau-unibanco-context
layout: provider
modified: '2026-10-18'
name: Itaú Unibanco
nav: Providers
network: true
overview: 'Itaú Unibanco publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Channels API, Credit Cards API, and 6 more. Tagged areas include Company, Banking, Financial Services, Payments, and Pix.


  The Itaú Unibanco catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Itaú Unibanco''s developer surface includes sandbox, authentication, documentation, getting-started guide, support, signup flow, YouTube channel, and 30 more developer resources.'
plans:
- name: Itaú Unibanco Plans Pricing
  plan_count: 0
  slug: itau-unibanco-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Itaú Unibanco Rate Limits
  slug: itau-unibanco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Itaú Unibanco API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: itau-unibanco-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 20.4
      score: 17.6
      weight: 0.15
    base: 44.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.79
  coverage:
    artifact_dirs: 43
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 37.8
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/itau-unibanco/itau-unibanco-2026-11-03T134052.png
security:
- kind: authentication
  name: Itaú Unibanco Authentication
  slug: itau-unibanco-authentication
  summary_line: apiKey/oauth2/mtls · 2 schemes
- kind: domain-security
  name: Itaú Unibanco Domain Security
  slug: itau-unibanco-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: itau-unibanco-check-api-status
  slug: itau-unibanco-check-api-status
  url: https://artifacts.apis.io/itau-unibanco/skills/itau-unibanco-check-api-status.md
- name: itau-unibanco-compare-account-products
  slug: itau-unibanco-compare-account-products
  url: https://artifacts.apis.io/itau-unibanco/skills/itau-unibanco-compare-account-products.md
- name: itau-unibanco-compare-credit-products
  slug: itau-unibanco-compare-credit-products
  url: https://artifacts.apis.io/itau-unibanco/skills/itau-unibanco-compare-credit-products.md
- name: itau-unibanco-find-service-channels
  slug: itau-unibanco-find-service-channels
  url: https://artifacts.apis.io/itau-unibanco/skills/itau-unibanco-find-service-channels.md
slug: itau-unibanco
tags:
- Company
- Banking
- Financial Services
- Payments
- Pix
- Open Finance
- Brazil
- Foreign Exchange
- Credit
website: https://www.itau.com.br
---
