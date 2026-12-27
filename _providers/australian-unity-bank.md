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
  name: Australian Unity Bank Agentic Access
  operation_count: 19
  slug: australian-unity-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://open-banking.australianunity.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Australian Unity Bank Banking Account Balances API
  slug: australian-unity-bank-banking-account-balances-api
- baseURL: https://open-banking.australianunity.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Australian Unity Bank Banking Account Direct Debits API
  slug: australian-unity-bank-banking-account-direct-debits-api
- baseURL: https://open-banking.australianunity.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Australian Unity Bank Banking Account Scheduled Payments API
  slug: australian-unity-bank-banking-account-scheduled-payments-api
- baseURL: https://open-banking.australianunity.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Australian Unity Bank Banking Account Transactions API
  slug: australian-unity-bank-banking-account-transactions-api
- baseURL: https://open-banking.australianunity.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Australian Unity Bank Banking Accounts API
  slug: australian-unity-bank-banking-accounts-api
- baseURL: https://open-banking.australianunity.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Australian Unity Bank Banking Payees API
  slug: australian-unity-bank-banking-payees-api
- baseURL: https://open-banking.australianunity.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Australian Unity Bank Banking Products API
  slug: australian-unity-bank-banking-products-api
artifact_total: 22
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-australian-unity-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-australian-unity-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-australian-unity-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-australian-unity-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-australian-unity-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-australian-unity-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-australian-unity-bank-banking-products-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.australianunity.com.au/home-services/articles
- group: agent
  href: https://artifacts.apis.io/australian-unity-bank/agentic-access/australian-unity-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/australian-unity-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/australian-unity-bank/security/australian-unity-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/australian-unity-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/australian-unity-bank/authentication/australian-unity-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/australian-unity-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/australian-unity-bank/scopes/australian-unity-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/australian-unity-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/australian-unity-bank/conventions/australian-unity-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/australian-unity-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/australian-unity-bank/errors/australian-unity-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/australian-unity-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/australian-unity-bank/conformance/australian-unity-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/australian-unity-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/australian-unity-bank/data-model/australian-unity-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/australian-unity-bank-data-model.yml
- group: design
  href: https://artifacts.apis.io/australian-unity-bank/lifecycle/australian-unity-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/australian-unity-bank-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/australian-unity-bank/mcp/australian-unity-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/australian-unity-bank-mcp.yml
- group: other
  href: https://artifacts.apis.io/australian-unity-bank/overlays/australian-unity-bank-cds-banking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/australian-unity-bank-cds-banking-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/australian-unity-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://consumerdatastandardsaustralia.github.io/standards/#banking-apis
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#cdr-banking-api
- group: agent
  href: https://artifacts.apis.io/australian-unity-bank/llms/australian-unity-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/australian-unity-bank-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.australianunity.com.au/
- group: other
  title: ''
  type: OpenBanking
  url: https://www.australianunity.com.au/banking/open-banking
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/australian-unity/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.australianunity.com.au/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.australianunity.com.au/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/australian-unity-bank/terms/australian-unity-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/australian-unity-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/australian-unity-bank/privacy/australian-unity-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/australian-unity-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/australian-unity-bank/eligibility/australian-unity-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/australian-unity-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/australian-unity-bank/data-license/australian-unity-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/australian-unity-bank-data-license.yml
created: '2026-07-20'
description: Australian Unity Bank Limited is the banking arm of Australian Unity, a member-owned Australian mutual founded in Melbourne in 1840 with origins in the friendly-societies movement and a group spanning health insurance, wealth management, aged and home care, retirement living, and banking. The bank traces to Big Sky Credit Union, which merged with Australian Unity in 2012, became Big Sky Building Society Limited, and was later renamed Australian Unity Bank Limited; it offers everyday transaction and savings accounts, term deposits, and home loans to members as an APRA-authorised deposit-taking institution (ADI) covered by the Financial Claims Scheme. On its Consumer Data Right (CDR / Open Banking) posture, Australian Unity Bank is a genuine ADI and operates a real CDR Open Banking gateway at open-banking.australianunity.com.au (CloudFront-fronted), which as a mandated data holder exposes the full DSB Consumer Data Standards (CDS) Banking API surface under the /cds-au/v1/banking
  prefix - the public Product Reference Data (PRD) endpoints plus the consumer-authorized Accounts, Balances, Transactions, Direct Debits, Scheduled Payments, and Payees endpoints. A July 2026 probe from a non-AU IP returned HTTP 403 across x-v 1-4 (typical WAF / geo / accreditation gating on CDR hosts), so payloads could not be captured verbatim, but the host resolves and responds - confirming Australian Unity as a live data-holder surface. The bank publishes no separate first-party developer portal or open-banking API documentation beyond CDR (its api.australianunity.com.au host serves only a webMethods Integration Server admin page, not documented APIs); the API contract is the shared DSB Consumer Data Standards.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/australian-unity-bank.png
layout: provider
modified: '2026-10-06'
name: Australian Unity Bank
nav: Providers
network: true
overview: 'Australian Unity Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Australian Unity Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Australian Unity Bank''s developer surface includes engineering blog, authentication, documentation, API reference, and 21 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Australian Unity Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: australian-unity-bank-rules
scopes:
- name: Australian Unity Bank Scopes
  scope_count: 9
  slug: australian-unity-bank-scopes
  summary_line: 9 scopes · authorizationCode/hybrid
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 20.4
      score: 34.1
      weight: 0.15
    base: 31.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.56
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 18.2
    contract_quality: 13.7
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 7
      marker_coverage: 100.0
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
screenshot: https://apis.io/screenshots/australian-unity-bank/australian-unity-bank-2026-07-21T114715.png
security:
- kind: authentication
  name: Australian Unity Bank Authentication
  slug: australian-unity-bank-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 3 schemes
- kind: domain-security
  name: Australian Unity Bank Domain Security
  slug: australian-unity-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Retrieve Australian Unity Bank accounts and balances
  slug: australian-unity-bank-accounts-and-balances
  url: https://artifacts.apis.io/australian-unity-bank/skills/australian-unity-bank-accounts-and-balances.md
- name: Retrieve Australian Unity Bank product reference data
  slug: australian-unity-bank-product-reference-data
  url: https://artifacts.apis.io/australian-unity-bank/skills/australian-unity-bank-product-reference-data.md
- name: Retrieve Australian Unity Bank transactions and payment arrangements
  slug: australian-unity-bank-transactions-and-payments
  url: https://artifacts.apis.io/australian-unity-bank/skills/australian-unity-bank-transactions-and-payments.md
slug: australian-unity-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Mutual
- Product Reference Data
website: https://www.australianunity.com.au/
---
