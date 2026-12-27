---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 10
apis:
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: EAPP API Health Check and Annuity (Annuity app validation, app processing, payment processing, TOA, eApp, and suitability) services Health check
  name: Zinnia Annuity Health Check API
  slug: zinnia-annuity-health-check-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: EAPP API Version 1
  name: Zinnia Annuity Version 1 API
  slug: zinnia-annuity-version-1-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: EAPP API Version 2
  name: Zinnia Annuity Version 2 API
  slug: zinnia-annuity-version-2-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Attachment operations for transaction documents.
  name: Zinnia Attachment API
  slug: zinnia-attachment-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The Authorization Status Update API from Zinnia — 1 operation(s) for authorization status update.
  name: Zinnia Authorization Status Update API
  slug: zinnia-authorization-status-update-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Manages cases for all processes
  name: Zinnia Case Instance API
  slug: zinnia-case-instance-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The ClientCase API from Zinnia — 9 operation(s) for clientcase.
  name: Zinnia Client Case API
  slug: zinnia-clientcase-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Comment management operations (save, list, and delete transaction comments)
  name: Zinnia Comments API
  slug: zinnia-comments-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Dataset operations
  name: Zinnia Dataset API
  slug: zinnia-dataset-api
- baseURL: https://api.zinnia.io
  baseurl_source: contract
  description: Get policy details
  name: Zinnia Details API
  slug: zinnia-details-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The Documents V2 API from Zinnia — 3 operation(s) for documents v2.
  name: Zinnia Documents V2 API
  slug: zinnia-documents-v2-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The Documents V3 API from Zinnia — 4 operation(s) for documents v3.
  name: Zinnia Documents V3 API
  slug: zinnia-documents-v3-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Financial Transactions
  name: Zinnia Financial Transactions API
  slug: zinnia-financial-transactions-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Zinnia — 2 operation(s) for health.
  name: Zinnia Health API
  slug: zinnia-health-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Hybrid-IUL/Term product illustrations
  name: Zinnia Hybrid-IUL-Term (HIT) Illustrations API
  slug: zinnia-hybrid-iul-term-hit-illustrations-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: API Endpoints for use by the internal illustration engines
  name: Zinnia Illustration Engine API
  slug: zinnia-illustration-engine-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Term Life product illustrations
  name: Zinnia Indexed Universal Life (IUL) Illustrations API
  slug: zinnia-indexed-universal-life-iul-illustrations-api
- baseURL: https://api.zinnia.io
  baseurl_source: contract
  description: Get policy metrics
  name: Zinnia Metrics API
  slug: zinnia-metrics-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: New Business Annuity Application Submission API Version 3
  name: Zinnia New Business Annuity API
  slug: zinnia-new-business-annuity-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The New Business Life API from Zinnia — 1 operation(s) for new business life.
  name: Zinnia New Business Life API
  slug: zinnia-new-business-life-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: New Business Orchestration Services Version 1
  name: Zinnia New Business Transactions V1 API
  slug: zinnia-new-business-transactions-v1-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: New Business Orchestration Services Version 2
  name: Zinnia New Business Transactions V2 API
  slug: zinnia-new-business-transactions-v2-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Non Financial Transactions
  name: Zinnia Non Financial Transactions API
  slug: zinnia-non-financial-transactions-api
- baseURL: https://api.zinnia.io
  baseurl_source: contract
  description: Get policy overview
  name: Zinnia Overview API
  slug: zinnia-overview-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: All Apis related to policy operations
  name: Zinnia Policy - Transactions API
  slug: zinnia-policy-transactions-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The Product API from Zinnia — 1 operation(s) for product.
  name: Zinnia Product API
  slug: zinnia-product-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The product-eligibility API from Zinnia — 1 operation(s) for product-eligibility.
  name: Zinnia Product Eligibility API
  slug: zinnia-product-eligibility-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The Product V2 API from Zinnia — 2 operation(s) for product v2.
  name: Zinnia Product V2 API
  slug: zinnia-product-v2-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Ref-Data
  name: Zinnia Ref Data API
  slug: zinnia-ref-data-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The Reference Schemas API from Zinnia — 3 operation(s) for reference schemas.
  name: Zinnia Reference Schemas API
  slug: zinnia-reference-schemas-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Reviewer workflow actions (Approved, Declined, Terminate) forwarded to the product order-entry service
  name: Zinnia Reviewer Action API
  slug: zinnia-revieweraction-api
