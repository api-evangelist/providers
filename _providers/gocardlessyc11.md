---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: API reference for GoCardless payment processing
  name: GoCardless API
  slug: gocardless-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: GoCardless API Reference API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: GoCardless API Reference API
  slug: api-reference-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: GoCardless Overview API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: GoCardless Overview API
  slug: bank-account-data-api
artifact_total: 23
asyncapis:
- description: ''
  name: Gocardlessyc11 Webhooks
  slug: gocardlessyc11-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gocardlessyc11/capabilities/gocardlessyc11-capability-edges.yml
  title: GoCardless Business Capability Map
  type: CapabilityMap
  url: capabilities/gocardlessyc11-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/gocardlessyc11/rate-limits/gocardlessyc11-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gocardlessyc11-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gocardlessyc11/plans/gocardlessyc11-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gocardlessyc11-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gocardlessyc11/rules/gocardlessyc11-rules.yml
  title: ''
  type: Spectral
  url: rules/gocardlessyc11-rules.yml
- group: design
  href: https://artifacts.apis.io/gocardlessyc11/json-ld/gocardlessyc11-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gocardlessyc11-context.jsonld
- group: design
  href: https://artifacts.apis.io/gocardlessyc11/vocabulary/gocardlessyc11-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gocardlessyc11-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gocardlessyc11/asyncapi/gocardlessyc11-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gocardlessyc11-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gocardlessyc11/data-model/gocardlessyc11-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gocardlessyc11-data-model.yml
- group: build
  href: https://artifacts.apis.io/gocardlessyc11/cli/gocardlessyc11-cli.yml
  title: ''
  type: CLI
  url: cli/gocardlessyc11-cli.yml
- group: operate
  href: https://artifacts.apis.io/gocardlessyc11/changelog/gocardlessyc11-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gocardlessyc11-changelog.yml
- group: design
  href: https://artifacts.apis.io/gocardlessyc11/conventions/gocardlessyc11-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gocardlessyc11-conventions.yml
- group: start
  href: https://artifacts.apis.io/gocardlessyc11/sandbox/gocardlessyc11-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gocardlessyc11-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/gocardlessyc11/authentication/gocardlessyc11-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gocardlessyc11-authentication.yml
- group: design
  href: https://artifacts.apis.io/gocardlessyc11/conformance/gocardlessyc11-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gocardlessyc11-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gocardlessyc11/llms/gocardlessyc11-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gocardlessyc11-llms.txt
- group: auth
  href: https://artifacts.apis.io/gocardlessyc11/well-known/gocardlessyc11-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gocardlessyc11-security.txt
- group: agent
  href: https://artifacts.apis.io/gocardlessyc11/well-known/gocardlessyc11-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gocardlessyc11-well-known.yml
- group: other
  href: https://artifacts.apis.io/gocardlessyc11/hosts/gocardlessyc11-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gocardlessyc11-hosts.yml
- group: other
  href: https://artifacts.apis.io/gocardlessyc11/vendors/gocardlessyc11-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gocardlessyc11-vendors.yml
- group: build
  href: https://artifacts.apis.io/gocardlessyc11/packages/gocardlessyc11-packages.yml
  title: ''
  type: SDKs
  url: packages/gocardlessyc11-packages.yml
- group: build
  href: https://artifacts.apis.io/gocardlessyc11/packages/gocardlessyc11-packages.yml
  title: ''
  type: Packages
  url: packages/gocardlessyc11-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.gocardless.com/hc/en-gb
- group: auth
  title: ''
  type: Security
  url: https://gocardless.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gocardless.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gocardless.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://gocardless.com/about/press
- group: start
  title: ''
  type: Login
  url: https://manage.gocardless.com/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.gocardless.com
- group: company
  title: ''
  type: Blog
  url: https://gocardless.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gocardless.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gocardless.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gocardless.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gocardless
