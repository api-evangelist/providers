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
  - rate-limits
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Remitly provides two partner APIs: Transfers API for direct cross‑border transfers and Payouts API for payee accounts. Documentation is at the developer portal and requires partnership agreement.'
  name: Remitly API
  slug: remitly-api
- baseURL: https://api.business.remitly.com
  baseurl_source: declared
  description: Remitly Payouts API Payee accounts A Remitly account for each payee. Payees register for API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the p
  name: Remitly Payouts API Payee accounts A Remitly account for each payee. Payees register for API
  slug: payouts-api
- baseURL: https://api.business.remitly.com
  baseurl_source: declared
  description: Remitly Transfers API Direct transfers Cross-border sending inside your product. You col API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the p
  name: Remitly Transfers API Direct transfers Cross-border sending inside your product. You col API
  slug: transfers-api
artifact_total: 26
asyncapis:
- description: ''
  name: Remitly Webhooks
  slug: remitly-webhooks
common:
- group: other
  href: https://artifacts.apis.io/remitly/capabilities/remitly-capability-edges.yml
  title: Remitly Business Capability Map
  type: CapabilityMap
  url: capabilities/remitly-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/remitly/rate-limits/remitly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/remitly-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/remitly/rules/remitly-rules.yml
  title: ''
  type: Spectral
  url: rules/remitly-rules.yml
- group: design
  href: https://artifacts.apis.io/remitly/json-ld/remitly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/remitly-context.jsonld
- group: design
  href: https://artifacts.apis.io/remitly/vocabulary/remitly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/remitly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/remitly/asyncapi/remitly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/remitly-webhooks.yml
- group: design
  href: https://artifacts.apis.io/remitly/data-model/remitly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/remitly-data-model.yml
- group: design
  href: https://artifacts.apis.io/remitly/conventions/remitly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/remitly-conventions.yml
- group: design
  href: https://artifacts.apis.io/remitly/conventions/remitly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/remitly-conventions.yml
- group: start
  href: https://artifacts.apis.io/remitly/sandbox/remitly-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/remitly-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/remitly/authentication/remitly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/remitly-authentication.yml
- group: operate
  href: https://artifacts.apis.io/remitly/lifecycle/remitly-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/remitly-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/remitly/lifecycle/remitly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/remitly-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/remitly/llms/remitly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remitly-llms.txt
- group: other
  href: https://artifacts.apis.io/remitly/hosts/remitly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remitly-hosts.yml
- group: build
  href: https://artifacts.apis.io/remitly/integrations/remitly-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/remitly-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/remitly/vendors/remitly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remitly-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.remitly.com/us/en/home/security
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.remitly.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.remitly.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.remitly.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.remitly.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.remitly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.remitly.com/
- group: operate
  title: ''
  type: Support
  url: https://www.remitly.com/us/en/help
- group: company
  title: ''
  type: Blog
  url: https://blog.remitly.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Remitly
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remitly.com/us/en/home/agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remitly.com/us/en/home/notice
- group: auth
  title: ''
  type: Compliance
  url: https://www.remitly.com/us/en/home/licenses
- group: auth
  href: https://artifacts.apis.io/remitly/security/remitly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remitly-domain-security.yml
- group: design
  href: https://artifacts.apis.io/remitly/conformance/remitly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/remitly-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/remitly/terms/remitly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remitly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remitly/privacy/remitly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/remitly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/remitly/eligibility/remitly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/remitly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/remitly/ai-preferences/remitly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/remitly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/remitly/data-license/remitly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/remitly-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://developer.remitly.com/mcp
  - status: 200
    url: https://www.remitly.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 'Remitly is a Seattle-based digital financial services provider for immigrants and their families, operating a global cross-border remittance and money-movement network across more than 170 countries. Beyond its consumer money-transfer app, Remitly runs "Remitly for Developers" (Remitly Access), a gated enterprise partner API that lets businesses embed international payouts, cross-border payments, and locally relevant disbursement options into their own products, along with open-source "Connected Experiences" mobile/web SDK components. Remitly is a regulated money services business: FinCEN-registered, licensed as a money transmitter across all 50 U.S. states, and registered with FINTRAC in Canada. Added to the API Evangelist network as a fintech company profile and enriched with identity, domain-security, and compliance artifacts.'
