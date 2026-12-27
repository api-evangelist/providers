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
  name: AIB Group (UK) Agentic Access
  operation_count: 12
  slug: aib-group-uk-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: 'OBIE Read/Write Account and Transaction Information API (AIS) v4.0 - account details, balances, transactions, standing orders, direct debits, and statements. FAPI-secured via OAuth2/OIDC consent with '
  name: AIB Group (UK) Accounts Information API
  slug: aib-group-uk-account-information-api
- description: 'OBIE Read/Write Payment Initiation API (PIS) v4.0 - domestic and scheduled payment initiation through a set-up, submit-after-consent, and status-retrieval flow. FAPI-secured via OAuth2/OIDC with PSD2 '
  name: AIB Group (UK) Payments Initiation API
  slug: aib-group-uk-payment-initiation-api
- description: OBIE Read/Write Confirmation of Funds API (CBPII) v4.0 - returns a yes/no confirmation of whether funds are available for a specified payment. FAPI-secured via OAuth2/OIDC with PSD2 strong customer au
  name: AIB Group (UK) Confirmation of Funds API
  slug: aib-group-uk-confirmation-of-funds-api
- description: OBIE Read/Write Variable Recurring Payments (VRP) API v4.0, including sweeping, letting authorised TPPs initiate a series of payments under a single long-lived consent. FAPI-secured via OAuth2/OIDC wi
  name: AIB Group (UK) Variable Recurring Payments API
  slug: aib-group-uk-variable-recurring-payments-api
- description: OBIE Dynamic Client Registration API v3.2, allowing authorised third-party providers to programmatically register client credentials using OBIE/eIDAS certificates before consuming the Read/Write APIs.
  name: AIB Group (UK) Dynamic Client Registration API
  slug: aib-group-uk-dynamic-client-registration-api
- description: Credit Cards Information API providing access to credit card account information under the Open Banking consent model.
  name: AIB Group (UK) Credit Cards Information API
  slug: aib-group-uk-credit-cards-information-api
- description: OBIE Event Notification Subscription API v4.0, letting TPPs manage subscriptions to real-time event notifications (aggregated polling / callbacks) for the Read/Write APIs.
  name: AIB Group (UK) Event Notification Subscription API
  slug: aib-group-uk-event-notification-subscription-api
- description: OBIE Aggregated Event Polling API v4.0, allowing TPPs to poll for aggregated event notifications relating to Account Information and Payment consents.
  name: AIB Group (UK) Aggregated Event Polling API
  slug: aib-group-uk-aggregated-event-polling-api
- description: FCA Service Metrics API for Business Current Accounts (BCA), publishing the service availability and performance metrics AIB Group (UK) is required to report under FCA rules.
  name: AIB Group (UK) FCA Service Metrics (BCA) API
  slug: aib-group-uk-fca-service-metrics-bca-api
- baseURL: https://openapi.aibgb.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: AIB Group (UK) ATM API
  slug: aib-group-uk-atm-api
- baseURL: https://openapi.aibgb.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Business Current Account data
  name: AIB Group (UK) BCA API
  slug: aib-group-uk-bca-api
- baseURL: https://openapi.aibgb.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: AIB Group (UK) Branch API
  slug: aib-group-uk-branch-api
- baseURL: https://openapi.aibgb.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Commercial Credit Card data
  name: AIB Group (UK) CCC API
  slug: aib-group-uk-ccc-api
- baseURL: https://openapi.aibgb.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: AIB Group (UK) PCA API
  slug: aib-group-uk-pca-api
- baseURL: https://openapi.aibgb.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Unsecured SME Loan data
  name: AIB Group (UK) SME API
  slug: aib-group-uk-sme-api
artifact_total: 21
collections:
- collection_type: open
  name: Open Data API
  slug: open-aib-group-uk-open-data
common:
- group: other
  href: https://artifacts.apis.io/aib-group-uk/capabilities/aib-group-uk-capability-edges.yml
  title: AIB Group (UK) Business Capability Map
  type: CapabilityMap
  url: capabilities/aib-group-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aib-group-uk/agentic-access/aib-group-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aib-group-uk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aib-group-uk/security/aib-group-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aib-group-uk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aib-group-uk/authentication/aib-group-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aib-group-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/aib-group-uk/conventions/aib-group-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aib-group-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/aib-group-uk/conventions/aib-group-uk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aib-group-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/aib-group-uk/conformance/aib-group-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aib-group-uk-conformance.yml
