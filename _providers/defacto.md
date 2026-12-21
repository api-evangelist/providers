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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Defacto Agentic Access
  operation_count: 77
  slug: defacto-agentic-access
  summary_line: 77 operations · 41 acting
api_count: 1
apis:
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Accounting API from Defacto — 1 operation(s) for accounting.
  name: Defacto Accounting API
  slug: defacto-accounting-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Billing API from Defacto — 4 operation(s) for billing.
  name: Defacto Billing API
  slug: defacto-billing-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Business and accounts API from Defacto — 1 operation(s) for business and accounts.
  name: Defacto Business and accounts API
  slug: defacto-business-and-accounts-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Counterparty API from Defacto — 2 operation(s) for counterparty.
  name: Defacto Counterparty API
  slug: defacto-counterparty-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Credit card API from Defacto — 6 operation(s) for credit card.
  name: Defacto Credit card API
  slug: defacto-credit-card-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Eligibility and credit limit API from Defacto — 6 operation(s) for eligibility and credit limit.
  name: Defacto Eligibility and credit limit API
  slug: defacto-eligibility-and-credit-limit-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Financial product API from Defacto — 1 operation(s) for financial product.
  name: Defacto Financial product API
  slug: defacto-financial-product-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Invoice API from Defacto — 4 operation(s) for invoice.
  name: Defacto Invoice API
  slug: defacto-invoice-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Loan API from Defacto — 7 operation(s) for loan.
  name: Defacto Loan API
  slug: defacto-loan-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Onboarding API from Defacto — 9 operation(s) for onboarding.
  name: Defacto Onboarding API
  slug: defacto-onboarding-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Payment API from Defacto — 3 operation(s) for payment.
  name: Defacto Payment API
  slug: defacto-payment-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Recollection API from Defacto — 5 operation(s) for recollection.
  name: Defacto Recollection API
  slug: defacto-recollection-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Repay API from Defacto — 1 operation(s) for repay.
  name: Defacto Repay API
  slug: defacto-repay-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Sharing business data API from Defacto — 5 operation(s) for sharing business data.
  name: Defacto Sharing business data API
  slug: defacto-sharing-business-data-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Subscription API from Defacto — 1 operation(s) for subscription.
  name: Defacto Subscription API
  slug: defacto-subscription-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Testing API from Defacto — 5 operation(s) for testing.
  name: Defacto Testing API
  slug: defacto-testing-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Translation API from Defacto — 2 operation(s) for translation.
  name: Defacto Translation API
  slug: defacto-translation-api
- baseURL: https://api.getdefacto.com
  baseurl_source: declared
  description: The Webhook API from Defacto — 2 operation(s) for webhook.
  name: Defacto Webhook API
  slug: defacto-webhook-api
artifact_total: 45
asyncapis:
- description: Event surface for the Defacto API. Defacto POSTs a JSON notification to the URL registered on a webhook subscription (POST /webhooks). Generated by API Evangelist from Defacto's documented webhook eve
  name: Defacto Webhooks
  slug: defacto-webhooks-asyncapi
- description: ''
  name: Defacto Webhooks
  slug: defacto-webhooks
collections:
- collection_type: open
  name: Defacto Accounting API
  slug: open-defacto-accounting-api
- collection_type: open
  name: Defacto Accounting Billing API
  slug: open-defacto-billing-api
- collection_type: open
  name: Defacto Accounting Business and accounts API
  slug: open-defacto-business-and-accounts-api
- collection_type: open
  name: Defacto Accounting Counterparty API
  slug: open-defacto-counterparty-api
- collection_type: open
  name: Defacto Accounting Credit card API
  slug: open-defacto-credit-card-api
- collection_type: open
  name: Defacto Accounting Eligibility and credit limit API
  slug: open-defacto-eligibility-and-credit-limit-api
- collection_type: open
  name: Defacto Accounting Financial product API
  slug: open-defacto-financial-product-api
- collection_type: open
  name: Defacto Accounting Invoice API
  slug: open-defacto-invoice-api
- collection_type: open
  name: Defacto Accounting Loan API
  slug: open-defacto-loan-api
- collection_type: open
  name: Defacto Accounting Onboarding API
  slug: open-defacto-onboarding-api
- collection_type: open
  name: Defacto Accounting Payment API
  slug: open-defacto-payment-api
- collection_type: open
  name: Defacto Accounting Recollection API
  slug: open-defacto-recollection-api
- collection_type: open
  name: Defacto Accounting Repay API
  slug: open-defacto-repay-api
- collection_type: open
  name: Defacto Accounting Sharing business data API
  slug: open-defacto-sharing-business-data-api
- collection_type: open
  name: Defacto Accounting Subscription API
  slug: open-defacto-subscription-api
- collection_type: open
  name: Defacto Accounting Testing API
  slug: open-defacto-testing-api
- collection_type: open
  name: Defacto Accounting Translation API
  slug: open-defacto-translation-api
