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
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Yorkshire Building Society Agentic Access
  operation_count: 78
  slug: yorkshire-building-society-agentic-access
  summary_line: 78 operations · 23 acting
api_count: 4
apis:
- description: OBIE Dynamic Client Registration (DCR) API v3.1 - lets an FCA-authorised TPP present its OBIE/eIDAS software statement and register a client application with the YBS and Chelsea Building Society autho
  name: Yorkshire Building Society Dynamic Client Registration API
  slug: ybs-dynamic-client-registration-api
- description: 'OBIE token endpoint (Generate Access Token API v3.1.0) - the OAuth2/OIDC token endpoint used by onboarded TPPs to exchange authorization codes and client credentials for access tokens against the YBS '
  name: Yorkshire Building Society Generate Access Token API
  slug: ybs-generate-access-token-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Account Access API from Yorkshire Building Society — 2 operation(s) for account access.
  name: Yorkshire Building Society Account Access API
  slug: yorkshire-building-society-account-access-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Accounts API from Yorkshire Building Society — 2 operation(s) for accounts.
  name: Yorkshire Building Society Accounts API
  slug: yorkshire-building-society-accounts-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Balances API from Yorkshire Building Society — 2 operation(s) for balances.
  name: Yorkshire Building Society Balances API
  slug: yorkshire-building-society-balances-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Beneficiaries API from Yorkshire Building Society — 2 operation(s) for beneficiaries.
  name: Yorkshire Building Society Beneficiaries API
  slug: yorkshire-building-society-beneficiaries-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Direct Debits API from Yorkshire Building Society — 2 operation(s) for direct debits.
  name: Yorkshire Building Society Direct Debits API
  slug: yorkshire-building-society-direct-debits-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/pisp
  baseurl_source: contract
  description: The Domestic Payments API from Yorkshire Building Society — 5 operation(s) for domestic payments.
  name: Yorkshire Building Society Domestic Payments API
  slug: yorkshire-building-society-domestic-payments-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/pisp
  baseurl_source: contract
  description: The Domestic Scheduled Payments API from Yorkshire Building Society — 4 operation(s) for domestic scheduled payments.
  name: Yorkshire Building Society Domestic Scheduled Payments API
  slug: yorkshire-building-society-domestic-scheduled-payments-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/pisp
  baseurl_source: contract
  description: The Domestic Standing Orders API from Yorkshire Building Society — 4 operation(s) for domestic standing orders.
  name: Yorkshire Building Society Domestic Standing Orders API
  slug: yorkshire-building-society-domestic-standing-orders-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Event Subscriptions API from Yorkshire Building Society — 2 operation(s) for event subscriptions.
  name: Yorkshire Building Society Event Subscriptions API
  slug: yorkshire-building-society-event-subscriptions-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/pisp
  baseurl_source: contract
  description: The File Payments API from Yorkshire Building Society — 6 operation(s) for file payments.
  name: Yorkshire Building Society File Payments API
  slug: yorkshire-building-society-file-payments-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/cbpii
  baseurl_source: contract
  description: The Funds Confirmations API from Yorkshire Building Society — 3 operation(s) for funds confirmations.
  name: Yorkshire Building Society Funds Confirmations API
  slug: yorkshire-building-society-funds-confirmations-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/pisp
  baseurl_source: contract
  description: The International Payments API from Yorkshire Building Society — 5 operation(s) for international payments.
  name: Yorkshire Building Society International Payments API
  slug: yorkshire-building-society-international-payments-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/pisp
  baseurl_source: contract
  description: The International Scheduled Payments API from Yorkshire Building Society — 5 operation(s) for international scheduled payments.
  name: Yorkshire Building Society International Scheduled Payments API
  slug: yorkshire-building-society-international-scheduled-payments-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/pisp
  baseurl_source: contract
  description: The International Standing Orders API from Yorkshire Building Society — 4 operation(s) for international standing orders.
  name: Yorkshire Building Society International Standing Orders API
  slug: yorkshire-building-society-international-standing-orders-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Offers API from Yorkshire Building Society — 2 operation(s) for offers.
  name: Yorkshire Building Society Offers API
  slug: yorkshire-building-society-offers-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Parties API from Yorkshire Building Society — 3 operation(s) for parties.
  name: Yorkshire Building Society Parties API
  slug: yorkshire-building-society-parties-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/pisp
  baseurl_source: contract
  description: The Payment Details API from Yorkshire Building Society — 7 operation(s) for payment details.
  name: Yorkshire Building Society Payment Details API
  slug: yorkshire-building-society-payment-details-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Products API from Yorkshire Building Society — 2 operation(s) for products.
  name: Yorkshire Building Society Products API
  slug: yorkshire-building-society-products-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Scheduled Payments API from Yorkshire Building Society — 2 operation(s) for scheduled payments.
  name: Yorkshire Building Society Scheduled Payments API
  slug: yorkshire-building-society-scheduled-payments-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Standing Orders API from Yorkshire Building Society — 2 operation(s) for standing orders.
  name: Yorkshire Building Society Standing Orders API
  slug: yorkshire-building-society-standing-orders-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Statements API from Yorkshire Building Society — 4 operation(s) for statements.
  name: Yorkshire Building Society Statements API
  slug: yorkshire-building-society-statements-api
