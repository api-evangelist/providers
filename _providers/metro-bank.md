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
  band: agent-aware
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
  score: 21.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Metro Bank Agentic Access
  operation_count: 12
  slug: metro-bank-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: OBIE Read/Write Account Information Service (AIS) API providing consented access to account details, balances, transactions, beneficiaries, standing orders, direct debits, and statements. FAPI-secured
  name: Metro Bank Account and Transaction Information API
  slug: metro-bank-account-information-api
- description: OBIE Read/Write Payment Initiation Service (PIS) API for initiating domestic and scheduled payments, standing orders, and file payments on behalf of a consenting customer. FAPI-secured with OAuth2/OID
  name: Metro Bank Payment Initiation API
  slug: metro-bank-payment-initiation-api
- description: OBIE Read/Write Confirmation of Funds (CBPII) API allowing a card-based payment instrument issuer to confirm whether sufficient funds are available on a customer account. FAPI-secured with OAuth2/OIDC
  name: Metro Bank Confirmation of Funds API
  slug: metro-bank-confirmation-of-funds-api
- description: API publishing Metro Bank's FCA service-quality and account metrics data (management information required under UK regulatory reporting), documented in the Metro Bank developer portal as the FCA Accou
  name: Metro Bank FCA Account Metrics API
  slug: metro-bank-fca-account-metrics-api
- baseURL: https://api.metrobankonline.co.uk/open-banking/v2.3
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: Metro Bank ATM API
  slug: metro-bank-atm-api
- baseURL: https://api.metrobankonline.co.uk/open-banking/v2.3
  baseurl_source: declared
  description: Endpoint for getting Business Current Account data
  name: Metro Bank BCA API
  slug: metro-bank-bca-api
- baseURL: https://api.metrobankonline.co.uk/open-banking/v2.3
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: Metro Bank Branch API
  slug: metro-bank-branch-api
- baseURL: https://api.metrobankonline.co.uk/open-banking/v2.3
  baseurl_source: declared
  description: Endpoint for getting Commercial Credit Card data
  name: Metro Bank CCC API
  slug: metro-bank-ccc-api
- baseURL: https://api.metrobankonline.co.uk/open-banking/v2.3
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: Metro Bank PCA API
  slug: metro-bank-pca-api
- baseURL: https://api.metrobankonline.co.uk/open-banking/v2.3
  baseurl_source: declared
  description: Endpoint for getting Unsecured SME Loan data
  name: Metro Bank SME API
  slug: metro-bank-sme-api
artifact_total: 17
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-open-data-api-standard-v1
common:
- group: other
  href: https://artifacts.apis.io/metro-bank/capabilities/metro-bank-capability-edges.yml
  title: Metro Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/metro-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/metro-bank/agentic-access/metro-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metro-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/metro-bank/security/metro-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metro-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/metro-bank/authentication/metro-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metro-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/metro-bank/scopes/metro-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/metro-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/metro-bank/conventions/metro-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/metro-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/metro-bank/conventions/metro-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/metro-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/metro-bank/conformance/metro-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metro-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/metro-bank/lifecycle/metro-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/metro-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/metro-bank/errors/metro-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metro-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/metro-bank/data-model/metro-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metro-bank-data-model.yml
- group: other
  href: https://artifacts.apis.io/metro-bank/overlays/metro-bank-open-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/metro-bank-open-data-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/metro-bank/mcp/metro-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/metro-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/metro-bank/llms/metro-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metro-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/metro-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.metrobankonline.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.metrobankonline.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.metrobankonline.co.uk/Overview
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/metro-bank
- group: company
  title: ''
  type: Blog
  url: https://www.metrobankonline.co.uk/about-us/press-releases/
- group: operate
  title: ''
  type: Support
  url: https://www.metrobankonline.co.uk/help-and-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metrobankonline.co.uk/privacy/
- group: other
  href: https://artifacts.apis.io/metro-bank/privacy/metro-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metro-bank-privacy-policy.yml
created: '2026-07-23'
description: Metro Bank is a UK retail and commercial bank founded in 2010 as the first new high-street bank to open in Britain in over 150 years, headquartered in London and listed on the London Stock Exchange (ticker MTRO). It is a public limited company (not a mutual or building society), authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA, serving personal and business customers through its branch ("store") network and digital channels. As an FCA-authorised account servicing payment service provider (ASPSP) under PSD2, Metro Bank participates in UK Open Banking without being one of the nine CMA-mandated banks (the CMA9). It operates a public developer portal, built on Google Apigee, that publishes PSD2 / UK Open Banking APIs aligned to the Open Banking Implementation Entity (OBIE) Read/Write standard - Account and Transaction Information, Payment Initiation, and Confirmation of Funds - secured with FAPI-grade OAuth2/OIDC, mutual
  TLS, dynamic client registration, and PSD2 strong customer authentication, alongside the OBIE Open Data reference-data APIs and FCA service-quality metrics reporting.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Metro Bank
nav: Providers
network: true
overview: 'Metro Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including ATM API, BCA API, Branch API, and 7 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Metro Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Metro Bank''s developer surface includes authentication, documentation, engineering blog, support, and 19 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Metro Bank API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: metro-bank-rules
scopes:
- name: Metro Bank Scopes
  scope_count: 4
  slug: metro-bank-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 20.4
      score: 31.6
      weight: 0.15
    base: 34.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.97
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.1
    contract_governance: 31.8
    contract_quality: 38.7
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/metro-bank/metro-bank-2026-08-07T172746.png
security:
- kind: authentication
  name: Metro Bank Authentication
  slug: metro-bank-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Metro Bank Domain Security
  slug: metro-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Look up Metro Bank Open Data (branches, ATMs, products)
  slug: metro-bank-open-data-lookup
  url: https://artifacts.apis.io/metro-bank/skills/metro-bank-open-data-lookup.md
slug: metro-bank
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Payments
- Account Information
- FAPI
- Fintech
website: https://www.metrobankonline.co.uk/
---
