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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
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
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Virgin Money UK Agentic Access
  operation_count: 12
  slug: virgin-money-uk-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: OBIE Read/Write Account & Transaction Information (AIS) API - retrieve accounts, balances, transactions, beneficiaries, standing orders, direct debits, and statements. Merged brand family (Virgin Mone
  name: Virgin Money UK Account and Transaction API (AIS)
  slug: account-transaction-api
- description: OBIE Read/Write Payment Initiation (PIS) API for domestic immediate payments. Merged brand family, OBIE v3.1.2. FAPI OAuth2/OIDC + mTLS + PSD2 SCA.
  name: Virgin Money UK Domestic Immediate Payment API (PIS)
  slug: domestic-payments-api
- description: OBIE Read/Write Payment Initiation (PIS) API for domestic scheduled payments. Merged brand family, OBIE v3.1.2. FAPI OAuth2/OIDC + mTLS + PSD2 SCA.
  name: Virgin Money UK Domestic Scheduled Payment API (PIS)
  slug: domestic-scheduled-payments-api
- description: OBIE Read/Write Payment Initiation (PIS) API for batch/file payments. Merged brand family, OBIE v3.1.2. FAPI OAuth2/OIDC + mTLS + PSD2 SCA.
  name: Virgin Money UK File Payments API (PIS)
  slug: file-payments-api
- description: OBIE Read/Write Payment Initiation (PIS) API for international payments. Merged brand family, OBIE v3.1.2. FAPI OAuth2/OIDC + mTLS + PSD2 SCA.
  name: Virgin Money UK International Payments API (PIS)
  slug: international-payments-api
- description: OBIE Read/Write Payment Initiation (PIS) API for international scheduled payments. Merged brand family, OBIE v3.1.2. FAPI OAuth2/OIDC + mTLS + PSD2 SCA.
  name: Virgin Money UK International Scheduled Payments API (PIS)
  slug: international-scheduled-payments-api
- description: 'OBIE Read/Write Confirmation of Funds (CBPII) API - allows a Card Based Payment Instrument Issuer to check whether sufficient balance is available to make a payment. Merged brand family, OBIE v3.1.2. '
  name: Virgin Money UK Confirmation of Funds API (CBPII)
  slug: confirmation-of-funds-api
- description: 'Open Banking-compliant OpenID Connect provider for TPP authorisation. Live production discovery document confirmed (HTTP 200, 2026-07-23): issuer https://api.prod.ob.virginmoney.com/vmpsd2-psd2prod/ps'
  name: Virgin Money UK OIDC API
  slug: oidc-api
- description: 'OAuth2 token endpoint for obtaining access tokens used to call the OBIE Read/Write APIs. Documented at v3.0. Confirmed token endpoint (from live OIDC discovery): secureapi.prod.ob.virginmoney.com.'
  name: Virgin Money UK Token API
  slug: token-api
- description: OBIE Dynamic Client Registration (DCR) API allowing TPPs to register with Virgin Money brands using OBIE (OBWAC/OBSeal) or eIDAS (QWAC/QSEAL) certificates. Documented at v3.2. Confirmed registration e
  name: Virgin Money UK Dynamic Client Registration API
  slug: dynamic-client-registration-api
- description: OBIE Read/Write Account & Transaction Information (AIS) API for the Standalone brand family (personal credit cards and sort-code-08 current and savings accounts), documented at OBIE v3.1.1. FAPI OAuth
  name: Virgin Money UK Standalone Account and Transaction API (AIS)
  slug: standalone-account-transaction-api
- baseURL: https://api-ib.cybservices.co.uk/ibapi/v2/banks/CB/open-banking
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: Virgin Money UK ATM API
  slug: virgin-money-uk-atm-api
- baseURL: https://api-ib.cybservices.co.uk/ibapi/v2/banks/CB/open-banking
  baseurl_source: declared
  description: Endpoint for getting Business Current Account data
  name: Virgin Money UK BCA API
  slug: virgin-money-uk-bca-api
- baseURL: https://api-ib.cybservices.co.uk/ibapi/v2/banks/CB/open-banking
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: Virgin Money UK Branch API
  slug: virgin-money-uk-branch-api
- baseURL: https://api-ib.cybservices.co.uk/ibapi/v2/banks/CB/open-banking
  baseurl_source: declared
  description: Endpoint for getting Commercial Credit Card data
  name: Virgin Money UK CCC API
  slug: virgin-money-uk-ccc-api
- baseURL: https://api-ib.cybservices.co.uk/ibapi/v2/banks/CB/open-banking
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: Virgin Money UK PCA API
  slug: virgin-money-uk-pca-api
- baseURL: https://api-ib.cybservices.co.uk/ibapi/v2/banks/CB/open-banking
  baseurl_source: declared
  description: Endpoint for getting Unsecured SME Loan data
  name: Virgin Money UK SME API
  slug: virgin-money-uk-sme-api
artifact_total: 25
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-opendata-api-standard
common:
- group: other
  href: https://artifacts.apis.io/virgin-money-uk/capabilities/virgin-money-uk-capability-edges.yml
  title: Virgin Money UK Business Capability Map
  type: CapabilityMap
  url: capabilities/virgin-money-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/virgin-money-uk/agentic-access/virgin-money-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/virgin-money-uk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/virgin-money-uk/security/virgin-money-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/virgin-money-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/virgin-money-uk/security/virgin-money-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virgin-money-uk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/virgin-money-uk/security/virgin-money-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/virgin-money-uk-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/virgin-money-uk/well-known/virgin-money-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/virgin-money-uk-well-known.yml
- group: agent
  href: https://artifacts.apis.io/virgin-money-uk/well-known/virgin-money-uk-openid-configuration.json
  title: ''
  type: WellKnown
  url: well-known/virgin-money-uk-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/virgin-money-uk/well-known/virgin-money-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/virgin-money-uk-security.txt
- group: auth
  href: https://artifacts.apis.io/virgin-money-uk/authentication/virgin-money-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/virgin-money-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/virgin-money-uk/scopes/virgin-money-uk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/virgin-money-uk-scopes.yml
- group: design
  href: https://artifacts.apis.io/virgin-money-uk/conformance/virgin-money-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/virgin-money-uk-conformance.yml
- group: design
  href: https://artifacts.apis.io/virgin-money-uk/conventions/virgin-money-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/virgin-money-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/virgin-money-uk/conventions/virgin-money-uk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/virgin-money-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/virgin-money-uk/errors/virgin-money-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/virgin-money-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/virgin-money-uk/lifecycle/virgin-money-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/virgin-money-uk-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/virgin-money-uk/lifecycle/virgin-money-uk-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/virgin-money-uk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/virgin-money-uk/data-model/virgin-money-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/virgin-money-uk-data-model.yml
- group: other
  href: https://artifacts.apis.io/virgin-money-uk/overlays/virgin-money-uk-opendata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/virgin-money-uk-opendata-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/virgin-money-uk/llms/virgin-money-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virgin-money-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/virgin-money-uk/skills/virgin-money-uk-locate-atms-branches.md
  title: ''
  type: AgentSkill
  url: skills/virgin-money-uk-locate-atms-branches.md
- group: company
  title: ''
  type: Website
  url: https://uk.virginmoney.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.virginmoney.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.virginmoney.com/merged/
- group: operate
  title: ''
  type: Support
  url: https://uk.virginmoney.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uk.virginmoney.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uk.virginmoney.com/privacy/
- group: other
  href: https://artifacts.apis.io/virgin-money-uk/privacy/virgin-money-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virgin-money-uk-privacy-policy.yml
created: '2026-07-23'
description: Virgin Money UK is a full-service UK retail and business bank, operating the Virgin Money, Clydesdale Bank, Yorkshire Bank, and B brands across personal current and savings accounts, mortgages, credit cards, and business banking. Formerly the FTSE-listed Virgin Money UK PLC (the former CYBG plc), it was acquired by Nationwide Building Society on 1 October 2024, making it part of a mutually owned group; its banking business is scheduled to transfer into Nationwide on 2 April 2026. The bank is authorised by the Prudential Regulation Authority and regulated by the FCA and PRA as an ASPSP. It is not one of the original CMA9 but is a fully participating UK Open Banking provider under PSD2 and the Payment Services Regulations 2017, publishing OBIE Read/Write Standard APIs - Account & Transaction Information (AIS), Payment Initiation (PIS), and Confirmation of Funds (CBPII) - through its developer portal at developer.virginmoney.com, split into "Merged" APIs (Virgin Money, Clydesdale
  and Yorkshire accounts, sort codes 05/82) and "Standalone" APIs (personal accounts and credit cards, sort code 08). Access is secured with FAPI-grade OAuth2/OpenID Connect, PSD2 strong customer authentication, mutual-TLS client authentication, and dynamic client registration using OBIE (OBWAC/OBSeal) or eIDAS (QWAC/QSEAL) certificates.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Virgin Money UK
nav: Providers
network: true
overview: 'Virgin Money UK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including ATM API, BCA API, Branch API, and 14 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Virgin Money UK catalog on APIs.io includes 1 Spectral governance ruleset.


  Virgin Money UK''s developer surface includes authentication, documentation, support, and 24 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Virgin Money UK API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: virgin-money-uk-rules
scopes:
- name: Virgin Money UK Scopes
  scope_count: 4
  slug: virgin-money-uk-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.56
      facet: regulatory
      mean: 20.4
      score: 44.1
      weight: 0.15
    base: 40.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.96
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.5
    contract_governance: 31.8
    contract_quality: 38.7
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 44.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/virgin-money-uk/virgin-money-uk-2026-09-02T170000.png
security:
- kind: authentication
  name: Virgin Money UK Authentication
  slug: virgin-money-uk-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 3 schemes
- kind: domain-security
  name: Virgin Money UK Domain Security
  slug: virgin-money-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Virgin Money UK Vulnerability Disclosure
  slug: virgin-money-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Locate Virgin Money ATMs and branches (Open Data)
  slug: virgin-money-uk-locate-atms-branches
  url: https://artifacts.apis.io/virgin-money-uk/skills/virgin-money-uk-locate-atms-branches.md
slug: virgin-money-uk
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Payments
- Account Information
- Confirmation of Funds
- FAPI
website: https://uk.virginmoney.com/
---
