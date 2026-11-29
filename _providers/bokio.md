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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-11-28'
api_count: 2
apis:
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Authorization operations for OAuth 2.0 Grants
  name: Bokio Authorization API
  slug: bokio-authorization-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for creating and reading bank payments
  name: Bokio Bank Payments API
  slug: bokio-bank-payments-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing chart of accounts
  name: Bokio Chart Of Accounts API
  slug: bokio-chart-of-accounts-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing company information
  name: Bokio Company Information API
  slug: bokio-company-information-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Connections operations
  name: Bokio Connections API
  slug: bokio-connections-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing credit notes
  name: Bokio Credit Notes API
  slug: bokio-credit-notes-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing customer data
  name: Bokio Customers API
  slug: bokio-customers-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing fiscal years
  name: Bokio Fiscal Years API
  slug: bokio-fiscal-years-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing invoices
  name: Bokio Invoices API
  slug: bokio-invoices-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing inventory items
  name: Bokio Items API
  slug: bokio-items-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing accounting journal entries
  name: Bokio Journal Entries API
  slug: bokio-journal-entries-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing SIE files
  name: Bokio Sie Files API
  slug: bokio-sie-files-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing supplier invoices
  name: Bokio Supplier Invoices API
  slug: bokio-supplier-invoices-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing suppliers
  name: Bokio Suppliers API
  slug: bokio-suppliers-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing tag groups and tags
  name: Bokio Tag Groups API
  slug: bokio-tag-groups-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing file uploads
  name: Bokio Uploads API
  slug: bokio-uploads-api
artifact_total: 59
collections:
- collection_type: postman
  name: Company authorization API
  slug: postman-bokio-authorization-api
- collection_type: postman
  name: Company authorization bank-payments API
  slug: postman-bokio-bank-payments-api
- collection_type: postman
  name: Company authorization chart-of-accounts API
  slug: postman-bokio-chart-of-accounts-api
- collection_type: postman
  name: Company authorization company-information API
  slug: postman-bokio-company-information-api
- collection_type: postman
  name: Company authorization connections API
  slug: postman-bokio-connections-api
- collection_type: postman
  name: Company authorization credit-notes API
  slug: postman-bokio-credit-notes-api
- collection_type: postman
  name: Company authorization customers API
  slug: postman-bokio-customers-api
- collection_type: postman
  name: Company authorization fiscal-years API
  slug: postman-bokio-fiscal-years-api
- collection_type: postman
  name: Company authorization invoices API
  slug: postman-bokio-invoices-api
- collection_type: postman
  name: Company authorization items API
  slug: postman-bokio-items-api
- collection_type: postman
  name: Company authorization journal-entries API
  slug: postman-bokio-journal-entries-api
- collection_type: postman
  name: Company authorization sie-files API
  slug: postman-bokio-sie-files-api
- collection_type: postman
  name: Company authorization supplier-invoices API
  slug: postman-bokio-supplier-invoices-api
- collection_type: postman
  name: Company authorization suppliers API
  slug: postman-bokio-suppliers-api
- collection_type: postman
  name: Company authorization tag-groups API
  slug: postman-bokio-tag-groups-api
- collection_type: postman
  name: Company authorization uploads API
  slug: postman-bokio-uploads-api
- collection_type: open
  name: Company authorization API
  slug: open-bokio-authorization-api
- collection_type: open
  name: Company authorization bank-payments API
  slug: open-bokio-bank-payments-api
- collection_type: open
  name: Company authorization chart-of-accounts API
  slug: open-bokio-chart-of-accounts-api
- collection_type: open
  name: Company authorization company-information API
  slug: open-bokio-company-information-api
- collection_type: open
  name: Company authorization connections API
  slug: open-bokio-connections-api
- collection_type: open
  name: Company authorization credit-notes API
  slug: open-bokio-credit-notes-api
- collection_type: open
  name: Company authorization customers API
  slug: open-bokio-customers-api
- collection_type: open
  name: Company authorization fiscal-years API
  slug: open-bokio-fiscal-years-api
- collection_type: open
  name: Company authorization invoices API
  slug: open-bokio-invoices-api
- collection_type: open
  name: Company authorization items API
  slug: open-bokio-items-api
- collection_type: open
  name: Company authorization journal-entries API
  slug: open-bokio-journal-entries-api
- collection_type: open
  name: Company authorization sie-files API
  slug: open-bokio-sie-files-api
- collection_type: open
  name: Company authorization supplier-invoices API
  slug: open-bokio-supplier-invoices-api
- collection_type: open
  name: Company authorization suppliers API
  slug: open-bokio-suppliers-api
- collection_type: open
  name: Company authorization tag-groups API
  slug: open-bokio-tag-groups-api
- collection_type: open
  name: Company authorization uploads API
  slug: open-bokio-uploads-api
