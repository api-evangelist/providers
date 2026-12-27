---
access_model:
  confidence: low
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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Vanquis Banking Group Agentic Access
  operation_count: 74
  slug: vanquis-banking-group-agentic-access
  summary_line: 74 operations · 20 acting
api_count: 3
apis:
- description: Vanquis Bank's OpenID / OBIE Dynamic Client Registration (DCR) endpoint, documented on the Vanquis developer portal, allowing onboarded Third Party Providers to register OAuth clients programmatically
  name: Vanquis Bank Dynamic Client Registration API
  slug: vanquis-dynamic-client-registration-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Account Access API from Vanquis Banking Group — 2 operation(s) for account access.
  name: Vanquis Banking Group Account Access API
  slug: vanquis-banking-group-account-access-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Accounts API from Vanquis Banking Group — 2 operation(s) for accounts.
  name: Vanquis Banking Group Accounts API
  slug: vanquis-banking-group-accounts-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Balances API from Vanquis Banking Group — 2 operation(s) for balances.
  name: Vanquis Banking Group Balances API
  slug: vanquis-banking-group-balances-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Beneficiaries API from Vanquis Banking Group — 2 operation(s) for beneficiaries.
  name: Vanquis Banking Group Beneficiaries API
  slug: vanquis-banking-group-beneficiaries-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Direct Debits API from Vanquis Banking Group — 2 operation(s) for direct debits.
  name: Vanquis Banking Group Direct Debits API
  slug: vanquis-banking-group-direct-debits-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The Domestic Payments API from Vanquis Banking Group — 5 operation(s) for domestic payments.
  name: Vanquis Banking Group Domestic Payments API
  slug: vanquis-banking-group-domestic-payments-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The Domestic Scheduled Payments API from Vanquis Banking Group — 4 operation(s) for domestic scheduled payments.
  name: Vanquis Banking Group Domestic Scheduled Payments API
  slug: vanquis-banking-group-domestic-scheduled-payments-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The Domestic Standing Orders API from Vanquis Banking Group — 4 operation(s) for domestic standing orders.
  name: Vanquis Banking Group Domestic Standing Orders API
  slug: vanquis-banking-group-domestic-standing-orders-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The File Payments API from Vanquis Banking Group — 6 operation(s) for file payments.
  name: Vanquis Banking Group File Payments API
  slug: vanquis-banking-group-file-payments-api
- baseURL: /open-banking/v3.1/cbpii
  baseurl_source: spec
  description: The Funds Confirmations API from Vanquis Banking Group — 3 operation(s) for funds confirmations.
  name: Vanquis Banking Group Funds Confirmations API
  slug: vanquis-banking-group-funds-confirmations-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The International Payments API from Vanquis Banking Group — 5 operation(s) for international payments.
  name: Vanquis Banking Group International Payments API
  slug: vanquis-banking-group-international-payments-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The International Scheduled Payments API from Vanquis Banking Group — 5 operation(s) for international scheduled payments.
  name: Vanquis Banking Group International Scheduled Payments API
  slug: vanquis-banking-group-international-scheduled-payments-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The International Standing Orders API from Vanquis Banking Group — 4 operation(s) for international standing orders.
  name: Vanquis Banking Group International Standing Orders API
  slug: vanquis-banking-group-international-standing-orders-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Offers API from Vanquis Banking Group — 2 operation(s) for offers.
  name: Vanquis Banking Group Offers API
  slug: vanquis-banking-group-offers-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Parties API from Vanquis Banking Group — 3 operation(s) for parties.
  name: Vanquis Banking Group Parties API
  slug: vanquis-banking-group-parties-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The Payment Details API from Vanquis Banking Group — 7 operation(s) for payment details.
  name: Vanquis Banking Group Payment Details API
  slug: vanquis-banking-group-payment-details-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Products API from Vanquis Banking Group — 2 operation(s) for products.
  name: Vanquis Banking Group Products API
  slug: vanquis-banking-group-products-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Scheduled Payments API from Vanquis Banking Group — 2 operation(s) for scheduled payments.
  name: Vanquis Banking Group Scheduled Payments API
  slug: vanquis-banking-group-scheduled-payments-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Standing Orders API from Vanquis Banking Group — 2 operation(s) for standing orders.
  name: Vanquis Banking Group Standing Orders API
  slug: vanquis-banking-group-standing-orders-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Statements API from Vanquis Banking Group — 4 operation(s) for statements.
  name: Vanquis Banking Group Statements API
  slug: vanquis-banking-group-statements-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Transactions API from Vanquis Banking Group — 3 operation(s) for transactions.
  name: Vanquis Banking Group Transactions API
  slug: vanquis-banking-group-transactions-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/vanquis-banking-group/capabilities/vanquis-banking-group-capability-edges.yml
  title: Vanquis Banking Group Business Capability Map
  type: CapabilityMap
  url: capabilities/vanquis-banking-group-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/vanquis-banking-group/security/vanquis-banking-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vanquis-banking-group-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vanquis-banking-group/agentic-access/vanquis-banking-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vanquis-banking-group-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vanquis-banking-group/scopes/vanquis-banking-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vanquis-banking-group-scopes.yml
- group: auth
  href: https://artifacts.apis.io/vanquis-banking-group/authentication/vanquis-banking-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vanquis-banking-group-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.vanquis.com/
- group: company
  title: Group / Investor site
  type: Website
  url: https://www.vanquisbankinggroup.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.vanquis.com/developer-portal/
- group: docs
  title: ''
  type: Documentation
  url: https://openbanking.atlassian.net/wiki/spaces/DZ/overview
- group: start
  title: ''
  type: SignUp
  url: https://directory.openbanking.org.uk/s/login/SelfRegister
