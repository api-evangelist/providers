---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: Paymentsense Agentic Access
  operation_count: 50
  slug: paymentsense-agentic-access
  summary_line: 50 operations · 28 acting · 1 human-in-the-loop
api_count: 4
apis:
- description: Documented WebSockets interface for the Connect platform, offering an event-driven alternative to the REST API for terminal integration. No downloadable OpenAPI/AsyncAPI specification is published; on
  name: Paymentsense Connect WebSockets API
  slug: connect-websockets-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Access Token API from Paymentsense — 1 operation(s) for access token.
  name: Paymentsense Access Token API
  slug: paymentsense-access-token-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Cross Reference Payment API from Paymentsense — 1 operation(s) for cross reference payment.
  name: Paymentsense Cross Reference Payment API
  slug: paymentsense-cross-reference-payment-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Hospitality Reports API from Paymentsense — 2 operation(s) for hospitality reports.
  name: Paymentsense Hospitality Reports API
  slug: paymentsense-hospitality-reports-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Hospitality Tables API from Paymentsense — 6 operation(s) for hospitality tables.
  name: Paymentsense Hospitality Tables API
  slug: paymentsense-hospitality-tables-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The PAC Reports API from Paymentsense — 2 operation(s) for pac reports.
  name: Paymentsense PAC Reports API
  slug: paymentsense-pac-reports-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The PAC Reports (Ingenico Only) API from Paymentsense — 2 operation(s) for pac reports (ingenico only).
  name: Paymentsense PAC Reports (Ingenico Only) API
  slug: paymentsense-pac-reports-ingenico-only-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The PAC Terminals API from Paymentsense — 3 operation(s) for pac terminals.
  name: Paymentsense PAC Terminals API
  slug: paymentsense-pac-terminals-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The PAC Transactions API from Paymentsense — 6 operation(s) for pac transactions.
  name: Paymentsense PAC Transactions API
  slug: paymentsense-pac-transactions-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The PAT Reports API from Paymentsense — 2 operation(s) for pat reports.
  name: Paymentsense PAT Reports API
  slug: paymentsense-pat-reports-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The PAT Tables API from Paymentsense — 6 operation(s) for pat tables.
  name: Paymentsense PAT Tables API
  slug: paymentsense-pat-tables-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Payment Details API from Paymentsense — 1 operation(s) for payment details.
  name: Paymentsense Payment Details API
  slug: paymentsense-payment-details-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Payment Methods API from Paymentsense — 1 operation(s) for payment methods.
  name: Paymentsense Payment Methods API
  slug: paymentsense-payment-methods-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Resume Payment API from Paymentsense — 1 operation(s) for resume payment.
  name: Paymentsense Resume Payment API
  slug: paymentsense-resume-payment-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Retail Reports API from Paymentsense — 2 operation(s) for retail reports.
  name: Paymentsense Retail Reports API
  slug: paymentsense-retail-reports-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Retail Terminals API from Paymentsense — 2 operation(s) for retail terminals.
  name: Paymentsense Retail Terminals API
  slug: paymentsense-retail-terminals-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Retail Transactions API from Paymentsense — 3 operation(s) for retail transactions.
  name: Paymentsense Retail Transactions API
  slug: paymentsense-retail-transactions-api
- baseURL: https://your-host-here.connect.paymentsense.cloud
  baseurl_source: declared
  description: The Revoke Access Token API from Paymentsense — 1 operation(s) for revoke access token.
  name: Paymentsense Revoke Access Token API
  slug: paymentsense-revoke-access-token-api
arazzos:
- description: List a terminal, start a card transaction on it, and poll to the outcome.
  name: Paymentsense Pay-At-Counter — take a card payment
  slug: paymentsense-pac-take-payment
artifact_total: 34
asyncapis:
- description: ''
  name: Paymentsense Connect Events
  slug: paymentsense-connect-events
collections:
- collection_type: open
  name: Connect-E Development Environment
  slug: open-paymentsense-connect-e-v0
- collection_type: open
  name: Connect REST API
  slug: open-paymentsense-connect-v0
- collection_type: open
  name: Connect REST API
  slug: open-paymentsense-connect-v1
- collection_type: open
  name: Connect REST API
  slug: open-paymentsense-connect-v2
common:
- group: other
  href: https://artifacts.apis.io/paymentsense/capabilities/paymentsense-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/paymentsense-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/paymentsense/plans/paymentsense-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paymentsense-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/paymentsense/overlays/paymentsense-connect-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paymentsense-connect-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/paymentsense/overlays/paymentsense-connect-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paymentsense-connect-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/paymentsense/overlays/paymentsense-connect-v0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paymentsense-connect-v0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/paymentsense/overlays/paymentsense-connect-e-v0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paymentsense-connect-e-v0-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/paymentsense/security/paymentsense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paymentsense-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/paymentsense/agentic-access/paymentsense-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paymentsense-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paymentsense/authentication/paymentsense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paymentsense-authentication.yml