common:
- group: commercial
  href: https://artifacts.apis.io/bokio/plans/bokio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bokio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bokio/capabilities/bokio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/bokio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bokio/overlays/bokio-company-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bokio-company-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bokio/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.bokio.se/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bokio.se/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bokio.se/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bokio.se/docs/welcome
- group: operate
  title: ''
  type: Support
  url: mailto:support@bokio.se
- group: company
  title: ''
  type: Blog
  url: https://www.bokio.se/blogg/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bokio
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bokio.se/priser/
- group: start
  title: ''
  type: SignUp
  url: https://app.bokio.se/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.bokio.se/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.bokio.se/page/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bokio.se/villkor-och-gdpr/integritetspolicy/
- group: operate
  href: https://artifacts.apis.io/bokio/changelog/bokio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bokio-changelog.yml
- group: design
  href: https://artifacts.apis.io/bokio/lifecycle/bokio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bokio-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.bokio.se/reference/versioning
- group: auth
  href: https://artifacts.apis.io/bokio/authentication/bokio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bokio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bokio/scopes/bokio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bokio-scopes.yml
- group: design
  href: https://artifacts.apis.io/bokio/conventions/bokio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bokio-conventions.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.bokio.se/reference/rate-limits
- group: design
  href: https://artifacts.apis.io/bokio/errors/bokio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bokio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bokio/conformance/bokio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bokio-conformance.yml
- group: design
  href: https://artifacts.apis.io/bokio/data-model/bokio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bokio-data-model.yml
- group: start
  href: https://artifacts.apis.io/bokio/sandbox/bokio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bokio-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/bokio/mcp/bokio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bokio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bokio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bokio/llms/bokio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bokio-llms.txt
- group: agent
  href: https://artifacts.apis.io/bokio/well-known/bokio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bokio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bokio/well-known/bokio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bokio-security.txt
- group: auth
  href: https://artifacts.apis.io/bokio/security/bokio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bokio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.visma.com/trust-centre/security/products-and-services/bug-bounty-and-responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/bokio/security/bokio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bokio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bokio/security/bokio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bokio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bokio.se/
- group: commercial
  href: https://artifacts.apis.io/bokio/terms/bokio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bokio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bokio/privacy/bokio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bokio-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/bokio/deprecation/bokio-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/bokio-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/bokio/eligibility/bokio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bokio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bokio/data-license/bokio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bokio-data-license.yml
created: '2026-07-17'
description: Bokio is a Swedish cloud accounting and bookkeeping platform (a Visma company) for small businesses, sole traders and their accountants, combining automated bookkeeping, invoicing, a business bank account and financial reporting. Its public REST API is split into a Company API (journal entries, invoices, credit notes, customers, items, suppliers and supplier invoices, uploads, bank payments, chart of accounts, fiscal years and SIE export) and a General API that handles OAuth 2.0 token issuance and connection management for public multi-tenant integrations. Authentication is OAuth 2.0 (authorization code and client credentials) with 24 fine-grained resource:action scopes; the API uses URI-path versioning (v1), page-number pagination, per-token rate limits and a documented deprecation, brownout and sunset lifecycle.
finops:
- has_sources: true
  method: derived
  name: Bokio Finops
  primary_unit: företag
  service_category: ''
  slug: bokio-finops
  template: false
image: https://www.bokio.se/media/38801/open-graph.png?width=1200
layout: provider
modified: '2026-07-18'
name: Bokio
nav: Providers
network: true
overview: 'Bokio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Authorization API, Bank Payments API, Chart Of Accounts API, and 13 more. Tagged areas include Company, Fintech, Accounting, Bookkeeping, and Invoicing.


  The Bokio catalog on APIs.io includes 1 Spectral governance ruleset.


  Bokio''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Bokio Plans Pricing
  plan_count: 4
  slug: bokio-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Bokio API Rules
  rule_count: 71
  severity_counts:
    error: 50
    hint: 0
    info: 5
    warn: 16
  slug: bokio-rules
scopes:
- name: Bokio Scopes
  scope_count: 24
  slug: bokio-scopes
  summary_line: 24 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 19.5
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.45
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 57.1
    developer_ergonomics: 57.7
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 59.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 39.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bokio/bokio-2026-07-25T203526.png
security:
- kind: authentication
  name: Bokio Authentication
  slug: bokio-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Bokio Domain Security
  slug: bokio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bokio Vulnerability Disclosure
  slug: bokio-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: Bokio Trust Center
  slug: bokio-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Connect a Bokio company via OAuth (public integration)
  slug: bokio-connect-public-integration
- name: Create and publish a Bokio invoice
  slug: bokio-create-and-send-invoice
- name: Record and reconcile a Bokio journal entry
  slug: bokio-record-journal-entry
slug: bokio
tags:
- Company
- Fintech
- Accounting
- Bookkeeping
- Invoicing
- Payments
- Sweden
- Small Business
- OAuth
- Authentication
website: https://bokio.se/
---
