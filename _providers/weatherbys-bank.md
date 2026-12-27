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
    agent_skills: false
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
  score: 21.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Weatherbys Bank Agentic Access
  operation_count: 8
  slug: weatherbys-bank-agentic-access
  summary_line: 8 operations
api_count: 4
apis:
- description: OBIE Read/Write Account and Transaction Information API (AISP). FAPI-secured (OAuth2/OIDC, mutual-TLS, PSD2 strong customer authentication) — requires OBIE/eIDAS certificates and dynamic client regist
  name: Weatherbys Bank Account and Transaction Information API (AIS)
  slug: weatherbys-account-transaction-information-api
- description: OBIE Read/Write Payment Initiation API (PISP). FAPI-secured (OAuth2/OIDC, mutual-TLS, PSD2 SCA) — requires OBIE/eIDAS certificates and dynamic client registration. Represented as the documented OBIE R
  name: Weatherbys Bank Payment Initiation API (PIS)
  slug: weatherbys-payment-initiation-api
- description: OBIE Read/Write Confirmation of Funds API (CBPII). FAPI-secured (OAuth2/OIDC, mutual-TLS, PSD2 SCA) — requires OBIE/eIDAS certificates and dynamic client registration. Represented as the documented OB
  name: Weatherbys Bank Confirmation of Funds API (CBPII)
  slug: weatherbys-confirmation-of-funds-api
- baseURL: https://openbanking.weatherbysbank.com/open-banking/v2.3
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: Weatherbys Bank ATM API
  slug: weatherbys-bank-atm-api
- baseURL: https://openbanking.weatherbysbank.com/open-banking/v2.3
  baseurl_source: declared
  description: Endpoint for getting Business Current Account data
  name: Weatherbys Bank BCA API
  slug: weatherbys-bank-bca-api
- baseURL: https://openbanking.weatherbysbank.com/open-banking/v2.3
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: Weatherbys Bank Branch API
  slug: weatherbys-bank-branch-api
- baseURL: https://openbanking.weatherbysbank.com/open-banking/v2.3
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: Weatherbys Bank PCA API
  slug: weatherbys-bank-pca-api
artifact_total: 16
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-opendata-atm-locator-standard
- collection_type: open
  name: Open Data API
  slug: open-obie-opendata-branch-locator-standard
- collection_type: open
  name: Open Data API
  slug: open-obie-opendata-business-current-accounts-standard
- collection_type: open
  name: Open Data API
  slug: open-obie-opendata-personal-current-accounts-standard
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.weatherbys.bank/feed/
- group: other
  href: https://artifacts.apis.io/weatherbys-bank/capabilities/weatherbys-bank-capability-edges.yml
  title: Weatherbys Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/weatherbys-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/weatherbys-bank/agentic-access/weatherbys-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weatherbys-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weatherbys-bank/security/weatherbys-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weatherbys-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/weatherbys-bank/authentication/weatherbys-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weatherbys-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/weatherbys-bank/scopes/weatherbys-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/weatherbys-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/weatherbys-bank/conventions/weatherbys-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/weatherbys-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/weatherbys-bank/conventions/weatherbys-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/weatherbys-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/weatherbys-bank/conformance/weatherbys-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weatherbys-bank-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.openbanking.org.uk/regulated-providers/weatherbys-bank-limited/
- group: design
  href: https://artifacts.apis.io/weatherbys-bank/errors/weatherbys-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weatherbys-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weatherbys-bank/lifecycle/weatherbys-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/weatherbys-bank-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/weatherbys-bank/mcp/weatherbys-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/weatherbys-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/weatherbys-bank/llms/weatherbys-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weatherbys-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/weatherbys-bank/overlays/weatherbys-bank-atm-locator-overlay.yaml
  title: Open Data ATM Locator overlay
  type: Overlay
  url: overlays/weatherbys-bank-atm-locator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/weatherbys-bank/overlays/weatherbys-bank-branch-locator-overlay.yaml
  title: Open Data Branch Locator overlay
  type: Overlay
  url: overlays/weatherbys-bank-branch-locator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/weatherbys-bank/overlays/weatherbys-bank-personal-current-accounts-overlay.yaml
  title: Open Data Personal Current Accounts overlay
  type: Overlay
  url: overlays/weatherbys-bank-personal-current-accounts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/weatherbys-bank/overlays/weatherbys-bank-business-current-accounts-overlay.yaml
  title: Open Data Business Current Accounts overlay
  type: Overlay
  url: overlays/weatherbys-bank-business-current-accounts-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.weatherbys.bank/
- group: other
  title: ''
  type: SignIn
  url: https://odbx.weatherbysbank.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.openbanking.org.uk/regulated-providers/weatherbys-bank-limited/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weatherbys-banking-group
- group: company
  title: ''
  type: Blog
  url: https://www.weatherbys.bank/insights/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.weatherbys.bank/help-and-support/service-updates/
- group: operate
  title: ''
  type: Support
  url: https://www.weatherbys.bank/help-and-support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.weatherbys.bank/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weatherbys.bank/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/weatherbys-bank/terms/weatherbys-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/weatherbys-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/weatherbys-bank/privacy/weatherbys-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/weatherbys-bank-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/weatherbys-bank/data-license/weatherbys-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/weatherbys-bank-data-license.yml
created: '2026-07-23'
description: Weatherbys Bank is a small, family-owned UK private bank, part of the Weatherbys Banking Group, trading since James Weatherby founded the family business in 1770 and incorporated as Weatherbys Bank Limited in 1994. It serves private, business, and racing customers through Weatherbys Private Bank and Weatherbys Racing Bank from offices in London, Wellingborough, and Edinburgh, and is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority (FCA firm reference under Weatherbys Bank Limited). As an FCA-authorised ASPSP it is a regulated participant in UK Open Banking (PSD2), publishing OBIE-conformant surfaces - PUBLIC, unauthenticated Open Data reference APIs (ATM and branch locators, personal and business current account product data) and the FAPI-secured OBIE Read/Write APIs for Account and Transaction Information (AIS), Payment Initiation (PIS), and Confirmation of Funds (CBPII). It is not one of the CMA9 mandated banks. Its Open Banking
  gateway is hosted on Oracle Banking APIs (BaaS) at openbanking.weatherbysbank.com; there is no separately branded public developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Weatherbys Bank
nav: Providers
network: true
overview: 'Weatherbys Bank publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including ATM API, BCA API, Branch API, and 4 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Weatherbys Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Weatherbys Bank''s developer surface includes authentication, documentation, engineering blog, support, and 26 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Weatherbys Bank API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: weatherbys-bank-rules
scopes:
- name: Weatherbys Bank Scopes
  scope_count: 4
  slug: weatherbys-bank-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.9
      facet: regulatory
      mean: 20.4
      score: 39.7
      weight: 0.15
    base: 44.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.01
  coverage:
    artifact_dirs: 29
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 55.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 69.6
    contract_governance: 31.8
    contract_quality: 38.7
    developer_ergonomics: 34.9
    discoverability: 78.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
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
    score: 39.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/weatherbys-bank/weatherbys-bank-2026-09-02T170521.png
security:
- kind: authentication
  name: Weatherbys Bank Authentication
  slug: weatherbys-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Weatherbys Bank Domain Security
  slug: weatherbys-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: weatherbys-bank
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Payments
- Account Information
- Private Banking
website: https://www.weatherbys.bank/
---