image: https://avatars.githubusercontent.com/u/2490045?v=4
json_schemas:
- name: GetV1PayeesPayeeidResponse
  property_count: 12
  slug: remitly-get-v1-payees-payeeid-response
- name: GetV1ReportsReportidResponse
  property_count: 11
  slug: remitly-get-v1-reports-reportid-response
- name: GetV1TransfersTr01J8Z3K2M9Qx4V7R1Tbn6Wec5DResponse
  property_count: 29
  slug: remitly-get-v1-transfers-tr01-j8-z3-k2-m9-qx4-v7-r1-tbn6-wec5-dresponse
- name: PostTransfersRequest
  property_count: 7
  slug: remitly-post-transfers-request
- name: PostV1PayoutsRequest
  property_count: 5
  slug: remitly-post-v1-payouts-request
- name: PostV1PayoutsResponse
  property_count: 10
  slug: remitly-post-v1-payouts-response
- name: PostV1QuotesRequest
  property_count: 7
  slug: remitly-post-v1-quotes-request
- name: PostV1QuotesResponse
  property_count: 17
  slug: remitly-post-v1-quotes-response
- name: PostV1ReportsRequest
  property_count: 5
  slug: remitly-post-v1-reports-request
- name: PostV1ReportsResponse
  property_count: 8
  slug: remitly-post-v1-reports-response
- name: PostV1SendersRequest
  property_count: 5
  slug: remitly-post-v1-senders-request
- name: PostV1SendersResponse
  property_count: 9
  slug: remitly-post-v1-senders-response
jsonld:
- class_count: 18
  name: Remitly Context
  property_count: 62
  slug: remitly-context
layout: provider
modified: '2026-10-06'
name: Remitly
nav: Providers
network: true
overview: 'Remitly is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Payouts API Payee accounts A Remitly account for each payee. Payees register for API, Transfers API Direct transfers Cross-border sending inside your product. You col API, and 1 more. Tagged areas include Company, Fintech, Money Transfer, Remittances, and Cross-Border Payments.


  The Remitly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Remitly''s developer surface includes sandbox, authentication, getting-started guide, engineering blog, documentation, support, and 31 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 8
  name: Remitly Rate Limits
  slug: remitly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Remitly API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: remitly-rules
scopes:
- name: Remitly Scopes
  scope_count: 0
  slug: remitly-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.61
      facet: regulatory
      mean: 19.5
      score: 36.9
      weight: 0.15
    base: 45.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.49
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 33.6
    developer_ergonomics: 55.8
    discoverability: 69.6
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 48.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remitly/remitly-2026-09-02T153355.png
security:
- kind: authentication
  name: Remitly Authentication
  slug: remitly-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Remitly Domain Security
  slug: remitly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: remitly-create-transfer-and-check
  slug: remitly-create-transfer-and-check
  url: https://artifacts.apis.io/remitly/skills/remitly-create-transfer-and-check.md
- name: remitly-create-update-sender
  slug: remitly-create-update-sender
  url: https://artifacts.apis.io/remitly/skills/remitly-create-update-sender.md
- name: remitly-payouts-create-cancel
  slug: remitly-payouts-create-cancel
  url: https://artifacts.apis.io/remitly/skills/remitly-payouts-create-cancel.md
- name: remitly-reports-create-and-fetch
  slug: remitly-reports-create-and-fetch
  url: https://artifacts.apis.io/remitly/skills/remitly-reports-create-and-fetch.md
slug: remitly
tags:
- Company
- Fintech
- Money Transfer
- Remittances
- Cross-Border Payments
- Payments
- Financial Services
website: https://www.remitly.com
---
