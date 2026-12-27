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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 19.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OBIE Read/Write Account and Transaction Information (AIS) API for authorised AISPs. FAPI-secured (OAuth2/OIDC, PSD2 SCA, mTLS, OBIE/eIDAS certificates); onboarded via the Lloyds Banking Group Develope
  name: Halifax Account and Transaction Information API (AIS)
  slug: halifax-account-transaction-information-api
- description: OBIE Read/Write Payment Initiation (PIS) API for authorised PISPs. FAPI-secured (OAuth2/OIDC, PSD2 SCA, mTLS, OBIE/eIDAS certificates); onboarded via the Lloyds Banking Group Developer Portal. Base pa
  name: Halifax Payment Initiation API (PIS)
  slug: halifax-payment-initiation-api
- description: OBIE Read/Write Confirmation of Funds (CBPII) API for authorised CBPIIs. FAPI-secured (OAuth2/OIDC, PSD2 SCA, mTLS, OBIE/eIDAS certificates); onboarded via the Lloyds Banking Group Developer Portal. B
  name: Halifax Confirmation of Funds API (CBPII)
  slug: halifax-confirmation-of-funds-api
- baseURL: https://api.halifax.co.uk/open-banking/v2.2/atms
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: Halifax ATM API
  slug: halifax-atm-api
- baseURL: https://api.halifax.co.uk/open-banking/v2.2/atms
  baseurl_source: declared
  description: Endpoint for getting Business Current Account data
  name: Halifax BCA API
  slug: halifax-bca-api
- baseURL: https://api.halifax.co.uk/open-banking/v2.2/atms
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: Halifax Branch API
  slug: halifax-branch-api
- baseURL: https://api.halifax.co.uk/open-banking/v2.2/atms
  baseurl_source: declared
  description: Endpoint for getting Commercial Credit Card data
  name: Halifax CCC API
  slug: halifax-ccc-api
- baseURL: https://api.halifax.co.uk/open-banking/v2.2/atms
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: Halifax PCA API
  slug: halifax-pca-api
- baseURL: https://api.halifax.co.uk/open-banking/v2.2/atms
  baseurl_source: declared
  description: Endpoint for getting Unsecured SME Loan data
  name: Halifax SME API
  slug: halifax-sme-api
artifact_total: 16
collections:
- collection_type: open
  name: Open Data API
  slug: open-openbanking-opendata-standard-swagger
common:
- group: company
  title: ''
  type: Blog
  url: https://www.halifax.co.uk/blog/
- group: other
  href: https://artifacts.apis.io/halifax/capabilities/halifax-capability-edges.yml
  title: Halifax Business Capability Map
  type: CapabilityMap
  url: capabilities/halifax-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/halifax/security/halifax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halifax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.halifax.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lloydsbanking.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lloydsbanking.com/prod01/lbg/opendata_halifax
- group: operate
  title: ''
  type: Support
  url: https://developer.lloydsbanking.com/prod01/lbg/lbg-support
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/halifax
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.halifax.co.uk/aboutonline/legal-information.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.halifax.co.uk/aboutonline/security-and-privacy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.lloydsbanking.com/prod01/lbg/get-started
- group: operate
  title: ''
  type: Roadmap
  url: https://developer.lloydsbanking.com/prod01/lbg/home
- group: auth
  href: https://artifacts.apis.io/halifax/authentication/halifax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/halifax-authentication.yml
- group: auth
  href: https://artifacts.apis.io/halifax/scopes/halifax-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/halifax-scopes.yml
- group: design
  href: https://artifacts.apis.io/halifax/conventions/halifax-conventions.yml
  title: ''
  type: Conventions
  url: conventions/halifax-conventions.yml
- group: design
  href: https://artifacts.apis.io/halifax/conventions/halifax-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/halifax-conventions.yml
- group: design
  href: https://artifacts.apis.io/halifax/errors/halifax-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/halifax-problem-types.yml
- group: design
  href: https://artifacts.apis.io/halifax/lifecycle/halifax-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/halifax-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/halifax/conformance/halifax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halifax-conformance.yml
- group: auth
  href: https://artifacts.apis.io/halifax/conformance/halifax-conformance.yml
  title: ''
  type: Compliance
  url: conformance/halifax-conformance.yml
- group: start
  href: https://artifacts.apis.io/halifax/sandbox/halifax-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/halifax-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/halifax/mcp/halifax-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/halifax-mcp.yml
- group: other
  href: https://artifacts.apis.io/halifax/overlays/halifax-opendata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/halifax-opendata-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/halifax/llms/halifax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/halifax-llms.txt
- group: agent
  href: https://artifacts.apis.io/halifax/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-23'
description: 'Halifax is a major British high-street banking brand serving personal and business customers with current accounts, savings, mortgages, credit cards, loans, and insurance. It operates as a trading division of Bank of Scotland plc, a wholly owned subsidiary of Lloyds Banking Group, and is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA. As one of the UK Open Banking CMA9 mandated ASPSPs, Halifax publishes the full Open Banking Implementation Entity (OBIE) API surface: a set of PUBLIC, unauthenticated Open Data APIs (ATM and branch locators plus personal current account, business current account, unsecured SME loan, and commercial credit card product reference data) served live at api.halifax.co.uk, and the FAPI-secured OBIE Read/Write APIs for Account and Transaction Information (AIS), Payment Initiation (PIS), and Confirmation of Funds (CBPII). Read/Write access is delivered through the shared Lloyds Banking Group
  Developer Portal that also covers the Lloyds Bank and Bank of Scotland brands, secured with OAuth2/OIDC, PSD2 strong customer authentication, mutual-TLS, and OBIE/eIDAS certificates.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Halifax
nav: Providers
network: true
overview: 'Halifax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including ATM API, BCA API, Branch API, and 6 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Halifax catalog on APIs.io includes 1 Spectral governance ruleset.


  Halifax''s developer surface includes engineering blog, documentation, support, getting-started guide, authentication, sandbox, and 19 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Halifax API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: halifax-rules
scopes:
- name: Halifax Scopes
  scope_count: 4
  slug: halifax-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 20.4
      score: 26.8
      weight: 0.15
    base: 35.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.52
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 13.0
    contract_governance: 31.8
    contract_quality: 38.7
    developer_ergonomics: 57.6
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
  previous_composite: 36.5
  provenance:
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
      standard: eidas
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 26.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/halifax/halifax-2026-07-25T220540.png
security:
- kind: authentication
  name: Halifax Authentication
  slug: halifax-authentication
  summary_line: none/oauth2/mutualTLS · 4 schemes
- kind: domain-security
  name: Halifax Domain Security
  slug: halifax-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Compare Halifax account and lending products
  slug: halifax-compare-account-products
  url: https://artifacts.apis.io/halifax/skills/halifax-compare-account-products.md
- name: Find the nearest Halifax ATM or branch
  slug: halifax-find-nearest-atm
  url: https://artifacts.apis.io/halifax/skills/halifax-find-nearest-atm.md
slug: halifax
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- CMA9
- United Kingdom
- Payments
- Account Information
- Open Data
website: https://www.halifax.co.uk/
---
