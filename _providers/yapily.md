---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 2
  name: Yapily Agentic Access
  operation_count: 97
  slug: yapily-agentic-access
  summary_line: 97 operations · 51 acting · 2 human-in-the-loop
api_count: 6
apis:
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Discover and inspect the 2,000+ supported UK and European banks (ASPSPs), including supported features, payment methods, countries, BIC/BBAN identifiers, media assets, and authentication mechanisms.
  name: Yapily Institutions API
  slug: yapily-institutions-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Create, retrieve, revoke, and re-authorise PSD2 consents for AIS and PIS interactions across UK Open Banking and Berlin Group ASPSPs. Supports redirect, embedded, and decoupled flows.
  name: Yapily Consents and Authorisations API
  slug: yapily-consents-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Payment Initiation Service Provider (PISP) endpoints for initiating single, scheduled, periodic, bulk, and international payments directly from a customer's bank account. Single-use consent per paymen
  name: Yapily Payments API (PIS)
  slug: yapily-payments-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Transaction enrichment endpoints providing merchant detection, MCC categorisation, and spending insights across consumer and business accounts.
  name: Yapily Data Plus API
  slug: yapily-data-plus-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Application Beneficiaries Endpoints
  name: Yapily Application Beneficiaries API
  slug: yapily-application-beneficiaries-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Application Management endpoints help with creating and managing client sub-applications.
  name: Yapily Application Management API
  slug: yapily-application-management-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Before calling [Financial Data](#yapily-api-financial-data) or [Payments](#yapily-api-payments) endpoints, a consent from an end-user must be obtained. Consents are valid for up to 90 days for Financi
  name: Yapily Authorisations API
  slug: yapily-authorisations-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: The constraints endpoints can be used to retrieve institution specific data requirements and rules that will apply when performing other operations.
  name: Yapily Constraints API
  slug: yapily-constraints-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: In order to access a user's Financial Data, you are required to request an [Authorisation](#tag/Authorisations) from the user to share the account information the bank has. Once a `consent-token` is o
  name: Yapily Financial Data API
  slug: yapily-financial-data-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Hosted Consent Pages endpoints for data products
  name: Yapily Hosted Consent Pages API
  slug: yapily-hosted-consent-pages-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Hosted Payment Pages endpoints for payments products
  name: Yapily Hosted Payment Pages API
  slug: yapily-hosted-payment-pages-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: 'The Notifications endpoints provide an interactive way for user to receive notifications according to different event-types. This feature is currently in private beta. Please reach out if you require '
  name: Yapily Notifications API
  slug: yapily-notifications-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: User Beneficiaries Endpoints
  name: Yapily User Beneficiaries API
  slug: yapily-user-beneficiaries-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: The Users endpoints are used to manage each user (otherwise known as the PSU) in Yapily. Each user belongs to an Application and as a consequence, so do each `Consent` created for a particular `User`.
  name: Yapily Users API
  slug: yapily-users-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Variable Recurring Payments enables transfer of money between accounts held by the same person or transfer of money for business payments. In order to make Sweeping Variable Recurring Payments on beha
  name: Yapily Variable Recurring Payments API
  slug: yapily-variable-recurring-payments-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Webhook endpoints
  name: Yapily Webhooks API
  slug: yapily-webhooks-api
- baseURL: https://api.yapily.com
  baseurl_source: declared
  description: Hosted Variable Recurring Payment Pages endpoints for payments products
  name: Yapily Hosted VRP Pages API
  slug: yapily-hosted-vrp-pages-api
artifact_total: 72
asyncapis:
- description: ''
  name: Yapily Webhooks
  slug: yapily-webhooks
collections:
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries API
  slug: open-yapily-application-beneficiaries-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Application Management API
  slug: open-yapily-application-management-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Authorisations API
  slug: open-yapily-authorisations-api
- collection_type: open
  name: Yapily Beneficiaries API
  slug: open-yapily-beneficiaries-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Consents API
  slug: open-yapily-consents-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Constraints API
  slug: open-yapily-constraints-api
- collection_type: open
  name: Yapily Data Access API (AIS)
  slug: open-yapily-data-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Data Plus API
  slug: open-yapily-data-plus-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Financial Data API
  slug: open-yapily-financial-data-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Hosted Consent Pages API
  slug: open-yapily-hosted-consent-pages-api
- collection_type: open
  name: Yapily Hosted Pages API
  slug: open-yapily-hosted-pages-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Hosted Payment Pages API
  slug: open-yapily-hosted-payment-pages-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Institutions API
  slug: open-yapily-institutions-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Notifications API
  slug: open-yapily-notifications-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Payments API
  slug: open-yapily-payments-api
- collection_type: open
  name: Yapily Platform API
  slug: open-yapily-platform-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries User Beneficiaries API
  slug: open-yapily-user-beneficiaries-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Users API
  slug: open-yapily-users-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Variable Recurring Payments API
  slug: open-yapily-variable-recurring-payments-api
- collection_type: open
  name: Yapily Variable Recurring Payments API
  slug: open-yapily-vrp-api
- collection_type: open
  name: Yapily Beneficiaries Application Beneficiaries Webhooks API
  slug: open-yapily-webhooks-api
common:
- group: build
  href: https://artifacts.apis.io/yapily/packages/yapily-packages.yml
  title: ''
  type: Packages
  url: packages/yapily-packages.yml
- group: design
  href: https://artifacts.apis.io/yapily/rules/yapily-rules.yml
  title: ''
  type: Spectral
  url: rules/yapily-rules.yml
- group: design
  href: https://artifacts.apis.io/yapily/rules/yapily-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/yapily-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/yapily/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/yapily/asyncapi/yapily-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/yapily-webhooks.yml
- group: design
  href: https://artifacts.apis.io/yapily/data-model/yapily-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yapily-data-model.yml
- group: operate
  href: https://artifacts.apis.io/yapily/changelog/yapily-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yapily-changelog.yml
- group: design
  href: https://artifacts.apis.io/yapily/conventions/yapily-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/yapily-conventions.yml
- group: design
  href: https://artifacts.apis.io/yapily/conventions/yapily-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yapily-conventions.yml
- group: build
  href: https://artifacts.apis.io/yapily/errors/yapily-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/yapily-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/yapily/errors/yapily-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yapily-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yapily/conformance/yapily-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yapily-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yapily/llms/yapily-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yapily-llms.txt
- group: other
  href: https://artifacts.apis.io/yapily/a2a/yapily-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/yapily-a2a.yml
- group: agent
  href: https://artifacts.apis.io/yapily/well-known/yapily-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yapily-well-known.yml
- group: other
  href: https://artifacts.apis.io/yapily/hosts/yapily-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yapily-hosts.yml
- group: build
  href: https://artifacts.apis.io/yapily/integrations/yapily-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/yapily-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/yapily/vendors/yapily-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yapily-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.yapily.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yapily.com/legal/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.yapily.com/resources/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.yapily.com/api-reference/introduction
- group: other
  href: https://artifacts.apis.io/yapily/capabilities/yapily-capability-edges.yml
  title: Yapily Business Capability Map
  type: CapabilityMap
  url: capabilities/yapily-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yapily/agentic-access/yapily-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yapily-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yapily/security/yapily-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yapily-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yapily/authentication/yapily-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yapily-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.yapily.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yapily.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.yapily.com/getting-started/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yapily
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/yapily/yapily-openapi
- group: build
  title: ''
  type: SDKs
  url: https://github.com/yapily/yapily-sdk-java
- group: build
  title: ''
  type: SDKs
  url: https://github.com/yapily/yapily-sdk-python
- group: build
  title: ''
  type: SDKs
  url: https://github.com/yapily/yapily-sdk-nodejs
- group: build
  title: ''
  type: Tools
  url: https://github.com/yapily/helm-charts
- group: build
  title: ''
  type: Tools
  url: https://github.com/yapily/yapily-mulesoft-connector
- group: build
  title: ''
  type: Tools
  url: https://github.com/yapily/registration-scripts
- group: build
  title: ''
  type: Examples
  url: https://github.com/yapily/yapily-demo-pisp-flutter
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yapily.com/pricing
- group: commercial
  href: https://artifacts.apis.io/yapily/plans/yapily-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yapily-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yapily/rate-limits/yapily-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yapily-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yapily/finops/yapily-finops.yml
  title: ''
  type: FinOps
  url: finops/yapily-finops.yml
- group: design
  href: https://artifacts.apis.io/yapily/rules/yapily-rules.yml
  title: ''
  type: SpectralRules
  url: rules/yapily-rules.yml
- group: design
  href: https://artifacts.apis.io/yapily/vocabulary/yapily-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yapily-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://www.yapily.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/yapily/yapily-agent-plugin
created: 2026-05-25 00:00:00+00:00
description: Yapily provides a unified Open Banking API connecting to over 2,000 banks across the United Kingdom and Europe. The platform supports Account Information (AISP) and Payment Initiation (PISP) services, including variable recurring payments, transaction enrichment, and hosted consent pages. It is FCA‑authorised in the UK and regulated by the Bank of Lithuania for EU coverage, enabling enterprises to integrate banking data and payments without holding their own PSD2 licences. countries. The platform provides AISP (Account Information) and PISP (Payment Initiation) capabilities, Variable Recurring Payments (VRP), transaction enrichment (Data Plus), Account Validation, and Hosted Payment/Consent Pages. Yapily Connect Ltd is FCA-authorised in the UK and Yapily Connect UAB is authorised by the Bank of Lithuania for EU coverage, allowing customers to launch without holding their own PSD2 permissions.
examples:
- key_count: 3
  name: Yapily Create Payment Example
  slug: yapily-create-payment-example
- key_count: 3
  name: Yapily Get Account Transactions Example
  slug: yapily-get-account-transactions-example
- key_count: 3
  name: Yapily Get Institutions Example
  slug: yapily-get-institutions-example
finops:
- has_sources: true
  method: derived
  name: Yapily Finops
  primary_unit: ''
  service_category: ''
  slug: yapily-finops
  template: true
image: https://www.yapily.com/favicon.ico
json_schemas:
- name: Yapily AccountBalance
  property_count: 5
  slug: yapily-account-balance
- name: Yapily Account
  property_count: 13
  slug: yapily-account
- name: ApiResponseOfCreateTransactionsCategorisationRequest
  property_count: 2
  slug: yapily-api-response-of-create-transactions-categorisation-request
- name: ApiResponseOfGetCategorisedTransactionsRequest
  property_count: 3
  slug: yapily-api-response-of-get-categorised-transactions-request
- name: Yapily Consent
  property_count: 20
  slug: yapily-consent
- name: GetCategoriesResponse
  property_count: 1
  slug: yapily-get-categories-response
- name: HostedVrpCommercialRiskDetails
  property_count: 6
  slug: yapily-hosted-vrp-commercial-risk-details
- name: HostedVrpControlParameters
  property_count: 4
  slug: yapily-hosted-vrp-control-parameters
- name: HostedVrpInitiationDetails
  property_count: 5
  slug: yapily-hosted-vrp-initiation-details
- name: Yapily Institution
  property_count: 8
  slug: yapily-institution
- name: Payee Details
  property_count: 6
  slug: yapily-payee
- name: Payer Details
  property_count: 3
  slug: yapily-payer
- name: Yapily PaymentResponse
  property_count: 32
  slug: yapily-payment-response
- name: Yapily Transaction
  property_count: 25
  slug: yapily-transaction
json_structures:
- name: Yapily Account Structure
  property_count: 0
  slug: yapily-account-structure
- name: Yapily Payment Structure
  property_count: 0
  slug: yapily-payment-structure
jsonld:
- class_count: 40
  name: Yapily Context
  property_count: 1
  slug: yapily-context
layout: provider
modified: '2026-05-25'
name: Yapily
nav: Providers
network: true
overview: 'Yapily publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Institutions API, Consents and Authorisations API, Payments API (PIS), and 14 more. Tagged areas include Open Banking, AISP, PISP, Payments, and Account Information.


  The Yapily catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Yapily''s developer surface includes changelog, API reference, authentication, documentation, getting-started guide, tooling, code examples, and 39 more developer resources.'
plans:
- name: Yapily Plans Pricing
  plan_count: 0
  slug: yapily-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Yapily Rate Limits
  slug: yapily-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Yapily — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: yapily-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Yapily API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: yapily-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.41
  coverage:
    artifact_dirs: 43
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 81.1
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.2
      total: 17
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yapily/yapily-2026-06-20T201736.png
security:
- kind: authentication
  name: Yapily Authentication
  slug: yapily-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Yapily Domain Security
  slug: yapily-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: yapily-create-and-approve-beneficiary
  slug: yapily-create-and-approve-beneficiary
  url: https://artifacts.apis.io/yapily/skills/yapily-create-and-approve-beneficiary.md
- name: yapily-create-and-list-application-beneficiaries
  slug: yapily-create-and-list-application-beneficiaries
  url: https://artifacts.apis.io/yapily/skills/yapily-create-and-list-application-beneficiaries.md
- name: yapily-create-and-retrieve-user
  slug: yapily-create-and-retrieve-user
  url: https://artifacts.apis.io/yapily/skills/yapily-create-and-retrieve-user.md
- name: yapily-payments-create-and-retrieve
  slug: yapily-payments-create-and-retrieve
  url: https://artifacts.apis.io/yapily/skills/yapily-payments-create-and-retrieve.md
- name: yapily-webhook-management
  slug: yapily-webhook-management
  url: https://artifacts.apis.io/yapily/skills/yapily-webhook-management.md
slug: yapily
tags:
- Open Banking
- AISP
- PISP
- Payments
- Account Information
- Variable Recurring Payments
- Financial Services
- PSD2
- FCA
- Berlin Group
- United Kingdom
- Europe
- Fintech
website: https://www.yapily.com/
---