- group: auth
  href: https://artifacts.apis.io/gocardlessyc11/security/gocardlessyc11-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gocardlessyc11-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gocardlessyc11/security/gocardlessyc11-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gocardlessyc11-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gocardless.com
coverage:
  checked: '2026-12-03'
  detail: API reference page is a JavaScript‑rendered Next.js site with no static OpenAPI spec
  evidence:
  - status: 200
    url: https://docs.gocardless.com/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: GoCardless provides a simple, secure, and efficient online payment processing solution that enables businesses to collect recurring and one‑off payments directly from customers’ bank accounts. The platform offers a suite of tools including payment builder, advanced fraud protection, and integration options for various business sizes, from small businesses to enterprises. GoCardless is authorised by the Financial Conduct Authority and serves merchants worldwide, helping them streamline cash flow and reduce payment failures.
image: https://framerusercontent.com/assets/u1Fb2JixyzeuTWWklulTWNdJvs4.png
json_schemas:
- name: GetApiV2AgreementsEnduserIdResponse
  property_count: 8
  slug: gocardlessyc11-get-api-v2-agreements-enduser-id-response
- name: GetApiV2InstitutionsIdResponse
  property_count: 11
  slug: gocardlessyc11-get-api-v2-institutions-id-response
- name: GetApiV2RequisitionsIdResponse
  property_count: 14
  slug: gocardlessyc11-get-api-v2-requisitions-id-response
- name: GetBillingRequestsBillingrequestidInstitutionsResponse
  property_count: 10
  slug: gocardlessyc11-get-billing-requests-billingrequestid-institutions-response
- name: GetExportsResponse
  property_count: 10
  slug: gocardlessyc11-get-exports-response
- name: GetInstitutionsResponse
  property_count: 11
  slug: gocardlessyc11-get-institutions-response
- name: PostApiV2AgreementsEnduserRequestRequest
  property_count: 5
  slug: gocardlessyc11-post-api-v2-agreements-enduser-request-request
- name: PostApiV2RequisitionsRequestRequest
  property_count: 8
  slug: gocardlessyc11-post-api-v2-requisitions-request-request
- name: PostApiV2RequisitionsRequestResponse
  property_count: 13
  slug: gocardlessyc11-post-api-v2-requisitions-request-response
- name: PostMandatePdfsRequest
  property_count: 30
  slug: gocardlessyc11-post-mandate-pdfs-request
- name: PostPaymentsRequest
  property_count: 8
  slug: gocardlessyc11-post-payments-request
- name: PostPaymentsResponse
  property_count: 11
  slug: gocardlessyc11-post-payments-response
jsonld:
- class_count: 120
  name: Gocardlessyc11 Context
  property_count: 230
  slug: gocardlessyc11-context
layout: provider
modified: '2026-12-02'
name: GoCardless
nav: Providers
network: true
overview: 'GoCardless is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including API Reference API, Overview API, and 1 more. Tagged areas include Payments, Fintech, Direct Debit, and Recurring Payments.


  The GoCardless catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GoCardless'' developer surface includes CLI, changelog, sandbox, authentication, support, pricing, engineering blog, and 29 more developer resources.'
plans:
- name: GoCardless Plans Pricing
  plan_count: 4
  slug: gocardlessyc11-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: GoCardless Rate Limits
  slug: gocardlessyc11-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: GoCardless API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: gocardlessyc11-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    base: 53.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.09
  coverage:
    artifact_dirs: 29
    catalog_earned: 79.8
    catalog_earned_first_party: 24.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 33.4
    developer_ergonomics: 79.1
    discoverability: 73.2
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gocardlessyc11/gocardlessyc11-2026-12-08T212638.png
security:
- kind: authentication
  name: GoCardless Authentication
  slug: gocardlessyc11-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GoCardless Domain Security
  slug: gocardlessyc11-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GoCardless Vulnerability Disclosure
  slug: gocardlessyc11-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gocardlessyc11
tags:
- Payments
- Fintech
- Direct Debit
- Recurring Payments
website: https://gocardless.com
---