- group: operate
  title: ''
  type: Support
  url: https://directory.openbanking.org.uk/obieservicedesk/s/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vanquis/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vanquis.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vanquis.com/legal/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://www.vanquis.com/contact-us/
- group: design
  href: https://artifacts.apis.io/vanquis-banking-group/errors/vanquis-banking-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vanquis-banking-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vanquis-banking-group/conformance/vanquis-banking-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vanquis-banking-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/vanquis-banking-group/lifecycle/vanquis-banking-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vanquis-banking-group-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vanquis-banking-group/lifecycle/vanquis-banking-group-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vanquis-banking-group-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vanquis-banking-group/conventions/vanquis-banking-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vanquis-banking-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/vanquis-banking-group/conventions/vanquis-banking-group-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vanquis-banking-group-conventions.yml
- group: agent
  href: https://artifacts.apis.io/vanquis-banking-group/mcp/vanquis-banking-group-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vanquis-banking-group-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vanquis-banking-group/llms/vanquis-banking-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vanquis-banking-group-llms.txt
- group: other
  href: https://artifacts.apis.io/vanquis-banking-group/overlays/vanquis-banking-group-aisp-overlay.yaml
  title: Account and Transaction (AIS) enhancements
  type: Overlay
  url: overlays/vanquis-banking-group-aisp-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vanquis-banking-group/overlays/vanquis-banking-group-pisp-overlay.yaml
  title: Payment Initiation (PIS) enhancements
  type: Overlay
  url: overlays/vanquis-banking-group-pisp-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vanquis-banking-group/overlays/vanquis-banking-group-cbpii-overlay.yaml
  title: Confirmation of Funds (CBPII) enhancements
  type: Overlay
  url: overlays/vanquis-banking-group-cbpii-overlay.yaml
- group: design
  href: https://artifacts.apis.io/vanquis-banking-group/data-model/vanquis-banking-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vanquis-banking-group-data-model.yml
- group: agent
  href: https://artifacts.apis.io/vanquis-banking-group/skills/vanquis-read-account-transactions.md
  title: Read Vanquis account and transaction data (AIS)
  type: AgentSkill
  url: skills/vanquis-read-account-transactions.md
- group: agent
  href: https://artifacts.apis.io/vanquis-banking-group/skills/vanquis-initiate-domestic-payment.md
  title: Initiate a domestic payment from Vanquis (PIS)
  type: AgentSkill
  url: skills/vanquis-initiate-domestic-payment.md
- group: commercial
  href: https://artifacts.apis.io/vanquis-banking-group/terms/vanquis-banking-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vanquis-banking-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vanquis-banking-group/eligibility/vanquis-banking-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vanquis-banking-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vanquis-banking-group/ai-preferences/vanquis-banking-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vanquis-banking-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vanquis-banking-group/data-license/vanquis-banking-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vanquis-banking-group-data-license.yml
created: '2026-07-23'
description: Vanquis Banking Group plc (formerly Provident Financial plc, rebranded 2023) is a UK specialist non-prime lender and savings bank headquartered in Bradford, England, listed on the London Stock Exchange under the ticker VANQ and serving around 1.75 million customers under the Vanquis, Moneybarn and Snoop brands. It offers credit cards, unsecured personal loans, second-charge mortgages, retail savings (easy-access, fixed-rate, notice and ISA accounts) and consumer vehicle finance to customers underserved by mainstream lenders. Its banking subsidiary, Vanquis Bank Limited, is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority (Financial Services Register no. 221156) and, as an FCA-authorised ASPSP, is a UK Open Banking participant (not one of the CMA9). Vanquis exposes the OBIE Read/Write API family - Account and Transaction Information (AIS), Payment Initiation (PIS) and Confirmation of Funds (CBPII) at v3.1.10 - plus Dynamic Client
  Registration, onboarded and secured through the Open Banking Directory under the PSD2 / FAPI security profile (OAuth2/OIDC, mutual-TLS and strong customer authentication). As a credit-card and savings specialist with no branch or current-account estate, Vanquis publishes no public Open Data (ATM/Branch/PCA/BCA) API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Vanquis Banking Group
nav: Providers
network: true
overview: 'Vanquis Banking Group publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Account Access API, Accounts API, Balances API, and 19 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Vanquis Banking Group catalog on APIs.io includes 1 Spectral governance ruleset.


  Vanquis Banking Group''s developer surface includes authentication, documentation, signup flow, support, and 29 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Vanquis Banking Group API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 4
  slug: vanquis-banking-group-rules
scopes:
- name: Vanquis Banking Group Scopes
  scope_count: 3
  slug: vanquis-banking-group-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 20.4
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.87
  coverage:
    artifact_dirs: 29
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 48.3
    developer_ergonomics: 43.6
    discoverability: 69.6
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: uk-open-banking
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vanquis-banking-group/vanquis-banking-group-2026-09-02T165416.png
security:
- kind: authentication
  name: Vanquis Banking Group Authentication
  slug: vanquis-banking-group-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Vanquis Banking Group Domain Security
  slug: vanquis-banking-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Initiate a domestic payment from Vanquis (PIS)
  slug: vanquis-initiate-domestic-payment
  url: https://artifacts.apis.io/vanquis-banking-group/skills/vanquis-initiate-domestic-payment.md
- name: Read Vanquis account and transaction data (AIS)
  slug: vanquis-read-account-transactions
  url: https://artifacts.apis.io/vanquis-banking-group/skills/vanquis-read-account-transactions.md
slug: vanquis-banking-group
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Specialist Lender
- Credit Cards
- Account Information
- Payments
website: https://www.vanquis.com/
---
