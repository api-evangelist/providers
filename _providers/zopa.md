---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: zopa Agentic Access
  operation_count: 23
  slug: zopa-agentic-access
  summary_line: 23 operations · 6 acting
api_count: 2
apis:
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Account Access API from zopa — 2 operation(s) for account access.
  name: zopa Account Access API
  slug: zopa-account-access-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Accounts API from zopa — 2 operation(s) for accounts.
  name: zopa Accounts API
  slug: zopa-accounts-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Balances API from zopa — 1 operation(s) for balances.
  name: zopa Balances API
  slug: zopa-balances-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Beneficiaries API from zopa — 1 operation(s) for beneficiaries.
  name: zopa Beneficiaries API
  slug: zopa-beneficiaries-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Direct Debits API from zopa — 1 operation(s) for direct debits.
  name: zopa Direct Debits API
  slug: zopa-direct-debits-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Domestic Payments API from zopa — 5 operation(s) for domestic payments.
  name: zopa Domestic Payments API
  slug: zopa-domestic-payments-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Domestic Standing Orders API from zopa — 4 operation(s) for domestic standing orders.
  name: zopa Domestic Standing Orders API
  slug: zopa-domestic-standing-orders-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Offers API from zopa — 1 operation(s) for offers.
  name: zopa Offers API
  slug: zopa-offers-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Parties API from zopa — 2 operation(s) for parties.
  name: zopa Parties API
  slug: zopa-parties-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Standing Orders API from zopa — 1 operation(s) for standing orders.
  name: zopa Standing Orders API
  slug: zopa-standing-orders-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Statements API from zopa — 1 operation(s) for statements.
  name: zopa Statements API
  slug: zopa-statements-api
- baseURL: https://developer.openbanking-sandbox.zopa.com/open-banking/v4.0/aisp
  baseurl_source: declared
  description: The Transactions API from zopa — 1 operation(s) for transactions.
  name: zopa Transactions API
  slug: zopa-transactions-api
artifact_total: 32
collections:
- collection_type: open
  name: Account and Transaction API Specification Account Access API
  slug: open-zopa-account-access-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Accounts API
  slug: open-zopa-accounts-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Balances API
  slug: open-zopa-balances-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Beneficiaries API
  slug: open-zopa-beneficiaries-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Direct Debits API
  slug: open-zopa-direct-debits-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Domestic Payments API
  slug: open-zopa-domestic-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Domestic Standing Orders API
  slug: open-zopa-domestic-standing-orders-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Offers API
  slug: open-zopa-offers-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Parties API
  slug: open-zopa-parties-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Standing Orders API
  slug: open-zopa-standing-orders-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Statements API
  slug: open-zopa-statements-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Transactions API
  slug: open-zopa-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/zopa/capabilities/zopa-capability-edges.yml
  title: zopa Business Capability Map
  type: CapabilityMap
  url: capabilities/zopa-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/zopa/overlays/zopa-account-info-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zopa-account-info-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zopa/agentic-access/zopa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zopa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zopa/scopes/zopa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zopa-scopes.yml
- group: auth
  href: https://artifacts.apis.io/zopa/authentication/zopa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zopa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zopa/security/zopa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zopa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zopa.com/
- group: agent
  href: https://artifacts.apis.io/zopa/well-known/zopa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zopa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zopa/well-known/zopa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zopa-security.txt
- group: auth
  href: https://artifacts.apis.io/zopa/security/zopa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zopa-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.zopa.com/.well-known/security.txt
- group: design
  href: https://artifacts.apis.io/zopa/errors/zopa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zopa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zopa/conventions/zopa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zopa-conventions.yml
- group: design
  href: https://artifacts.apis.io/zopa/conventions/zopa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zopa-conventions.yml
- group: design
  href: https://artifacts.apis.io/zopa/lifecycle/zopa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zopa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zopa/conformance/zopa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zopa-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.zopa.com/open-banking-developer
- group: design
  href: https://artifacts.apis.io/zopa/data-model/zopa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zopa-data-model.yml
- group: agent
  href: https://artifacts.apis.io/zopa/mcp/zopa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zopa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zopa/llms/zopa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zopa-llms.txt
- group: start
  href: https://artifacts.apis.io/zopa/sandbox/zopa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zopa-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/zopa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.openbanking-sandbox.zopa.com/perry/developer/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://www.zopa.com/open-banking-developer
- group: company
  title: ''
  type: Blog
  url: https://www.zopa.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.zopa.com/help
- group: start
  title: ''
  type: Login
  url: https://home.zopa.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zopa.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zopa.com/privacy-notice
- group: company
  title: ''
  type: Careers
  url: https://careers.zopa.com/
- group: commercial
  href: https://artifacts.apis.io/zopa/terms/zopa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zopa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zopa/privacy/zopa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zopa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zopa/eligibility/zopa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zopa-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zopa/data-license/zopa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zopa-data-license.yml
created: '2026-07-17'
description: 'Zopa Bank is a UK FCA-authorised, PRA-regulated digital bank offering flexible savings, personal loans, credit cards, car finance and the Biscuit current account. As a registered Account Servicing Payment Service Provider (ASPSP), Zopa exposes UK Open Banking Read/Write v4.0.0 APIs to authorised Third Party Providers: an Account & Transaction API (AIS) for consent-based access to accounts, balances, transactions, statements, standing orders, direct debits, beneficiaries and party data, and a Payment Initiation API (PIS) for domestic payments and standing orders. Access uses OAuth2 (client-credentials for TPPs, authorization-code for PSUs) over mutual TLS with FAPI headers and JWS request signing. Zopa was surfaced as a portfolio company of Balderton Capital, Bessemer Venture Partners, HV Capital, Northzone, QED Investors and SoftBank Vision Fund.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zopa.png
layout: provider
modified: '2026-07-21'
name: zopa
nav: Providers
network: true
overview: 'zopa publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account Access API, Accounts API, Balances API, and 9 more. Tagged areas include Company, Banking, Fintech, Open Banking, and PSD2.


  The zopa catalog on APIs.io includes 1 Spectral governance ruleset.


  zopa''s developer surface includes authentication, sandbox, documentation, engineering blog, support, and 29 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: zopa API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 2
  slug: zopa-rules
scopes:
- name: zopa Scopes
  scope_count: 2
  slug: zopa-scopes
  summary_line: 2 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 20.4
      score: 43.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.41
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 35.1
    contract_governance: 18.2
    contract_quality: 51.6
    developer_ergonomics: 37.8
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 43.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zopa/zopa-2026-08-17T083118.png
security:
- kind: authentication
  name: zopa Authentication
  slug: zopa-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: zopa Domain Security
  slug: zopa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: zopa Vulnerability Disclosure
  slug: zopa-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
skill_count: 2
skills:
- name: Retrieve Zopa account information (AIS)
  slug: zopa-account-information
  url: https://artifacts.apis.io/zopa/skills/zopa-account-information.md
- name: Initiate a Zopa domestic payment (PIS)
  slug: zopa-initiate-domestic-payment
  url: https://artifacts.apis.io/zopa/skills/zopa-initiate-domestic-payment.md
slug: zopa
tags:
- Company
- Banking
- Fintech
- Open Banking
- PSD2
- Payments
- Account Information
- Payment Initiation
- FAPI
- United Kingdom
- Digital Bank
- Lending
website: https://www.zopa.com/
---