- baseURL: https://api.zinnia.io
  baseurl_source: contract
  description: Search for policies
  name: Zinnia Search API
  slug: zinnia-search-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The TaxForms V2 API from Zinnia — 2 operation(s) for taxforms v2.
  name: Zinnia TaxForms V2 API
  slug: zinnia-taxforms-v2-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The TaxForms V3 API from Zinnia — 2 operation(s) for taxforms v3.
  name: Zinnia TaxForms V3 API
  slug: zinnia-taxforms-v3-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Term Life product illustrations
  name: Zinnia Term Life (TL) Illustrations API
  slug: zinnia-term-life-tl-illustrations-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Transaction management operations
  name: Zinnia Transaction API
  slug: zinnia-transaction-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: The TransactionData API from Zinnia — 1 operation(s) for transactiondata.
  name: Zinnia Transaction Data API
  slug: zinnia-transactiondata-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Eligibility evaluation for different operations
  name: Zinnia Transactions Eligibility API
  slug: zinnia-transactions-eligibility-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  conformant_ops: 0
  description: Utility operations
  name: Zinnia Utility API
  slug: zinnia-utility-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Whole Life product illustrations
  name: Zinnia Whole Life (WL) Illustrations API
  slug: zinnia-whole-life-wl-illustrations-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: 'E-signature for DocuSign: load recipients, submit the case, poll signer status, cancel ceremony (void envelope; Pending), and retrigger signing email when in progress'
  name: Zinnia Esignature API
  slug: zinnia-esignature-api
- baseURL: https://qa.api.zinnia.io
  baseurl_source: declared
  description: Product pricing retrieval for a transaction
  name: Zinnia Product Pricing API
  slug: zinnia-product-pricing-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/zinnia/capabilities/zinnia-capability-edges.yml
  title: Zinnia Business Capability Map
  type: CapabilityMap
  url: capabilities/zinnia-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/zinnia/overlays/zinnia-policy-transactions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zinnia-policy-transactions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zinnia/overlays/zinnia-policy-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zinnia-policy-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zinnia/overlays/zinnia-market-connect-order-entry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zinnia-market-connect-order-entry-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zinnia/overlays/zinnia-illustration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zinnia-illustration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zinnia/overlays/zinnia-documents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zinnia-documents-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zinnia/overlays/zinnia-new-business-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zinnia-new-business-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zinnia/overlays/zinnia-new-business-annuity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zinnia-new-business-annuity-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zinnia/overlays/zinnia-product-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zinnia-product-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zinnia/overlays/zinnia-case-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zinnia-case-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zinnia/overlays/zinnia-illustration-client-cases-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zinnia-illustration-client-cases-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/zinnia/security/zinnia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zinnia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zinnia/authentication/zinnia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zinnia-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://zinnia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.zinnia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.zinnia.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.zinnia.com/
- group: company
  title: ''
  type: Blog
  url: https://zinnia.com/insights
- group: operate
  title: ''
  type: Support
  url: https://zinnia.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zinnia.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zinnia.com/privacy-policy
- group: other
  title: ''
  type: OpenIDConnect
  url: https://login.zinnia.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/zinnia/scopes/zinnia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zinnia-scopes.yml
- group: design
  href: https://artifacts.apis.io/zinnia/conventions/zinnia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zinnia-conventions.yml
- group: design
  href: https://artifacts.apis.io/zinnia/errors/zinnia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zinnia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zinnia/data-model/zinnia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zinnia-data-model.yml
- group: design
  href: https://artifacts.apis.io/zinnia/lifecycle/zinnia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zinnia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zinnia/changelog/zinnia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zinnia-changelog.yml
- group: design
  href: https://artifacts.apis.io/zinnia/conformance/zinnia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zinnia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zinnia/well-known/zinnia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zinnia-well-known.yml
