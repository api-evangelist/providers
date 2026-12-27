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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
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
  score: 19.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The OBIE Read/Write Account and Transaction Information (AISP) standard for reading account, balance and transaction data. FAPI-secured with OAuth2/OIDC, mutual-TLS and PSD2 strong customer authentica
  name: OBIE Account & Transaction Information API (AIS - Standard, Out of Scope)
  slug: obie-account-transaction-api
- description: The OBIE Read/Write Payment Initiation (PISP) standard for initiating domestic, scheduled, standing-order, international and file payments. FAPI-secured with OAuth2/OIDC, mutual-TLS and PSD2 strong cu
  name: OBIE Payment Initiation API (PIS - Standard, Out of Scope)
  slug: obie-payment-initiation-api
- description: The OBIE Read/Write Confirmation of Funds (CBPII) standard for confirming whether funds are available on a payment account. FAPI-secured with OAuth2/OIDC, mutual-TLS and PSD2 strong customer authentic
  name: OBIE Confirmation of Funds API (CBPII - Standard, Out of Scope)
  slug: obie-confirmation-of-funds-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting ATM data
  name: Principality Building Society ATM API
  slug: principality-building-society-atm-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Business Current Account data
  name: Principality Building Society BCA API
  slug: principality-building-society-bca-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Branch data
  name: Principality Building Society Branch API
  slug: principality-building-society-branch-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Commercial Credit Card data
  name: Principality Building Society CCC API
  slug: principality-building-society-ccc-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Personal Current Account data
  name: Principality Building Society PCA API
  slug: principality-building-society-pca-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Unsecured SME Loan data
  name: Principality Building Society SME API
  slug: principality-building-society-sme-api
artifact_total: 13
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-open-data-swagger
common:
- group: other
  href: https://artifacts.apis.io/principality-building-society/capabilities/principality-building-society-capability-edges.yml
  title: Principality Building Society Business Capability Map
  type: CapabilityMap
  url: capabilities/principality-building-society-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/OpenBankingUK/opendata-api-spec-compiled/issues
- group: auth
  href: https://artifacts.apis.io/principality-building-society/security/principality-building-society-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/principality-building-society-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/principality-building-society/authentication/principality-building-society-authentication.yml
  title: ''
  type: Authentication
  url: authentication/principality-building-society-authentication.yml
- group: design
  href: https://artifacts.apis.io/principality-building-society/conformance/principality-building-society-conformance.yml
  title: ''
  type: Conformance
  url: conformance/principality-building-society-conformance.yml
- group: design
  href: https://artifacts.apis.io/principality-building-society/errors/principality-building-society-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/principality-building-society-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/principality-building-society/llms/principality-building-society-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/principality-building-society-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.principality.co.uk/
- group: company
  title: ''
  type: About
  url: https://www.principality.co.uk/home/about-us
- group: company
  title: ''
  type: News
  url: https://www.principality.co.uk/home/about-us/principality-news
- group: operate
  title: ''
  type: Support
  url: https://www.principality.co.uk/home/contact-us/help-and-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.principality.co.uk/home/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.principality.co.uk/home/terms-of-use/privacy-and-security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/principality-building-society/
- group: other
  href: https://artifacts.apis.io/principality-building-society/privacy/principality-building-society-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/principality-building-society-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/principality-building-society/eligibility/principality-building-society-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/principality-building-society-eligibility.yml
created: '2026-07-23'
description: Principality Building Society is the largest building society in Wales and the sixth largest in the United Kingdom, founded in 1860 and headquartered in Cardiff. It is a mutual, owned by and run for the benefit of its members rather than shareholders, holding total assets of more than £11 billion and operating around 71 branches and agencies alongside internet and telephone channels. Its product range is deliberately narrow - savings, residential mortgages and investments, plus a commercial lending division - and it does NOT offer current or payment accounts. Principality is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA, and is a member of the Building Societies Association. It is NOT one of the nine CMA9 banks mandated to deliver UK Open Banking, and because it holds no payment accounts it falls outside the scope of the PSD2 / OBIE Read/Write (AIS, PIS, CBPII) standard. As of this profile Principality publishes
  no public developer portal and no confirmed OBIE Open Data API endpoint; the Open Banking API family below is represented as the shared Open Banking Implementation Entity (OBIE) standard for reference only, not as a Principality-operated contract.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Principality Building Society
nav: Providers
network: true
overview: 'Principality Building Society publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including ATM API, BCA API, Branch API, and 6 more. Tagged areas include Financial Services, Banking, Building Society, Savings, and Mortgage.


  The Principality Building Society catalog on APIs.io includes 1 Spectral governance ruleset.


  Principality Building Society''s developer surface includes authentication, product news, support, and 13 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Principality Building Society API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: principality-building-society-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 20.4
      score: 23.0
      weight: 0.15
    base: 35.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.56
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.8
    contract_governance: 18.2
    contract_quality: 38.7
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 35.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/principality-building-society/principality-building-society-2026-09-02T152028.png
security:
- kind: authentication
  name: Principality Building Society Authentication
  slug: principality-building-society-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Principality Building Society Domain Security
  slug: principality-building-society-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: principality-building-society
tags:
- Financial Services
- Banking
- Building Society
- Savings
- Mortgage
- Open Banking
- Open Data
- PSD2
- OBIE
- United Kingdom
- Wales
- Mutual
website: https://www.principality.co.uk/
---
