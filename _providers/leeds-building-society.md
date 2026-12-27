---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 9 published API entries'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The OBIE Read/Write Account and Transaction Information (AIS) standard for retrieving account, balance, transaction, and beneficiary data with customer consent, secured with FAPI-grade OAuth2/OIDC, mu
  name: OBIE Account and Transaction Information API (AIS, shared standard)
  slug: obie-account-transaction-information-api
- description: The OBIE Read/Write Payment Initiation (PIS) standard for initiating domestic, scheduled, standing-order, international, and file payments with customer consent, secured with FAPI OAuth2/OIDC, mutual-
  name: OBIE Payment Initiation API (PIS, shared standard)
  slug: obie-payment-initiation-api
- description: The OBIE Read/Write Confirmation of Funds (CBPII) standard for confirming whether funds are available on a payment account, secured with FAPI OAuth2/OIDC, mutual-TLS, and PSD2 strong customer authenti
  name: OBIE Confirmation of Funds API (CBPII, shared standard)
  slug: obie-confirmation-of-funds-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting ATM data
  name: Leeds Building Society ATM API
  slug: leeds-building-society-atm-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Business Current Account data
  name: Leeds Building Society BCA API
  slug: leeds-building-society-bca-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Branch data
  name: Leeds Building Society Branch API
  slug: leeds-building-society-branch-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Commercial Credit Card data
  name: Leeds Building Society CCC API
  slug: leeds-building-society-ccc-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Personal Current Account data
  name: Leeds Building Society PCA API
  slug: leeds-building-society-pca-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Unsecured SME Loan data
  name: Leeds Building Society SME API
  slug: leeds-building-society-sme-api
artifact_total: 12
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-opendata-standard-swagger
common:
- group: other
  href: https://artifacts.apis.io/leeds-building-society/capabilities/leeds-building-society-capability-edges.yml
  title: Leeds Building Society Business Capability Map
  type: CapabilityMap
  url: capabilities/leeds-building-society-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/leeds-building-society/security/leeds-building-society-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leeds-building-society-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/leeds-building-society/llms/leeds-building-society-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leeds-building-society-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.leedsbuildingsociety.co.uk/
- group: operate
  title: ''
  type: Support
  url: https://www.leedsbuildingsociety.co.uk/help-and-contact/
- group: company
  title: ''
  type: Blog
  url: https://www.leedsbuildingsociety.co.uk/newsroom/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leedsbuildingsociety.co.uk/legal-notice-and-website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leedsbuildingsociety.co.uk/security/use-of-personal-information/
- group: auth
  title: ''
  type: Security
  url: https://www.leedsbuildingsociety.co.uk/security/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leeds-building-society
- group: commercial
  href: https://artifacts.apis.io/leeds-building-society/terms/leeds-building-society-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leeds-building-society-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leeds-building-society/privacy/leeds-building-society-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leeds-building-society-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leeds-building-society/eligibility/leeds-building-society-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leeds-building-society-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/leeds-building-society/data-license/leeds-building-society-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leeds-building-society-data-license.yml
created: '2026-07-23'
description: Leeds Building Society is the fifth-largest building society in the United Kingdom, a mutual owned by and run for the benefit of its members rather than shareholders. Founded in 1875 and headquartered in Leeds, West Yorkshire, it holds over GBP 31 billion in assets and serves more than 991,000 members, focusing on savings and residential mortgages (including shared-ownership and later-life lending) rather than current accounts. It is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA. Because Leeds Building Society does not provide payment or current accounts, it is not one of the CMA9 mandated banks and is not an Account Servicing Payment Service Provider (ASPSP) under PSD2 / UK Open Banking; it participates in Open Banking as a data consumer (for example using Experian Boost and Account Information data to speed mortgage affordability decisions) rather than as an API provider. As of this review it publishes no public
  developer portal, no OBIE Open Data endpoint, and no OBIE Read/Write APIs. The OBIE standard specifications below are captured as shared-standard references, not as Leeds Building Society API contracts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Leeds Building Society
nav: Providers
network: true
overview: 'Leeds Building Society publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including ATM API, BCA API, Branch API, and 6 more. Tagged areas include Financial Services, Banking, Building Society, Mutual, and Savings.


  The Leeds Building Society catalog on APIs.io includes 1 Spectral governance ruleset.


  Leeds Building Society''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Leeds Building Society API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: leeds-building-society-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 20.4
      score: 12.3
      weight: 0.15
    base: 35.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.6
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 13.6
    contract_quality: 38.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 34.6
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/leeds-building-society/leeds-building-society-2026-07-25T224818.png
security:
- kind: domain-security
  name: Leeds Building Society Domain Security
  slug: leeds-building-society-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: leeds-building-society
tags:
- Financial Services
- Banking
- Building Society
- Mutual
- Savings
- Mortgage
- Open Banking
- PSD2
- OBIE
- United Kingdom
website: https://www.leedsbuildingsociety.co.uk/
---