- group: agent
  href: https://artifacts.apis.io/zinnia/llms/zinnia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zinnia-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developers.zinnia.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/zinnia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/zinnia/plans/zinnia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zinnia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zinnia/rate-limits/zinnia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zinnia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zinnia/terms/zinnia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zinnia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zinnia/privacy/zinnia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zinnia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zinnia/eligibility/zinnia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zinnia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zinnia/data-license/zinnia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zinnia-data-license.yml
created: '2026-09-13'
description: Zinnia is an Eldridge-backed insurance technology and third-party administration company that provides the policy administration, new business, order entry, illustration, document and in-force servicing infrastructure behind a large share of the US life insurance and annuity market. Formerly SE2, and now the parent of Policygenius, Ebix's life and annuity software assets, AnnuityNet, VitalQuote, WinFlex, SmartOffice and Zahara, Zinnia runs an enterprise API gateway at api.zinnia.io and publishes ten OpenAPI contracts on a Kong developer portal at developers.zinnia.com covering case management, enterprise documents, illustration generation, product configuration, new business for life and annuity, Market Connect headless order entry, policy detail, and 102 policy transaction operations. Zinnia contributed its Enterprise API framework to the Insured Retirement Institute, whose first four standardized in-force annuity transaction APIs are built on it.
finops:
- has_sources: true
  method: derived
  name: Zinnia Finops
  primary_unit: ''
  service_category: ''
  slug: zinnia-finops
  template: true
image: https://zinnia.com/assets/brand/zinnia-logo-horizontal-full-color.svg
layout: provider
modified: '2026-09-13'
name: Zinnia
nav: Providers
network: true
overview: 'Zinnia publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Annuity Health Check API, Annuity Version 1 API, Annuity Version 2 API, and 39 more. Tagged areas include Insurance, Life Insurance, Annuities, Policy Administration, and Insurtech.


  The Zinnia catalog on APIs.io includes 1 Spectral governance ruleset.


  Zinnia''s developer surface includes authentication, documentation, API reference, engineering blog, support, changelog, and 33 more developer resources.'
plans:
- name: Zinnia Plans Pricing
  plan_count: 0
  slug: zinnia-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Zinnia Rate Limits
  slug: zinnia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Zinnia API Rules
  rule_count: 57
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 18
  slug: zinnia-rules
scopes:
- name: Zinnia Scopes
  scope_count: 14
  slug: zinnia-scopes
  summary_line: 14 scopes
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.58
      facet: regulatory
      mean: 16.6
      score: 33.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.82
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 61.1
    developer_ergonomics: 45.9
    discoverability: 78.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 33.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zinnia/zinnia-2026-10-11T195241.png
security:
- kind: authentication
  name: Zinnia Authentication
  slug: zinnia-authentication
  summary_line: openIdConnect/http · 3 schemes
- kind: domain-security
  name: Zinnia Domain Security
  slug: zinnia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: zinnia-document-lifecycle
  slug: zinnia-document-lifecycle
  url: https://artifacts.apis.io/zinnia/skills/zinnia-document-lifecycle.md
- name: zinnia-one-time-withdrawal
  slug: zinnia-one-time-withdrawal
  url: https://artifacts.apis.io/zinnia/skills/zinnia-one-time-withdrawal.md
- name: zinnia-order-entry-submission
  slug: zinnia-order-entry-submission
  url: https://artifacts.apis.io/zinnia/skills/zinnia-order-entry-submission.md
- name: zinnia-policy-inquiry
  slug: zinnia-policy-inquiry
  url: https://artifacts.apis.io/zinnia/skills/zinnia-policy-inquiry.md
- name: zinnia-systematic-withdrawal-program
  slug: zinnia-systematic-withdrawal-program
  url: https://artifacts.apis.io/zinnia/skills/zinnia-systematic-withdrawal-program.md
slug: zinnia
tags:
- Insurance
- Life Insurance
- Annuities
- Policy Administration
- Insurtech
- Financial Services
- Third Party Administration
- New Business
- Order Entry
- Document Management
- Underwriting
- Enterprise
website: https://zinnia.com/
---