- collection_type: open
  name: Defacto Accounting Webhook API
  slug: open-defacto-webhook-api
common:
- group: other
  href: https://artifacts.apis.io/defacto/capabilities/defacto-capability-edges.yml
  title: Defacto Business Capability Map
  type: CapabilityMap
  url: capabilities/defacto-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.getdefacto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.getdefacto.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.getdefacto.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.getdefacto.com/reference/make-your-first-loan
- group: operate
  title: ''
  type: Support
  url: https://help.getdefacto.com/fr/
- group: company
  title: ''
  type: Blog
  url: https://www.getdefacto.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.getdefacto.com/onboarding/select-country
- group: start
  title: ''
  type: Login
  url: https://app.getdefacto.com/authentication
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getdefacto.com/legal-mentions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getdefacto.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getdefacto.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/d3facto
- group: auth
  title: ''
  type: Compliance
  url: https://www.getdefacto.com/security
- group: agent
  href: https://artifacts.apis.io/defacto/llms/defacto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defacto-llms.txt
- group: auth
  href: https://artifacts.apis.io/defacto/authentication/defacto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/defacto-authentication.yml
- group: design
  href: https://artifacts.apis.io/defacto/conventions/defacto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/defacto-conventions.yml
- group: design
  href: https://artifacts.apis.io/defacto/conventions/defacto-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/defacto-conventions.yml
- group: design
  href: https://artifacts.apis.io/defacto/errors/defacto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/defacto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/defacto/lifecycle/defacto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/defacto-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/defacto/sandbox/defacto-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/defacto-sandbox.yml
- group: design
  href: https://artifacts.apis.io/defacto/conformance/defacto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/defacto-conformance.yml
- group: design
  href: https://artifacts.apis.io/defacto/data-model/defacto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/defacto-data-model.yml
- group: agent
  href: https://artifacts.apis.io/defacto/mcp/defacto-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/defacto-mcp.yml
- group: other
  href: https://artifacts.apis.io/defacto/overlays/defacto-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/defacto-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/defacto/asyncapi/defacto-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/defacto-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/defacto/asyncapi/defacto-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/defacto-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/defacto/skills/defacto-finance-an-invoice.md
  title: ''
  type: AgentSkill
  url: skills/defacto-finance-an-invoice.md
- group: agent
  href: https://artifacts.apis.io/defacto/skills/defacto-subscribe-to-webhooks.md
  title: ''
  type: AgentSkill
  url: skills/defacto-subscribe-to-webhooks.md
- group: agent
  href: https://artifacts.apis.io/defacto/agentic-access/defacto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/defacto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/defacto/security/defacto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/defacto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/defacto/security/defacto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defacto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getdefacto.com
- group: other
  href: https://artifacts.apis.io/defacto/compliance/defacto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/defacto-compliance.yml
created: '2026-07-17'
description: Defacto is an ACPR-authorized French fintech providing instant, embedded financing for small and medium-sized businesses across Europe. Through a single REST API, partners (marketplaces, neobanks, B2B SaaS, e-invoicing platforms) can onboard borrowers, test eligibility and credit limits, share business and bank-transaction data, create invoices, request and manage loans, handle repayments and recollection, issue credit cards, bill fees, and subscribe to webhooks. Defacto has powered over EUR 1B in financing for 12K+ SMBs through 15+ partners, with products spanning receivables, payables, pay-later, cash-in-now, and wallet financing. This profile was enriched by the API Evangelist pipeline from Defacto's public developer portal (developers.getdefacto.com).
image: https://cdn.prod.website-files.com/65186d27d0dcf0d8e7a48388/667d3748056d46d4dca39dfc_defacto-opengraph-en.jpg
layout: provider
modified: '2026-07-18'
name: Defacto
nav: Providers
network: true
overview: 'Defacto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounting API, Billing API, Business and accounts API, and 15 more. Tagged areas include Company, Fintech, Embedded Finance, Lending, and Working Capital.


  The Defacto catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Defacto''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 27 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Defacto API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 10
  slug: defacto-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.73
      facet: regulatory
      mean: 19.5
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.12
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 39.4
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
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
    regime: Payments
    regime_id: payments
    score: 24.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/defacto/defacto-2026-07-25T211617.png
security:
- kind: authentication
  name: Defacto Authentication
  slug: defacto-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Defacto Domain Security
  slug: defacto-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Defacto Trust Center
  slug: defacto-trust-center
  summary_line: ISO 27001:2022, GDPR, PSD2, ACPR authorization
skill_count: 2
skills:
- name: Finance an invoice with Defacto
  slug: defacto-finance-an-invoice
- name: Subscribe to Defacto webhooks
  slug: defacto-subscribe-to-webhooks
slug: defacto
tags:
- Company
- Fintech
- Embedded Finance
- Lending
- Working Capital
- Invoice Financing
- Credit
- B2B Payments
- Small Business
- France
- Europe
website: https://www.getdefacto.com
---
