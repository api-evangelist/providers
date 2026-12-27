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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: TSB Bank Agentic Access
  operation_count: 31
  slug: tsb-bank-agentic-access
  summary_line: 31 operations · 6 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: TSB's OBIE Read/Write Account and Transaction Information (AIS) API, providing authorised third-party providers read access to account, balance, transaction, beneficiary, standing order, direct debit,
  name: TSB Account and Transaction Information API (AIS)
  slug: tsb-account-transaction-information-api
- description: TSB's OBIE Read/Write Payment Initiation (PIS) API, enabling authorised third-party providers to initiate domestic and scheduled payments and standing orders on behalf of consenting customers. FAPI-se
  name: TSB Payment Initiation API (PIS)
  slug: tsb-payment-initiation-api
- description: TSB's OBIE Read/Write Confirmation of Funds (CBPII) API, allowing authorised card-based payment instrument issuers to confirm whether funds are available on a customer account. FAPI-secured with OAuth
  name: TSB Confirmation of Funds API (CBPII)
  slug: tsb-confirmation-of-funds-api
- baseURL: https://apis.tsb.co.uk
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: TSB Bank ATM API
  slug: tsb-bank-atm-api
- baseURL: https://apis.tsb.co.uk
  baseurl_source: declared
  conformant_ops: 1
  description: The Authorization Server APIs API from TSB Bank — 9 operation(s) for authorization server apis.
  name: TSB Bank Authorization Server APIs API
  slug: tsb-bank-authorization-server-apis-api
- baseURL: https://apis.tsb.co.uk
  baseurl_source: declared
  description: Endpoint for getting Business Current Account data
  name: TSB Bank BCA API
  slug: tsb-bank-bca-api
- baseURL: https://apis.tsb.co.uk
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: TSB Bank Branch API
  slug: tsb-bank-branch-api
- baseURL: https://apis.tsb.co.uk
  baseurl_source: declared
  description: Endpoint for getting Commercial Credit Card data
  name: TSB Bank CCC API
  slug: tsb-bank-ccc-api
- baseURL: https://apis.tsb.co.uk
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: TSB Bank PCA API
  slug: tsb-bank-pca-api
- baseURL: https://apis.tsb.co.uk
  baseurl_source: declared
  description: The Resource Server APIs API from TSB Bank — 2 operation(s) for resource server apis.
  name: TSB Bank Resource Server APIs API
  slug: tsb-bank-resource-server-apis-api
- baseURL: https://apis.tsb.co.uk
  baseurl_source: declared
  description: Endpoint for getting Unsecured SME Loan data
  name: TSB Bank SME API
  slug: tsb-bank-sme-api
- baseURL: https://apis.tsb.co.uk
  baseurl_source: declared
  description: The Token Server APIs API from TSB Bank — 3 operation(s) for token server apis.
  name: TSB Bank Token Server APIs API
  slug: tsb-bank-token-server-apis-api
artifact_total: 22
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-open-data
- collection_type: open
  name: OTK Server APIs
  slug: open-tsb-bank-oauth-server
common:
- group: other
  href: https://artifacts.apis.io/tsb-bank/capabilities/tsb-bank-capability-edges.yml
  title: TSB Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/tsb-bank-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tsb-bank/overlays/tsb-bank-oauth-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tsb-bank-oauth-server-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tsb-bank/overlays/tsb-bank-obie-open-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tsb-bank-obie-open-data-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tsb-bank/well-known/tsb-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tsb-bank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tsb-bank/well-known/tsb-bank-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tsb-bank-security.txt
- group: design
  href: https://artifacts.apis.io/tsb-bank/conformance/tsb-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tsb-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/tsb-bank/lifecycle/tsb-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tsb-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tsb-bank/conventions/tsb-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tsb-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/tsb-bank/conventions/tsb-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tsb-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/tsb-bank/errors/tsb-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tsb-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tsb-bank/data-model/tsb-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tsb-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tsb-bank/mcp/tsb-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tsb-bank-mcp.yml
- group: build
  href: https://artifacts.apis.io/tsb-bank/mcp/tsb-bank-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tsb-bank-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tsb-bank/llms/tsb-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tsb-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/tsb-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tsb.co.uk/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/tsb-bank/agentic-access/tsb-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tsb-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tsb-bank/scopes/tsb-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tsb-bank-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tsb-bank/authentication/tsb-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tsb-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tsb-bank/security/tsb-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tsb-bank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tsb-bank/security/tsb-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tsb-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tsb.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apis.developer.tsb.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tsb.co.uk/help-and-support/open-banking/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tsb-bank
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tsb.co.uk/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tsb.co.uk/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.tsb.co.uk/help-and-support/
- group: other
  href: https://artifacts.apis.io/tsb-bank/privacy/tsb-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tsb-bank-privacy-policy.yml
created: '2026-07-23'
description: 'TSB Bank plc is a British retail and commercial bank headquartered in Edinburgh, offering current accounts, savings, mortgages, personal loans, credit cards, and insurance to personal and business customers across the United Kingdom. Spun out of Lloyds Banking Group in 2013 and listed before being acquired in 2015, TSB is a wholly owned subsidiary of the Spanish banking group Banco Sabadell. It is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA. As an FCA-authorised account servicing payment service provider (ASPSP) under PSD2, TSB participates in UK Open Banking and publishes its APIs conformant to the Open Banking Implementation Entity (OBIE) standards through a public developer portal at apis.developer.tsb.co.uk. TSB is not one of the nine CMA-mandated banks (CMA9) but implements the same OBIE Open Data and Read/Write API family: unauthenticated Open Data reference APIs plus FAPI-secured Account and Transaction
  Information (AIS), Payment Initiation (PIS), and Confirmation of Funds (CBPII) services secured with OAuth2/OIDC, mutual-TLS, and PSD2 strong customer authentication.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: TSB Bank
nav: Providers
network: true
overview: 'TSB Bank publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including ATM API, Authorization Server APIs API, BCA API, and 9 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The TSB Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  TSB Bank''s developer surface includes authentication, documentation, support, and 26 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: TSB Bank API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 9
  slug: tsb-bank-rules
scopes:
- name: TSB Bank Scopes
  scope_count: 9
  slug: tsb-bank-scopes
  summary_line: 9 scopes · implicit
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.59
      facet: regulatory
      mean: 20.4
      score: 51.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.62
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 44.0
    developer_ergonomics: 43.6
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
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 33.3
      derived: 0
      marker_coverage: 0.0
      total: 9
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
    score: 51.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tsb-bank/tsb-bank-2026-09-02T164446.png
security:
- kind: authentication
  name: TSB Bank Authentication
  slug: tsb-bank-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 3 schemes
- kind: domain-security
  name: TSB Bank Domain Security
  slug: tsb-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TSB Bank Vulnerability Disclosure
  slug: tsb-bank-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Inspect TSB identity and register an OIDC client
  slug: tsb-bank-oidc-client-onboarding
  url: https://artifacts.apis.io/tsb-bank/skills/tsb-bank-oidc-client-onboarding.md
- name: Discover TSB Open Data
  slug: tsb-bank-open-data-discovery
  url: https://artifacts.apis.io/tsb-bank/skills/tsb-bank-open-data-discovery.md
slug: tsb-bank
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
website: https://www.tsb.co.uk/
---
