---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Synchrony Financial Agentic Access
  operation_count: 9
  slug: synchrony-financial-agentic-access
  summary_line: 9 operations · 8 acting
api_count: 2
apis:
- description: The Synchrony Account Management API provides access to cardholder account information, enabling partners to retrieve account details, balance information, transaction history, and manage account serv
  name: Synchrony Account Management API
  slug: account-management
- baseURL: https://api.syf.com
  baseurl_source: declared
  description: Full credit card application submissions.
  name: Synchrony Financial Applications API
  slug: synchrony-financial-applications-api
- baseURL: https://api.syf.com
  baseurl_source: declared
  description: Retrieve application decisions.
  name: Synchrony Financial Decisions API
  slug: synchrony-financial-decisions-api
- baseURL: https://api.syf.com
  baseurl_source: declared
  description: Process customer account payments.
  name: Synchrony Financial Payments API
  slug: synchrony-financial-payments-api
- baseURL: https://api.syf.com
  baseurl_source: declared
  description: Soft-pull preapproval operations.
  name: Synchrony Financial Preapprovals API
  slug: synchrony-financial-preapprovals-api
- baseURL: https://api.syf.com
  baseurl_source: declared
  description: Place holds on credit for future purchase completions.
  name: Synchrony Financial Preauthorizations API
  slug: synchrony-financial-preauthorizations-api
- baseURL: https://api.syf.com
  baseurl_source: declared
  description: Authorize and capture purchase transactions.
  name: Synchrony Financial Purchases API
  slug: synchrony-financial-purchases-api
- baseURL: https://api.syf.com
  baseurl_source: declared
  description: Process refunds and credit adjustments.
  name: Synchrony Financial Refunds API
  slug: synchrony-financial-refunds-api
- baseURL: https://api.syf.com
  baseurl_source: declared
  description: Reverse and void transactions.
  name: Synchrony Financial Reversals API
  slug: synchrony-financial-reversals-api
artifact_total: 34
collections:
- collection_type: open
  name: Synchrony Financial Credit Authorization Applications API
  slug: open-synchrony-financial-applications-api
- collection_type: open
  name: Synchrony Financial Credit Authorization API
  slug: open-synchrony-financial-credit-authorization
- collection_type: open
  name: Synchrony Financial Credit Authorization Applications Decisions API
  slug: open-synchrony-financial-decisions-api
- collection_type: open
  name: Synchrony Financial Credit Authorization Applications Payments API
  slug: open-synchrony-financial-payments-api
- collection_type: open
  name: Synchrony Financial Credit Authorization Applications Preapprovals API
  slug: open-synchrony-financial-preapprovals-api
- collection_type: open
  name: Synchrony Financial Credit Authorization Applications Preauthorizations API
  slug: open-synchrony-financial-preauthorizations-api
- collection_type: open
  name: Synchrony Financial Credit Authorization Applications Purchases API
  slug: open-synchrony-financial-purchases-api
- collection_type: open
  name: Synchrony Financial Quickscreen Apply API
  slug: open-synchrony-financial-quickscreen-apply
- collection_type: open
  name: Synchrony Financial Credit Authorization Applications Refunds API
  slug: open-synchrony-financial-refunds-api
- collection_type: open
  name: Synchrony Financial Credit Authorization Applications Reversals API
  slug: open-synchrony-financial-reversals-api
common:
- group: commercial
  href: https://artifacts.apis.io/synchrony-financial/plans/synchrony-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synchrony-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/synchrony-financial/rate-limits/synchrony-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synchrony-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/synchrony-financial/finops/synchrony-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/synchrony-financial-finops.yml
- group: other
  href: https://artifacts.apis.io/synchrony-financial/capabilities/synchrony-financial-capability-edges.yml
  title: Synchrony Financial Business Capability Map
  type: CapabilityMap
  url: capabilities/synchrony-financial-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.synchrony.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.synchrony.com/help/faqs
