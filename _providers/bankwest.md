---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: na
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bankwest Agentic Access
  operation_count: 19
  slug: bankwest-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://open-api.bankwest.com.au/bwpublic/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Bankwest Banking Account Balances API
  slug: bankwest-banking-account-balances-api
- baseURL: https://open-api.bankwest.com.au/bwpublic/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Bankwest Banking Account Direct Debits API
  slug: bankwest-banking-account-direct-debits-api
- baseURL: https://open-api.bankwest.com.au/bwpublic/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Bankwest Banking Account Scheduled Payments API
  slug: bankwest-banking-account-scheduled-payments-api
- baseURL: https://open-api.bankwest.com.au/bwpublic/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Bankwest Banking Account Transactions API
  slug: bankwest-banking-account-transactions-api
- baseURL: https://open-api.bankwest.com.au/bwpublic/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Bankwest Banking Accounts API
  slug: bankwest-banking-accounts-api
- baseURL: https://open-api.bankwest.com.au/bwpublic/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Bankwest Banking Payees API
  slug: bankwest-banking-payees-api
- baseURL: https://open-api.bankwest.com.au/bwpublic/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Bankwest Banking Products API
  slug: bankwest-banking-products-api
artifact_total: 21
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-bankwest-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-bankwest-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-bankwest-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-bankwest-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-bankwest-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-bankwest-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-bankwest-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/bankwest/capabilities/bankwest-capability-edges.yml
  title: Bankwest Business Capability Map
  type: CapabilityMap
  url: capabilities/bankwest-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/bankwest/security/bankwest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankwest-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bankwest/agentic-access/bankwest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bankwest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bankwest/authentication/bankwest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bankwest-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bankwest/scopes/bankwest-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bankwest-scopes.yml
- group: design
  href: https://artifacts.apis.io/bankwest/conventions/bankwest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bankwest-conventions.yml
- group: design
  href: https://artifacts.apis.io/bankwest/errors/bankwest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bankwest-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bankwest/lifecycle/bankwest-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bankwest-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.bankwest.com.au/support/payments/payment-services-availability
- group: design
  href: https://artifacts.apis.io/bankwest/conformance/bankwest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bankwest-conformance.yml
- group: design
  href: https://artifacts.apis.io/bankwest/data-model/bankwest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bankwest-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bankwest/mcp/bankwest-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bankwest-mcp.yml
- group: other
  href: https://artifacts.apis.io/bankwest/overlays/bankwest-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bankwest-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bankwest/llms/bankwest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bankwest-llms.txt
- group: agent
  href: https://artifacts.apis.io/bankwest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.bankwest.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bankwest.com.au/support/open-banking/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.bankwest.com.au/support/open-banking
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#cdr-banking-apis
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bankwest
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankwest.com.au/legal-stuff/bankwest-privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankwest.com.au/legal-stuff/website-terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.bankwest.com.au/support
- group: commercial
  href: https://artifacts.apis.io/bankwest/terms/bankwest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bankwest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bankwest/privacy/bankwest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bankwest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bankwest/eligibility/bankwest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bankwest-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bankwest/data-license/bankwest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bankwest-data-license.yml
created: '2026-07-20'
description: Bankwest is an Australian retail and business bank headquartered in Perth, Western Australia. Founded in 1895 as the Agricultural Bank of Western Australia and later the Bank of Western Australia, it has operated as a wholly owned subsidiary of Commonwealth Bank of Australia (CBA) since CBA's December 2008 acquisition. In March 2024 Bankwest announced it would close its remaining branch network and become a digital-only bank, retaining the Bankwest brand for personal and business customers nationally. As an authorised deposit-taking institution brand operating under Australia's Consumer Data Right (CDR / Open Banking) regime, Bankwest exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Data Standards Body Consumer Data Standards; consumer data sharing beyond PRD requires ACCC accreditation and customer consent under the CDR authorisation model.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bankwest.png
layout: provider
modified: '2026-07-21'
name: Bankwest
nav: Providers
network: true
overview: 'Bankwest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Bankwest catalog on APIs.io includes 1 Spectral governance ruleset.


  Bankwest''s developer surface includes authentication, documentation, API reference, support, and 23 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Bankwest API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: bankwest-rules
scopes:
- name: Bankwest Scopes
  scope_count: 5
  slug: bankwest-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 20.4
      score: 34.1
      weight: 0.15
    base: 45.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.3
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bankwest/bankwest-2026-07-21T114718.png
security:
- kind: authentication
  name: Bankwest Authentication
  slug: bankwest-authentication
  summary_line: none/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Bankwest Domain Security
  slug: bankwest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Get Bankwest product detail
  slug: bankwest-get-product-detail
  url: https://artifacts.apis.io/bankwest/skills/bankwest-get-product-detail.md
- name: List Bankwest banking products
  slug: bankwest-list-products
  url: https://artifacts.apis.io/bankwest/skills/bankwest-list-products.md
slug: bankwest
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- Digital Bank
website: https://www.bankwest.com.au/
---