- baseURL: https://ob-ybs.api.ybs.co.uk/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Transactions API from Yorkshire Building Society — 3 operation(s) for transactions.
  name: Yorkshire Building Society Transactions API
  slug: yorkshire-building-society-transactions-api
artifact_total: 32
asyncapis:
- description: ''
  name: Yorkshire Building Society Events Webhooks
  slug: yorkshire-building-society-events-webhooks
common:
- group: other
  href: https://artifacts.apis.io/yorkshire-building-society/capabilities/yorkshire-building-society-capability-edges.yml
  title: Yorkshire Building Society Business Capability Map
  type: CapabilityMap
  url: capabilities/yorkshire-building-society-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yorkshire-building-society/agentic-access/yorkshire-building-society-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yorkshire-building-society-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yorkshire-building-society/security/yorkshire-building-society-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yorkshire-building-society-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yorkshire-building-society/scopes/yorkshire-building-society-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/yorkshire-building-society-scopes.yml
- group: auth
  href: https://artifacts.apis.io/yorkshire-building-society/authentication/yorkshire-building-society-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yorkshire-building-society-authentication.yml
- group: agent
  href: https://artifacts.apis.io/yorkshire-building-society/well-known/yorkshire-building-society-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yorkshire-building-society-well-known.yml
- group: design
  href: https://artifacts.apis.io/yorkshire-building-society/conformance/yorkshire-building-society-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yorkshire-building-society-conformance.yml
- group: design
  href: https://artifacts.apis.io/yorkshire-building-society/errors/yorkshire-building-society-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yorkshire-building-society-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yorkshire-building-society/lifecycle/yorkshire-building-society-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yorkshire-building-society-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yorkshire-building-society/conventions/yorkshire-building-society-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yorkshire-building-society-conventions.yml
- group: design
  href: https://artifacts.apis.io/yorkshire-building-society/conventions/yorkshire-building-society-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/yorkshire-building-society-conventions.yml
- group: start
  href: https://artifacts.apis.io/yorkshire-building-society/sandbox/yorkshire-building-society-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/yorkshire-building-society-sandbox.yml
- group: design
  href: https://artifacts.apis.io/yorkshire-building-society/data-model/yorkshire-building-society-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yorkshire-building-society-data-model.yml
- group: design
  href: https://artifacts.apis.io/yorkshire-building-society/asyncapi/yorkshire-building-society-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/yorkshire-building-society-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/yorkshire-building-society/mcp/yorkshire-building-society-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/yorkshire-building-society-mcp.yml
- group: build
  href: https://artifacts.apis.io/yorkshire-building-society/mcp/yorkshire-building-society-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/yorkshire-building-society-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/yorkshire-building-society/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/yorkshire-building-society/llms/yorkshire-building-society-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yorkshire-building-society-llms.txt
