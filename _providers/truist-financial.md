---
access_model:
  confidence: medium
  gated: partner
  gated_source:
  - x-api-posture
  label: Enterprise · Requires approval
  onboarding: approval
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Truist Financial Agentic Access
  operation_count: 11
  slug: truist-financial-agentic-access
  summary_line: 11 operations
api_count: 4
apis:
- description: The Truist Personal and Small Business Client Contact API provides access to client contact information associated with personal and small business accounts, including address, phone number, and email
  name: Truist Personal and Small Business Client Contact API
  slug: truist-personal-small-business-client-contact-api
- description: The Truist Commercial Account Transaction Image API provides access to check images and transaction document images associated with commercial account transactions. Developers can retrieve front and b
  name: Truist Commercial Account Transaction Image API
  slug: truist-commercial-account-transaction-image-api
- description: 'The Truist Open Banking API provides secure, FDX-compliant (Financial Data Exchange) access to consumer and small business financial data, enabling authorized fintech applications to retrieve account '
  name: Truist Open Banking API
  slug: truist-open-banking-api
- description: The Truist Association Services API provides banking and payment capabilities tailored for associations, non-profit organizations, and community groups. The API supports dues collection, payment proce
  name: Truist Association Services API
  slug: truist-association-services-api
- baseURL: https://api.truist.com/v1
  baseurl_source: declared
  description: Personal and small business account operations
  name: Truist Financial Accounts API
  slug: truist-financial-accounts-api
- baseURL: https://api.truist.com/v1
  baseurl_source: declared
  description: Commercial banking account operations
  name: Truist Financial Commercial Accounts API
  slug: truist-financial-commercial-accounts-api
- baseURL: https://api.truist.com/v1
  baseurl_source: declared
  description: Commercial account transaction operations
  name: Truist Financial Commercial Transactions API
  slug: truist-financial-commercial-transactions-api
- baseURL: https://api.truist.com/v1
  baseurl_source: declared
  description: Personal and small business transaction operations
  name: Truist Financial Transactions API
  slug: truist-financial-transactions-api
artifact_total: 38
collections:
- collection_type: open
  name: Truist Commercial Account Transactions API
  slug: open-truist-commercial-account-transactions
- collection_type: open
  name: Truist Commercial Accounts API
  slug: open-truist-commercial-accounts
- collection_type: open
  name: Truist Commercial Account Transactions Accounts API
  slug: open-truist-financial-accounts-api
- collection_type: open
  name: Truist Commercial Account Transactions Accounts Commercial Accounts API
  slug: open-truist-financial-commercial-accounts-api
- collection_type: open
  name: Truist Commercial Account Transactions Accounts Commercial Transactions API
  slug: open-truist-financial-commercial-transactions-api
- collection_type: open
  name: Truist Commercial Account Accounts Transactions API
  slug: open-truist-financial-transactions-api
- collection_type: open
  name: Truist Personal and Small Business Accounts API
  slug: open-truist-personal-small-business-accounts
- collection_type: open
  name: Truist Personal and Small Business Transactions API
  slug: open-truist-personal-small-business-transactions
common:
- group: other
  href: https://artifacts.apis.io/truist-financial/capabilities/truist-financial-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/truist-financial-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/truist-financial/plans/truist-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truist-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truist-financial/rate-limits/truist-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truist-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truist-financial/finops/truist-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/truist-financial-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.truist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.truist.com/api/working-with-truist
- group: docs
  title: ''
  type: APIReference
  url: https://developer.truist.com/api/view-api
- group: start
  title: ''
  type: SignUp
  url: https://developer.truist.com/signup
- group: start
  title: ''
  type: Login
  url: https://developer.truist.com/ui/login/1000
- group: operate
  title: ''
  type: Support
  url: https://www.truist.com/support
- group: agent
  href: https://artifacts.apis.io/truist-financial/llms/truist-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truist-financial-llms.txt
- group: design
  href: https://artifacts.apis.io/truist-financial/conformance/truist-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truist-financial-conformance.yml
- group: agent
  href: https://artifacts.apis.io/truist-financial/agentic-access/truist-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truist-financial-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/truist-financial/security/truist-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truist-financial-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/truist-financial/authentication/truist-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truist-financial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/truist-financial/scopes/truist-financial-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/truist-financial-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.truist.com
- group: start
  title: ''
  type: Portal
  url: https://developer.truist.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.truist.com/api/working-with-truist
