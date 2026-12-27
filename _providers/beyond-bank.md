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
    openapi_examples: verified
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Beyond Bank Australia Agentic Access
  operation_count: 19
  slug: beyond-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public.cdr.api.beyondbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Beyond Bank Australia Banking Account Balances API
  slug: beyond-bank-banking-account-balances-api
- baseURL: https://public.cdr.api.beyondbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Beyond Bank Australia Banking Account Direct Debits API
  slug: beyond-bank-banking-account-direct-debits-api
- baseURL: https://public.cdr.api.beyondbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Beyond Bank Australia Banking Account Scheduled Payments API
  slug: beyond-bank-banking-account-scheduled-payments-api
- baseURL: https://public.cdr.api.beyondbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Beyond Bank Australia Banking Account Transactions API
  slug: beyond-bank-banking-account-transactions-api
- baseURL: https://public.cdr.api.beyondbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Beyond Bank Australia Banking Accounts API
  slug: beyond-bank-banking-accounts-api
- baseURL: https://public.cdr.api.beyondbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Beyond Bank Australia Banking Payees API
  slug: beyond-bank-banking-payees-api
- baseURL: https://public.cdr.api.beyondbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Beyond Bank Australia Banking Products API
  slug: beyond-bank-banking-products-api
artifact_total: 20
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-beyond-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-beyond-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-beyond-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-beyond-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-beyond-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-beyond-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-beyond-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/beyond-bank/capabilities/beyond-bank-capability-edges.yml
  title: Beyond Bank Australia Business Capability Map
  type: CapabilityMap
  url: capabilities/beyond-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/beyond-bank/agentic-access/beyond-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beyond-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/beyond-bank/authentication/beyond-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beyond-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beyond-bank/scopes/beyond-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beyond-bank-scopes.yml
- group: auth
  href: https://artifacts.apis.io/beyond-bank/security/beyond-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyond-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.beyondbank.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.beyondbank.com.au/open-banking/beyond-bank-product-apis/
- group: docs
  title: ''
  type: Documentation
  url: https://www.beyondbank.com.au/open-banking/
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#get-products
- group: start
  title: ''
  type: GettingStarted
  url: https://www.beyondbank.com.au/open-banking/product-api.html
- group: company
  title: ''
  type: Blog
  url: https://www.beyondbank.com.au/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beyond-bank-australia
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beyondbank.com.au/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beyondbank.com.au/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.beyondbank.com.au/help-and-contact/
- group: other
  href: https://artifacts.apis.io/beyond-bank/overlays/beyond-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beyond-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/beyond-bank/mcp/beyond-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/beyond-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beyond-bank/llms/beyond-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beyond-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/beyond-bank/skills/beyond-bank-lookup-banking-products.md
  title: ''
  type: AgentSkill
  url: skills/beyond-bank-lookup-banking-products.md
- group: design
  href: https://artifacts.apis.io/beyond-bank/conventions/beyond-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beyond-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/beyond-bank/conformance/beyond-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beyond-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/beyond-bank/errors/beyond-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beyond-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beyond-bank/data-model/beyond-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beyond-bank-data-model.yml
- group: design
  href: https://artifacts.apis.io/beyond-bank/lifecycle/beyond-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beyond-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#version-control
- group: commercial
  href: https://artifacts.apis.io/beyond-bank/terms/beyond-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beyond-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beyond-bank/privacy/beyond-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beyond-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beyond-bank/eligibility/beyond-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beyond-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/beyond-bank/data-license/beyond-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beyond-bank-data-license.yml
created: '2026-07-20'
description: Beyond Bank Australia Limited (ABN 15 087 651 143, AFSL/Australian Credit Licence 237856) is one of the country's largest customer-owned (mutual) banks, owned by its members rather than shareholders, and the first bank in Australia to become a certified B Corp. It serves roughly 280,000 members from around 56 branches across South Australia, Victoria, the ACT, Western Australia, and New South Wales, with more than nine billion dollars in funds under management, offering everyday accounts, savings, term deposits, loans, insurance, and financial planning. As an Authorised Deposit-taking Institution (ADI) it participates in Australia's Consumer Data Right (CDR / Open Banking), exposing a public, unauthenticated Product Reference Data (PRD) API built to the Data Standards Body (DSB) Consumer Data Standards; consumer data sharing beyond product reference data requires accredited data recipient status and the CDR OAuth2/OIDC FAPI authorization model.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beyond-bank.png
layout: provider
modified: '2026-07-21'
name: Beyond Bank Australia
nav: Providers
network: true
overview: 'Beyond Bank Australia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Beyond Bank Australia catalog on APIs.io includes 1 Spectral governance ruleset.


  Beyond Bank Australia''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, and 23 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Beyond Bank Australia API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: beyond-bank-rules
scopes:
- name: Beyond Bank Australia Scopes
  scope_count: 5
  slug: beyond-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 20.4
      score: 34.1
      weight: 0.15
    base: 46.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.01
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 49.0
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
      standard: cdr-banking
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
screenshot: https://apis.io/screenshots/beyond-bank/beyond-bank-2026-07-21T114718.png
security:
- kind: authentication
  name: Beyond Bank Australia Authentication
  slug: beyond-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Beyond Bank Australia Domain Security
  slug: beyond-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Look up Beyond Bank banking products (CDR PRD)
  slug: beyond-bank-lookup-banking-products
  url: https://artifacts.apis.io/beyond-bank/skills/beyond-bank-lookup-banking-products.md
slug: beyond-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Customer Owned
- Product Reference Data
website: https://www.beyondbank.com.au/
---