- group: other
  href: https://artifacts.apis.io/yorkshire-building-society/overlays/yorkshire-building-society-account-information-api-overlay.yaml
  title: Account Information API overlay
  type: Overlay
  url: overlays/yorkshire-building-society-account-information-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/yorkshire-building-society/overlays/yorkshire-building-society-payment-initiation-api-overlay.yaml
  title: Payment Initiation API overlay
  type: Overlay
  url: overlays/yorkshire-building-society-payment-initiation-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/yorkshire-building-society/overlays/yorkshire-building-society-confirmation-of-funds-api-overlay.yaml
  title: Confirmation of Funds API overlay
  type: Overlay
  url: overlays/yorkshire-building-society-confirmation-of-funds-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/yorkshire-building-society/overlays/yorkshire-building-society-event-subscriptions-api-overlay.yaml
  title: Event Subscriptions API overlay
  type: Overlay
  url: overlays/yorkshire-building-society-event-subscriptions-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.ybs.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.ybs.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ybs.co.uk/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.ybs.co.uk/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://developers.ybs.co.uk/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.ybs.co.uk/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.ybs.co.uk/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yorkshire-building-society
created: '2026-07-23'
description: Yorkshire Building Society (YBS) is a UK mutual building society founded in 1864 and headquartered in Bradford, West Yorkshire. As a member-owned mutual rather than a shareholder-owned bank, it is owned by and run for the benefit of its savers and borrowers, with more than three million customers and around £66 billion in assets across the YBS Group, which trades under the Yorkshire Building Society, Chelsea Building Society (CBS), Norwich & Peterborough and Accord Mortgages brands. YBS is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA as an FCA-authorised ASPSP. Although it is not one of the CMA9 banks mandated to build Open Banking, YBS is a voluntary participant in the UK Open Banking / PSD2 ecosystem and operates a public developer portal at developers.ybs.co.uk that documents its OBIE Read/Write API family - Account Information (AIS), Payment Initiation (PIS), Confirmation of Funds (CBPII), Event Subscriptions,
  Dynamic Client Registration, and token issuance - conformant to the Open Banking Implementation Entity (OBIE) Read/Write Data API Standard v3.1.2. Access to the production and sandbox surfaces (ob-ybs.api.ybs.co.uk / ob-che.api.ybs.co.uk and the matching sandbox hosts) is secured with FAPI-grade OAuth2/OIDC, PSD2 strong customer authentication, mutual-TLS transport authentication and PS256-signed JWTs, and is available to FCA-authorised third-party providers holding eIDAS/OBIE certificates.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Yorkshire Building Society
nav: Providers
network: true
overview: 'Yorkshire Building Society publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account Access API, Accounts API, Balances API, and 21 more. Tagged areas include Financial Services, Banking, Building Society, Open Banking, and PSD2.


  The Yorkshire Building Society catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Yorkshire Building Society''s developer surface includes authentication, sandbox, documentation, getting-started guide, support, and 25 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Yorkshire Building Society API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: yorkshire-building-society-rules
scopes:
- name: Yorkshire Building Society Scopes
  scope_count: 4
  slug: yorkshire-building-society-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 20.4
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.58
  coverage:
    artifact_dirs: 27
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 55.5
    developer_ergonomics: 62.2
    discoverability: 78.6
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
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
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yorkshire-building-society/yorkshire-building-society-2026-08-17T083019.png
security:
- kind: authentication
  name: Yorkshire Building Society Authentication
  slug: yorkshire-building-society-authentication
  summary_line: oauth2/mutualTLS · 3 schemes
- kind: domain-security
  name: Yorkshire Building Society Domain Security
  slug: yorkshire-building-society-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Initiate a YBS domestic payment (PIS)
  slug: yorkshire-building-society-initiate-domestic-payment
  url: https://artifacts.apis.io/yorkshire-building-society/skills/yorkshire-building-society-initiate-domestic-payment.md
- name: Retrieve YBS account and transaction data (AIS)
  slug: yorkshire-building-society-retrieve-account-data
  url: https://artifacts.apis.io/yorkshire-building-society/skills/yorkshire-building-society-retrieve-account-data.md
slug: yorkshire-building-society
tags:
- Financial Services
- Banking
- Building Society
- Open Banking
- PSD2
- OBIE
- FAPI
- United Kingdom
- Payments
- Account Information
- Fintech
website: https://www.ybs.co.uk/
---