- group: design
  href: https://artifacts.apis.io/aib-group-uk/errors/aib-group-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aib-group-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aib-group-uk/lifecycle/aib-group-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aib-group-uk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aib-group-uk/data-model/aib-group-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aib-group-uk-data-model.yml
- group: agent
  href: https://artifacts.apis.io/aib-group-uk/llms/aib-group-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aib-group-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/aib-group-uk/overlays/aib-group-uk-open-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aib-group-uk-open-data-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aib-group-uk/skills/aib-group-uk-open-data-discovery.md
  title: ''
  type: AgentSkill
  url: skills/aib-group-uk-open-data-discovery.md
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.aibgb.co.uk/getting-started-gb
- group: start
  title: ''
  type: SignUp
  url: https://developer.aibgb.co.uk/user/register
- group: company
  title: ''
  type: Blog
  url: https://developer.aibgb.co.uk/blog
- group: company
  title: ''
  type: Website
  url: https://www.aibgb.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.aibgb.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.aibgb.co.uk/apis
- group: operate
  title: ''
  type: Support
  url: https://developer.aibgb.co.uk/faq-page
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.aibgb.co.uk/site-legal-notice-gb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.aibgb.co.uk/developer-portal-privacy-statement-GB
- group: auth
  title: ''
  type: Compliance
  url: https://developer.aibgb.co.uk/fca-service-metrics-bca-gb/apis
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aib
- group: commercial
  href: https://artifacts.apis.io/aib-group-uk/terms/aib-group-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aib-group-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aib-group-uk/privacy/aib-group-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aib-group-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aib-group-uk/eligibility/aib-group-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aib-group-uk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aib-group-uk/data-license/aib-group-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aib-group-uk-data-license.yml
created: '2026-07-23'
description: AIB Group (UK) p.l.c. is a UK bank incorporated in Northern Ireland (registered number NI018800, registered office 92 Ann Street, Belfast BT1 3HH), authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the Prudential Regulation Authority. It trades as Allied Irish Bank (GB) and Allied Irish Bank (GB) Savings Direct, and is the UK banking subsidiary of the Irish AIB Group plc. As one of the CMA9 banks mandated under the UK Competition and Markets Authority's Open Banking order, it runs a public developer portal publishing UK Open Banking APIs conformant to the Open Banking Implementation Entity (OBIE) standards - a public, unauthenticated Open Data API (v2.2) exposing personal current account, business current account, and unsecured SME loan product reference data, alongside the FAPI-secured Read/Write family (Account and Transaction Information, Payment Initiation, Confirmation of Funds, and Variable Recurring Payments to OBIE
  v4.0) accessed under OAuth2/OIDC consent with PSD2 strong customer authentication, dynamic client registration, and a sandbox for onboarding and testing before production.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: AIB Group (UK)
nav: Providers
network: true
overview: 'AIB Group (UK) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including ATM API, BCA API, Branch API, and 12 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The AIB Group (UK) catalog on APIs.io includes 1 Spectral governance ruleset.


  AIB Group (UK)''s developer surface includes authentication, getting-started guide, signup flow, engineering blog, documentation, support, and 22 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: AIB Group (UK) API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: aib-group-uk-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 20.4
      score: 30.4
      weight: 0.15
    base: 41.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.19
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 38.7
    developer_ergonomics: 57.6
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
  previous_composite: 43.2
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
      standard: psd2-sca
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aib-group-uk/aib-group-uk-2026-07-25T195342.png
security:
- kind: authentication
  name: AIB Group (UK) Authentication
  slug: aib-group-uk-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: AIB Group (UK) Domain Security
  slug: aib-group-uk-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Discover AIB Group (UK) branches, ATMs, and products via Open Data
  slug: aib-group-uk-open-data-discovery
  url: https://artifacts.apis.io/aib-group-uk/skills/aib-group-uk-open-data-discovery.md
slug: aib-group-uk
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
- Confirmation of Funds
- Northern Ireland
website: https://www.aibgb.co.uk/
---
