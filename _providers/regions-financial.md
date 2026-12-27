---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Regions Financial Corporation Agentic Access
  operation_count: 8
  slug: regions-financial-agentic-access
  summary_line: 8 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.regions.com/v1
  baseurl_source: declared
  description: Consumer and business account balances and details
  name: regions-financial Account Information API
  slug: regions-financial-account-information-api
- baseURL: https://api.regions.com/v1
  baseurl_source: declared
  description: Customer consent management for data sharing
  name: regions-financial Consent API
  slug: regions-financial-consent-api
- baseURL: https://api.regions.com/v1
  baseurl_source: declared
  description: Customer profile and identity
  name: regions-financial Customer API
  slug: regions-financial-customer-api
- baseURL: https://api.regions.com/v1
  baseurl_source: declared
  description: Payment initiation and status
  name: regions-financial Payments API
  slug: regions-financial-payments-api
- baseURL: https://api.regions.com/v1
  baseurl_source: declared
  description: Account transaction history
  name: regions-financial Transactions API
  slug: regions-financial-transactions-api
artifact_total: 35
collections:
- collection_type: open
  name: Regions Open Banking Account Information API
  slug: open-regions-financial-account-information-api
- collection_type: open
  name: Regions Open Banking Account Information Consent API
  slug: open-regions-financial-consent-api
- collection_type: open
  name: Regions Open Banking Account Information Customer API
  slug: open-regions-financial-customer-api
- collection_type: open
  name: Regions Open Banking Account Information Payments API
  slug: open-regions-financial-payments-api
- collection_type: open
  name: Regions Open Banking Account Information Transactions API
  slug: open-regions-financial-transactions-api
- collection_type: open
  name: Regions Open Banking API
  slug: open-regions-open-banking
common:
- group: agent
  href: https://artifacts.apis.io/regions-financial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.regions.com/personal-banking/overdraft-grace/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.regions.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.regions.com/about-regions/privacy-security
- group: design
  href: https://artifacts.apis.io/regions-financial/rules/regions-financial-rules.yml
  title: ''
  type: Spectral
  url: rules/regions-financial-rules.yml
- group: design
  href: https://artifacts.apis.io/regions-financial/rules/regions-financial-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/regions-financial-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/regions-financial/json-ld/regions-financial-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/regions-financial-context.jsonld
- group: design
  href: https://artifacts.apis.io/regions-financial/vocabulary/regions-financial-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/regions-financial-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/regions-financial/data-model/regions-financial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/regions-financial-data-model.yml
- group: design
  href: https://artifacts.apis.io/regions-financial/errors/regions-financial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/regions-financial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/regions-financial/conformance/regions-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/regions-financial-conformance.yml
- group: other
  href: https://artifacts.apis.io/regions-financial/hosts/regions-financial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/regions-financial-hosts.yml
- group: build
  href: https://artifacts.apis.io/regions-financial/integrations/regions-financial-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/regions-financial-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/regions-financial/plans/regions-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/regions-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/regions-financial/rate-limits/regions-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/regions-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/regions-financial/finops/regions-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/regions-financial-finops.yml
- group: other
  href: https://artifacts.apis.io/regions-financial/capabilities/regions-financial-capability-edges.yml
  title: Regions Financial Corporation Business Capability Map
  type: CapabilityMap
  url: capabilities/regions-financial-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/regions-financial/agentic-access/regions-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/regions-financial-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/regions-financial/security/regions-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regions-financial-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/regions-financial/authentication/regions-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/regions-financial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/regions-financial/scopes/regions-financial-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/regions-financial-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.regions.com
- group: company
  title: ''
  type: Website
  url: https://www.regions.com/personal-banking
- group: company
  title: ''
  type: Website
  url: https://www.regions.com/commercial-banking
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regions-financial-corporation
description: Regions Financial Corporation is a member of the S&P 500 Index and one of the nation's largest full-service providers of consumer and commercial banking, wealth management, and mortgage products and services. Regions Bank is implementing open banking capabilities through a partnership with Axway's Amplify Open Banking solution, building APIs aligned to the Financial Data Exchange (FDX) standard to enable secure financial data sharing with fintech partners and third-party platforms. Regions joined FDX in 2021 and is targeting compliance with CFPB open banking rules by April 2027.
examples:
- key_count: 2
  name: Regions List Accounts Example
  slug: regions-list-accounts-example
