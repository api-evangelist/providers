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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 22.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: OBIE Read/Write Account and Transaction Information (AIS) API providing consented access to Nationwide account, balance, and transaction data for authorised third-party providers. FAPI-secured (OAuth2
  name: Nationwide Account and Transaction Information API (AIS)
  slug: nationwide-account-information-api
- description: OBIE Read/Write Payment Initiation (PIS) API allowing authorised third-party providers to initiate domestic and other payments from Nationwide accounts with customer consent. FAPI-secured (OAuth2/OIDC
  name: Nationwide Payment Initiation API (PIS)
  slug: nationwide-payment-initiation-api
- description: OBIE Read/Write Confirmation of Funds (CBPII) utility API letting a consented card-based payment instrument issuer check whether funds are available on a Nationwide account. FAPI-secured (OAuth2/OIDC,
  name: Nationwide Confirmation of Funds API (CBPII)
  slug: nationwide-confirmation-of-funds-api
- description: OBIE Read/Write Variable Recurring Payments (VRP) API enabling consented sweeping and recurring payment mandates from Nationwide accounts. FAPI-secured (OAuth2/OIDC, mutual-TLS, PSD2 SCA); endpoints u
  name: Nationwide Variable Recurring Payments API (VRP)
  slug: nationwide-variable-recurring-payments-api
- baseURL: https://openapi.nationwide.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: Nationwide Building Society ATM API
  slug: nationwide-building-society-atm-api
- baseURL: https://openapi.nationwide.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: Nationwide Building Society Branch API
  slug: nationwide-building-society-branch-api
- baseURL: https://openapi.nationwide.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: Nationwide Building Society PCA API
  slug: nationwide-building-society-pca-api
artifact_total: 16
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-open-data-atm-locator
- collection_type: open
  name: Open Data API
  slug: open-obie-open-data-branch-locator
- collection_type: open
  name: Open Data API
  slug: open-obie-open-data-personal-current-accounts
common:
- group: other
  href: https://artifacts.apis.io/nationwide-building-society/capabilities/nationwide-building-society-capability-edges.yml
  title: Nationwide Building Society Business Capability Map
  type: CapabilityMap
  url: capabilities/nationwide-building-society-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/nationwide-building-society/security/nationwide-building-society-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nationwide-building-society-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nationwide-building-society/security/nationwide-building-society-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nationwide-building-society-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nationwide.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.nationwide.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.nationwide.co.uk/open-banking
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.nationwide.co.uk/open-banking/open-data-apis
- group: operate
  title: ''
  type: Support
  url: https://developer.nationwide.co.uk/open-banking/support/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.nationwide.co.uk/open-banking/support/known-issues
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nationwide-building-society
- group: company
  title: ''
  type: About
  url: https://www.nationwide.co.uk/about-us
- group: operate
  title: ''
  type: Roadmap
  url: https://developer.nationwide.co.uk/open-banking
- group: start
  title: ''
  type: SignUp
  url: https://developer.nationwide.co.uk/
- group: auth
  title: ''
  type: Security
  url: https://www.nationwide.co.uk/help/fraud-and-security/report-security-vulnerability
- group: auth
  href: https://artifacts.apis.io/nationwide-building-society/well-known/nationwide-building-society-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nationwide-building-society-security.txt
- group: agent
  href: https://artifacts.apis.io/nationwide-building-society/well-known/nationwide-building-society-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nationwide-building-society-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nationwide-building-society/authentication/nationwide-building-society-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nationwide-building-society-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nationwide-building-society/scopes/nationwide-building-society-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nationwide-building-society-scopes.yml
- group: design
  href: https://artifacts.apis.io/nationwide-building-society/conventions/nationwide-building-society-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nationwide-building-society-conventions.yml
- group: design
  href: https://artifacts.apis.io/nationwide-building-society/conventions/nationwide-building-society-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nationwide-building-society-conventions.yml
- group: design
  href: https://artifacts.apis.io/nationwide-building-society/conformance/nationwide-building-society-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nationwide-building-society-conformance.yml
- group: design
  href: https://artifacts.apis.io/nationwide-building-society/errors/nationwide-building-society-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nationwide-building-society-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nationwide-building-society/lifecycle/nationwide-building-society-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nationwide-building-society-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nationwide-building-society/lifecycle/nationwide-building-society-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nationwide-building-society-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nationwide-building-society/data-model/nationwide-building-society-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nationwide-building-society-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nationwide-building-society/mcp/nationwide-building-society-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nationwide-building-society-mcp.yml
- group: build
  href: https://artifacts.apis.io/nationwide-building-society/mcp/nationwide-building-society-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nationwide-building-society-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nationwide-building-society/skills/nationwide-building-society-open-data-discovery.md
  title: ''
  type: AgentSkill
  url: skills/nationwide-building-society-open-data-discovery.md
- group: agent
  href: https://artifacts.apis.io/nationwide-building-society/llms/nationwide-building-society-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nationwide-building-society-llms.txt
- group: other
  href: https://artifacts.apis.io/nationwide-building-society/overlays/nationwide-building-society-atm-locator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nationwide-building-society-atm-locator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nationwide-building-society/overlays/nationwide-building-society-branch-locator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nationwide-building-society-branch-locator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nationwide-building-society/overlays/nationwide-building-society-personal-current-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nationwide-building-society-personal-current-accounts-overlay.yaml
created: '2026-07-23'
description: Nationwide Building Society is the world's largest building society and one of the UK's biggest retail financial services providers, headquartered in Swindon, England. As a mutual it is owned by and run for the benefit of its members rather than external shareholders, offering current accounts, mortgages, savings, and personal loans across a large branch and digital network. Nationwide is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA. As one of the CMA9 - the nine largest current-account providers mandated by the UK Competition and Markets Authority to deliver Open Banking - Nationwide operates a public developer portal that publishes UK Open Banking APIs conformant to the Open Banking Implementation Entity (OBIE) standards - public, unauthenticated Open Data APIs (ATM and branch locators, personal and business current account product reference data) and FAPI-secured Read/Write APIs for Account and Transaction
  Information (AIS), Payment Initiation (PIS), Confirmation of Funds (CBPII), and Variable Recurring Payments (VRP), secured with OAuth2/OIDC, mutual-TLS client authentication, and PSD2 strong customer authentication using OBIE/eIDAS certificates.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Nationwide Building Society
nav: Providers
network: true
overview: 'Nationwide Building Society publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including ATM API, Branch API, PCA API, and 4 more. Tagged areas include Financial Services, Banking, Building Society, Open Banking, and PSD2.


  The Nationwide Building Society catalog on APIs.io includes 1 Spectral governance ruleset.


  Nationwide Building Society''s developer surface includes documentation, getting-started guide, support, signup flow, authentication, and 27 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Nationwide Building Society API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: nationwide-building-society-rules
scopes:
- name: Nationwide Building Society Scopes
  scope_count: 4
  slug: nationwide-building-society-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.51
      facet: regulatory
      mean: 20.4
      score: 37.1
      weight: 0.15
    base: 39.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.66
  coverage:
    artifact_dirs: 25
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 31.8
    contract_quality: 38.7
    developer_ergonomics: 55.2
    discoverability: 78.6
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 41.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2-sca
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 37.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nationwide-building-society/nationwide-building-society-2026-08-07T184659.png
security:
- kind: authentication
  name: Nationwide Building Society Authentication
  slug: nationwide-building-society-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Nationwide Building Society Domain Security
  slug: nationwide-building-society-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nationwide Building Society Vulnerability Disclosure
  slug: nationwide-building-society-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Nationwide Open Data discovery
  slug: nationwide-building-society-open-data-discovery
  url: https://artifacts.apis.io/nationwide-building-society/skills/nationwide-building-society-open-data-discovery.md
slug: nationwide-building-society
tags:
- Financial Services
- Banking
- Building Society
- Open Banking
- PSD2
- OBIE
- CMA9
- United Kingdom
- Payments
- Account Information
website: https://www.nationwide.co.uk/
---