- group: auth
  title: ''
  type: Security
  url: https://www.synchrony.com/s/vulnerability-disclosure
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synchrony.com/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/synchrony-financial/agentic-access/synchrony-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synchrony-financial-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/synchrony-financial/security/synchrony-financial-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/synchrony-financial-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/synchrony-financial/security/synchrony-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synchrony-financial-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/synchrony-financial/authentication/synchrony-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synchrony-financial-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synchrony-financial
- group: company
  title: ''
  type: Website
  url: https://www.synchrony.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.syf.com/
- group: start
  title: ''
  type: PortalProducts
  url: https://developer.syf.com/our-products
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.syf.com/terms-of-use
- group: start
  title: ''
  type: Sandbox
  url: https://developer.syf.com/
- group: design
  href: https://artifacts.apis.io/synchrony-financial/json-ld/synchrony-financial-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/synchrony-financial-context.jsonld
- group: design
  href: https://artifacts.apis.io/synchrony-financial/vocabulary/synchrony-financial-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synchrony-financial-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.synchrony.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/synchrony-financial/terms/synchrony-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synchrony-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/synchrony-financial/privacy/synchrony-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synchrony-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/synchrony-financial/eligibility/synchrony-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/synchrony-financial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/synchrony-financial/ai-preferences/synchrony-financial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/synchrony-financial-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/synchrony-financial/data-license/synchrony-financial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/synchrony-financial-data-license.yml
created: '2026-05-03'
description: Synchrony Financial is one of the nation's premier consumer financial services companies, providing a range of credit products through programs established with retailers, manufacturers, and merchants. Synchrony offers APIs enabling partners and retailers to integrate credit applications, authorizations, payments, loyalty, and account management into their digital commerce experiences.
examples:
- key_count: 2
  name: Synchrony Financial Credit Authorization Createpurchase Example
  slug: synchrony-financial-credit-authorization-createPurchase-example
- key_count: 2
  name: Synchrony Financial Quickscreen Apply Submitpreapproval Example
  slug: synchrony-financial-quickscreen-apply-submitPreapproval-example
finops:
- has_sources: true
  method: generated
  name: Synchrony Financial Finops
  primary_unit: ''
  service_category: Consumer Credit / Retail Finance
  slug: synchrony-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synchrony-financial.png
json_schemas:
- name: Credit Application
  property_count: 8
  slug: synchrony-financial-credit-application
- name: Transaction
  property_count: 11
  slug: synchrony-financial-transaction
json_structures:
- name: Synchrony Financial Transaction Structure
  property_count: 0
  slug: synchrony-financial-transaction-structure
jsonld:
- class_count: 24
  name: Synchrony Financial Context
  property_count: 2
  slug: synchrony-financial-context
layout: provider
modified: '2026-05-19'
name: Synchrony Financial
nav: Providers
network: true
overview: 'Synchrony Financial publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Applications API, Decisions API, Payments API, and 6 more. Tagged areas include Financial Services, Credit, Payments, Consumer Finance, and Retail Finance.


  The Synchrony Financial catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Synchrony Financial''s developer surface includes engineering blog, support, authentication, sandbox, and 22 more developer resources.'
plans:
- name: Synchrony Financial Plans Pricing
  plan_count: 1
  slug: synchrony-financial-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Synchrony Financial Rate Limits
  slug: synchrony-financial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Synchrony Financial — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: synchrony-financial-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Synchrony Financial API Rules
  rule_count: 11
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 7
  slug: synchrony-financial-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 27.3
    contract_quality: 63.9
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 14.3
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/synchrony-financial/synchrony-financial-2026-06-20T194826.png
security:
- kind: authentication
  name: Synchrony Financial Authentication
  slug: synchrony-financial-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Synchrony Financial Domain Security
  slug: synchrony-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Synchrony Financial Vulnerability Disclosure
  slug: synchrony-financial-vulnerability-disclosure
  summary_line: Bugcrowd
slug: synchrony-financial
tags:
- Financial Services
- Credit
- Payments
- Consumer Finance
- Retail Finance
website: https://www.synchrony.com
---