- key_count: 2
  name: Regions List Transactions Example
  slug: regions-list-transactions-example
finops:
- has_sources: true
  method: generated
  name: Regions Financial Corporation Finops
  primary_unit: ''
  service_category: Banking
  slug: regions-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regions-financial.png
json_schemas:
- name: Account
  property_count: 8
  slug: regions-account
- name: Account
  property_count: 8
  slug: regions-financial-account
- name: Consent
  property_count: 6
  slug: regions-financial-consent
- name: Customer
  property_count: 6
  slug: regions-financial-customer
- name: PageInfo
  property_count: 4
  slug: regions-financial-page-info
- name: PaymentRequest
  property_count: 7
  slug: regions-financial-payment-request
- name: Payment
  property_count: 10
  slug: regions-financial-payment
- name: Transaction
  property_count: 12
  slug: regions-financial-transaction
- name: Transaction
  property_count: 12
  slug: regions-transaction
json_structures:
- name: Regions Account Structure
  property_count: 0
  slug: regions-account-structure
- name: Regions Transaction Structure
  property_count: 0
  slug: regions-transaction-structure
jsonld:
- class_count: 32
  name: Regions Financial Context
  property_count: 2
  slug: regions-financial-context
layout: provider
modified: '2026-05-19'
name: Regions Financial Corporation
nav: Providers
network: true
overview: 'Regions Financial Corporation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including regions-financial Account Information API, regions-financial Consent API, regions-financial Customer API, and 2 more. Tagged areas include Banking, Financial Services, Open Banking, FDX, and Consumer Banking.


  The Regions Financial Corporation catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Regions Financial Corporation''s developer surface includes support, authentication, and 23 more developer resources.'
plans:
- name: Regions Financial Corporation Plans Pricing
  plan_count: 1
  slug: regions-financial-plans-pricing
press:
- date: ''
  title: Regions Says AI Lifts Productivity 20% as Loan Growth Cools
  url: https://www.pymnts.com/earnings/2026/regions-says-ai-lifts-productivity-20percent-loan-growth-cools/
- date: ''
  title: Regions Bank Taps IBM's AI to Power Next Generation ...
  url: https://www.prnewswire.com/news-releases/regions-bank-taps-ibms-ai-to-power-next-generation-customer-service-300837762.html
- date: ''
  title: Regions Bank and CRE FinTech Blooma Collaborate to ...
  url: https://ir.regions.com/news-events/press-releases/news-details/2023/Regions-Bank-and-CRE-FinTech-Blooma-Collaborate-to-Modernize-Lending-Workflow-02-15-2023/default.aspx
- date: ''
  title: 'Generative Artificial Intelligence: The Next Disruptive ...'
  url: https://www.regions.com/-/media/pdfs/wealth-management/Generative-Artificial-Intelligence-6923V5.pdf?revision=3dff6e95-3e98-4aeb-b8be-0e7c3d4790d5
- date: ''
  title: Regions AI tool helps steer cross-selling
  url: https://www.americanbanker.com/news/regions-ai-tool-helps-steer-cross-selling
random_paper: 17
rate_limits:
- limit_count: 1
  name: Regions Financial Corporation Rate Limits
  slug: regions-financial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Regions Financial Corporation — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: regions-financial-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Regions Financial Corporation API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: regions-financial-rules
scopes:
- name: Regions Financial Corporation Scopes
  scope_count: 4
  slug: regions-financial-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.7
  coverage:
    artifact_dirs: 34
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 63.9
    developer_ergonomics: 18.0
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/regions-financial/regions-financial-2026-10-11T192417.png
security:
- kind: authentication
  name: Regions Financial Corporation Authentication
  slug: regions-financial-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Regions Financial Corporation Domain Security
  slug: regions-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: regions-financial-payments-process
  slug: regions-financial-payments-process
  url: https://artifacts.apis.io/regions-financial/skills/regions-financial-payments-process.md
slug: regions-financial
tags:
- Banking
- Financial Services
- Open Banking
- FDX
- Consumer Banking
- Wealth Management
- Fortune 500
website: https://www.regions.com
---