- group: auth
  title: ''
  type: Authentication
  url: https://developer.truist.com/api/working-with-truist
- group: start
  title: ''
  type: Portal
  url: https://truist-1132.my.site.com/truist/s/
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/truist-financial/refs/heads/main/rules/truist-financial-rules.yml
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.truist.com/
- group: company
  title: ''
  type: About
  url: https://www.truist.com/about-truist
- group: company
  title: ''
  type: Blog
  url: https://ir.truist.com/news-releases
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truistfinancial
- group: other
  title: ''
  type: X
  url: https://twitter.com/Truist
- group: build
  title: ''
  type: GitHub
  url: https://github.com/truistbank
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truist.com/privacy-security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truist.com/about-truist/terms-conditions
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.truist.com/llms.txt
created: '2026-03-21'
description: Truist Financial Corporation is a purpose-driven financial services company headquartered in Charlotte, North Carolina, formed by the merger of BB&T and SunTrust Banks in 2019. As one of the ten largest commercial banks in the United States, Truist offers a comprehensive suite of developer APIs through its Developer Center, enabling financial institutions, fintech companies, and enterprise clients to integrate banking capabilities into their applications. The platform covers personal and small business banking, commercial accounts, transactions, open banking, and association services, with OAuth 2.0 and API key authentication. Truist launched FDX-compliant open banking in 2026, partnering with Mastercard and Plaid to enable secure, tokenized financial data sharing for consumers and businesses.
examples:
- key_count: 2
  name: Truist Get Personal Account Balances Example
  slug: truist-get-personal-account-balances-example
- key_count: 2
  name: Truist List Commercial Accounts Example
  slug: truist-list-commercial-accounts-example
- key_count: 2
  name: Truist List Commercial Transactions Example
  slug: truist-list-commercial-transactions-example
- key_count: 2
  name: Truist List Personal Accounts Example
  slug: truist-list-personal-accounts-example
- key_count: 2
  name: Truist List Personal Transactions Example
  slug: truist-list-personal-transactions-example
features:
- 'Truist Financial: API access via partner / B2B contracts only'
- No public API pricing published — contact enterprise sales
- Truist banking APIs are commercial banking integrations available to enterprise treasury management customers.
finops:
- has_sources: true
  method: generated
  name: Truist Financial Finops
  primary_unit: ''
  service_category: Banking
  slug: truist-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truist-financial.png
json_schemas:
- name: Truist Account
  property_count: 9
  slug: truist-financial-account
- name: Truist Transaction
  property_count: 21
  slug: truist-financial-transaction
json_structures:
- name: Truist Financial Account Structure
  property_count: 0
  slug: truist-financial-account-structure
- name: Truist Financial Transaction Structure
  property_count: 0
  slug: truist-financial-transaction-structure
jsonld:
- class_count: 10
  name: Truist Financial Context
  property_count: 22
  slug: truist-financial-context
layout: provider
modified: '2026-05-19'
name: Truist Financial
nav: Providers
network: true
overview: 'Truist Financial publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Commercial Accounts API, Commercial Transactions API, and 5 more. Tagged areas include Banking, Financial Services, Open Banking, Commercial Banking, and Consumer Banking.


  The Truist Financial catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Truist Financial''s developer surface includes documentation, API reference, signup flow, support, authentication, developer portal, getting-started guide, and 24 more developer resources.'
plans:
- name: Truist Financial Plans Pricing
  plan_count: 1
  slug: truist-financial-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Truist Financial Rate Limits
  slug: truist-financial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Truist Financial — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: truist-financial-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Truist Financial API Rules
  rule_count: 12
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 8
  slug: truist-financial-rules
scopes:
- name: Truist Financial Scopes
  scope_count: 4
  slug: truist-financial-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 20.4
      score: 34.6
      weight: 0.15
    base: 40.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.7
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.5
    catalog_earned_first_party: 0.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.9
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 62.8
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 34.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/truist-financial/truist-financial-2026-06-20T195759.png
security:
- kind: authentication
  name: Truist Financial Authentication
  slug: truist-financial-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Truist Financial Domain Security
  slug: truist-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: truist-financial
tags:
- Banking
- Financial Services
- Open Banking
- Commercial Banking
- Consumer Banking
- Payments
- Account
- Transaction
- Fortune 500
website: https://www.truist.com
---
