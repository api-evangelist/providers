---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.romit.io/v1
  baseurl_source: declared
  description: The Application API from Romit — 1 operation(s) for application.
  name: Romit Application API
  slug: romit-application-api
- baseURL: https://api.romit.io/v1
  baseurl_source: declared
  description: The Banking API from Romit — 8 operation(s) for banking.
  name: Romit Banking API
  slug: romit-banking-api
- baseURL: https://api.romit.io/v1
  baseurl_source: declared
  description: The Identity API from Romit — 9 operation(s) for identity.
  name: Romit Identity API
  slug: romit-identity-api
- baseURL: https://api.romit.io/v1
  baseurl_source: declared
  description: The Invoice API from Romit — 3 operation(s) for invoice.
  name: Romit Invoice API
  slug: romit-invoice-api
- baseURL: https://api.romit.io/v1
  baseurl_source: declared
  description: The Plan API from Romit — 3 operation(s) for plan.
  name: Romit Plan API
  slug: romit-plan-api
- baseURL: https://api.romit.io/v1
  baseurl_source: declared
  description: The Subscription API from Romit — 3 operation(s) for subscription.
  name: Romit Subscription API
  slug: romit-subscription-api
- baseURL: https://api.romit.io/v1
  baseurl_source: declared
  description: The Transfer API from Romit — 5 operation(s) for transfer.
  name: Romit Transfer API
  slug: romit-transfer-api
- baseURL: https://api.romit.io/v1
  baseurl_source: declared
  description: The User API from Romit — 2 operation(s) for user.
  name: Romit User API
  slug: romit-user-api
- baseURL: https://api.romit.io/v1
  baseurl_source: declared
  description: The OAuth API from Romit — 2 operation(s) for oauth.
  name: Romit O Auth API
  slug: romit-oauth-api
artifact_total: 22
collections:
- collection_type: open
  name: Romit Application API
  slug: open-romit-application-api
- collection_type: open
  name: Romit Application Banking API
  slug: open-romit-banking-api
- collection_type: open
  name: Romit Application Identity API
  slug: open-romit-identity-api
- collection_type: open
  name: Romit Application Invoice API
  slug: open-romit-invoice-api
- collection_type: open
  name: Romit Application OAuth API
  slug: open-romit-oauth-api
- collection_type: open
  name: Romit Application Plan API
  slug: open-romit-plan-api
- collection_type: open
  name: Romit Application Subscription API
  slug: open-romit-subscription-api
- collection_type: open
  name: Romit Application Transfer API
  slug: open-romit-transfer-api
- collection_type: open
  name: Romit Application User API
  slug: open-romit-user-api
common:
- group: company
  title: ''
  type: Website
  url: https://romit.io
- group: auth
  href: https://artifacts.apis.io/romit/authentication/romit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/romit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/romit/scopes/romit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/romit-scopes.yml
- group: design
  href: https://artifacts.apis.io/romit/errors/romit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/romit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/romit/conventions/romit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/romit-conventions.yml
- group: design
  href: https://artifacts.apis.io/romit/data-model/romit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/romit-data-model.yml
- group: build
  href: https://artifacts.apis.io/romit/packages/romit-packages.yml
  title: ''
  type: Packages
  url: packages/romit-packages.yml
- group: start
  href: https://artifacts.apis.io/romit/sandbox/romit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/romit-sandbox.yml
- group: design
  href: https://artifacts.apis.io/romit/conformance/romit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/romit-conformance.yml
- group: auth
  href: https://artifacts.apis.io/romit/security/romit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/romit-domain-security.yml
created: '2026-07-17'
description: Romit was a bank-agnostic digital wallet and payment-gateway platform for the card-not-present merchant-acquiring industry, built by a team of ex-Robocoin (bitcoin ATM) founders and backed by the 500 Global (500 Startups) accelerator. The Romit Merchant Suite let merchants stop chargebacks, reduce fraud and resolve disputes, while its consumer wallet let customers securely store payment methods, view transactions and communicate with merchants. Its OAuth2 REST API (api.romit.io/v1) exposed Banking (cards + linked bank accounts), Identity/KYC, Transfer (authorize/capture/refund/void money movement), Subscription, Plan and Invoice resources. Romit (romit.io) has since ceased operations; this profile captures the API surface derived from the surviving public evidence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/romit.png
layout: provider
modified: '2026-09-16'
name: Romit
nav: Providers
network: true
overview: 'Romit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Application API, Banking API, Identity API, and 6 more. Tagged areas include Company, Payments, Fintech, Digital Wallet, and Payment Gateway.


  The Romit catalog on APIs.io includes 1 Spectral governance ruleset.


  Romit''s developer surface includes authentication, sandbox, and 8 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Romit API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: romit-rules
scopes:
- name: Romit Scopes
  scope_count: 15
  slug: romit-scopes
  summary_line: 15 scopes · authorizationCode/clientCredentials
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 9
      marker_coverage: 100.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Romit Authentication
  slug: romit-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Romit Domain Security
  slug: romit-domain-security
  summary_line: no transport/DNS hardening detected
slug: romit
tags:
- Company
- Payments
- Fintech
- Digital Wallet
- Payment Gateway
- Merchant Services
- Chargebacks
- Fraud Prevention
- Invoicing
- Subscription
- Defunct
website: https://romit.io
---