- group: build
  href: https://artifacts.apis.io/paymentsense/packages/paymentsense-packages.yml
  title: ''
  type: Packages
  url: packages/paymentsense-packages.yml
- group: agent
  href: https://artifacts.apis.io/paymentsense/mcp/paymentsense-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/paymentsense-mcp.yml
- group: build
  href: https://artifacts.apis.io/paymentsense/mcp/paymentsense-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/paymentsense-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/paymentsense/llms/paymentsense-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paymentsense-llms.txt
- group: design
  href: https://artifacts.apis.io/paymentsense/conventions/paymentsense-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paymentsense-conventions.yml
- group: design
  href: https://artifacts.apis.io/paymentsense/errors/paymentsense-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paymentsense-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paymentsense/data-model/paymentsense-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paymentsense-data-model.yml
- group: design
  href: https://artifacts.apis.io/paymentsense/conformance/paymentsense-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paymentsense-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://dojo.tech/articles/what-is-pci-compliance/
- group: start
  href: https://artifacts.apis.io/paymentsense/sandbox/paymentsense-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paymentsense-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paymentsense/lifecycle/paymentsense-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paymentsense-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paymentsense.com/
- group: operate
  href: https://artifacts.apis.io/paymentsense/changelog/paymentsense-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paymentsense-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.connect.paymentsense.cloud/rest/changelog
- group: agent
  href: https://artifacts.apis.io/paymentsense/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: Login
  url: https://developers.paymentsense.com
- group: company
  title: ''
  type: Website
  url: https://www.paymentsense.com/uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.connect.paymentsense.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.connect.paymentsense.cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.connect.paymentsense.cloud/rest/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.connect.paymentsense.cloud/rest/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Paymentsense-DevSupport
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paymentsense.com/uk/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.paymentsense.com/uk/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.paymentsense.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paymentsense.com/uk/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paymentsense.com/uk/legal/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paymentsense/
- group: commercial
  href: https://artifacts.apis.io/paymentsense/terms/paymentsense-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paymentsense-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paymentsense/privacy/paymentsense-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paymentsense-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paymentsense/eligibility/paymentsense-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paymentsense-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/paymentsense/data-license/paymentsense-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paymentsense-data-license.yml
created: '2026-07-24'
description: Paymentsense is a United Kingdom payment processing company that provides card payment acceptance to small and medium-sized businesses through card machines (PDQ terminals), online payment gateways, and EPOS integrations. Now part of Dojo, its developer-facing surface centers on the Connect platform, a cloud-hosted integration layer that gives each merchant an isolated host so point-of-sale and hospitality software can drive card terminals without touching card data. Paymentsense publishes a genuine public developer portal at docs.connect.paymentsense.cloud with interactive Swagger reference docs and downloadable OpenAPI/Swagger specifications for the Connect REST API (Pay-At-Counter and Pay-At-Table terminal integration, versions v0/v1/v2) and the Connect-E REST API for online/e-commerce card payments, plus a documented WebSockets interface. Authentication is HTTP Basic using a per-merchant API key supplied by Paymentsense. A separate merchant/software-house management portal
  at developers.paymentsense.com sits behind Google sign-in.
finops:
- has_sources: true
  method: derived
  name: Paymentsense Finops
  primary_unit: transaction
  service_category: ''
  slug: paymentsense-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Paymentsense
nav: Providers
network: true
overview: 'Paymentsense publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Access Token API, Cross Reference Payment API, Hospitality Reports API, and 15 more. Tagged areas include Payments, United Kingdom, Payment Gateway, Payment Processing, and Card Payments.


  The Paymentsense catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Paymentsense''s developer surface includes authentication, sandbox, changelog, documentation, API reference, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: Paymentsense Plans Pricing
  plan_count: 15
  slug: paymentsense-plans-pricing
- name: Paymentsense Price Estimates
  plan_count: 0
  slug: paymentsense-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Paymentsense API Rules
  rule_count: 45
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 9
  slug: paymentsense-rules
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.16
      facet: regulatory
      mean: 19.5
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.78
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 62.9
    developer_ergonomics: 66.1
    discoverability: 78.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 64.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 41.2
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paymentsense/paymentsense-2026-08-07T191642.png
security:
- kind: authentication
  name: Paymentsense Authentication
  slug: paymentsense-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Paymentsense Domain Security
  slug: paymentsense-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Take an online card payment with Connect-E
  slug: paymentsense-connect-e-online-payment
- name: Run a Pay-At-Table hospitality flow
  slug: paymentsense-pay-at-table
- name: Take a Pay-At-Counter card payment
  slug: paymentsense-take-counter-payment
slug: paymentsense
tags:
- Payments
- United Kingdom
- Payment Gateway
- Payment Processing
- Card Payments
- Acquiring
- Point-of-Sale
- In-Person Payments
website: https://www.paymentsense.com/uk/
---
