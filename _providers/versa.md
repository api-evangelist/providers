---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: paginated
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.versa.org
  baseurl_source: declared
  description: 'Custodial client API for posting bookings and receipt events to Versa, looking up a transaction and its receipt-retrieval state, fetching fresh download URLs and extracted receipt data for files, and '
  name: Versa Platform API
  slug: versa-platform-api
- baseURL: https://registry.versa.org
  baseurl_source: declared
  description: 'Versa protocol registry used by senders and receivers: register a receipt and get the matching authorized receivers, check out a receipt for decryption, query receivers, generate Versa Link tokens, up'
  name: Versa Registry API
  slug: versa-registry-api
- baseURL: https://custodial.versa.org
  baseurl_source: declared
  description: 'Custodial service host that receives and decrypts receipts on behalf of custodial clients, accepts card-transaction receipt retrieval requests, and serves receipt PDFs; it also continues to serve the '
  name: Versa Custodial API
  slug: versa-custodial-api
artifact_total: 24
asyncapis:
- description: ''
  name: Versa Webhooks
  slug: versa-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/versa/plans/versa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/versa-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/versa/rules/versa-rules.yml
  title: ''
  type: Spectral
  url: rules/versa-rules.yml
- group: design
  href: https://artifacts.apis.io/versa/json-ld/versa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/versa-context.jsonld
- group: design
  href: https://artifacts.apis.io/versa/vocabulary/versa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/versa-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/versa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/versa/asyncapi/versa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/versa-webhooks.yml
- group: design
  href: https://artifacts.apis.io/versa/data-model/versa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/versa-data-model.yml
- group: design
  href: https://artifacts.apis.io/versa/components/versa-components.yml
  title: ''
  type: Components
  url: components/versa-components.yml
- group: operate
  href: https://artifacts.apis.io/versa/changelog/versa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/versa-changelog.yml
- group: design
  href: https://artifacts.apis.io/versa/conventions/versa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/versa-conventions.yml
- group: design
  href: https://artifacts.apis.io/versa/conventions/versa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/versa-conventions.yml
- group: start
  href: https://artifacts.apis.io/versa/sandbox/versa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/versa-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://versa.org/security
- group: auth
  href: https://artifacts.apis.io/versa/authentication/versa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/versa-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.versa.org/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://versa.hyperping.app/
- group: design
  href: https://artifacts.apis.io/versa/lifecycle/versa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/versa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/versa/errors/versa-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/versa-error-codes.yml
- group: design
  href: https://artifacts.apis.io/versa/conformance/versa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/versa-conformance.yml
- group: other
  href: https://artifacts.apis.io/versa/hosts/versa-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/versa-hosts.yml
- group: build
  href: https://artifacts.apis.io/versa/integrations/versa-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/versa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/versa/vendors/versa-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/versa-vendors.yml
- group: build
  href: https://artifacts.apis.io/versa/packages/versa-packages.yml
  title: ''
  type: SDKs
  url: packages/versa-packages.yml
- group: build
  href: https://artifacts.apis.io/versa/packages/versa-packages.yml
  title: ''
  type: Packages
  url: packages/versa-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://versa.org/security
- group: auth
  href: https://artifacts.apis.io/versa/security/versa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/versa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/versa/security/versa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/versa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/versa/security/versa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/versa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://versa.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.versa.org
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.versa.org/introduction
- group: company
  title: ''
  type: Blog
  url: https://versa.org/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.versa.org/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/versa-protocol
- group: start
  title: ''
  type: SignUp
  url: https://app.versa.org/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.versa.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://versa.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://versa.org/terms
- group: operate
  title: ''
  type: Support
  url: https://versa.org/faq
- group: other
  title: ''
  type: Subprocessors
  url: https://versa.org/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://versa.org/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/versa-protocol/rust-client
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/versa-protocol/versa-js
created: '2026-12-24'
description: Versa runs the Versa protocol and Versa Direct, a platform that collects itemized hotel folios and travel receipts, matches them to card transactions and bookings, and delivers them to the expense, travel and finance systems a company already uses. Merchants send structured, encrypted receipts peer-to-peer to authorized receivers (banks and spend-management apps) found through the Versa Registry, and custodial clients post bookings to the Events API and track receipt retrieval through the Transactions, Files and Flags APIs and webhooks. Versa is backed by Y Combinator.
image: https://versa.org/og-image.png
json_schemas:
- name: Booking
  property_count: 5
  slug: versa-booking
- name: GetFlagsResponse
  property_count: 6
  slug: versa-get-flags-response
- name: Itinerary
  property_count: 4
  slug: versa-itinerary
- name: PostCardTransactionReceiptRetrievalRequest
  property_count: 1
  slug: versa-post-card-transaction-receipt-retrieval-request
- name: PostCheckoutResponse
  property_count: 7
  slug: versa-post-checkout-response
- name: PostEventsRequest
  property_count: 4
  slug: versa-post-events-request
- name: PostReceiverQueryResponse
  property_count: 2
  slug: versa-post-receiver-query-response
- name: PostRegisterResponse
  property_count: 5
  slug: versa-post-register-response
- name: Receipt
  property_count: 5
  slug: versa-receipt
jsonld:
- class_count: 18
  name: Versa Context
  property_count: 39
  slug: versa-context
layout: provider
modified: '2026-12-24'
name: Versa
nav: Providers
network: true
overview: 'Versa is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Platform API, Registry API, and Custodial API. Tagged areas include Company, Receipts, Expense Management, Travel, and Hotel Folios.


  The Versa catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Versa''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, signup flow, and 36 more developer resources.'
plans:
- name: Versa Plans Pricing
  plan_count: 1
  slug: versa-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Versa Rate Limits
  slug: versa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Versa API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: versa-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.35
      facet: regulatory
      mean: 15.1
      score: 44.1
      weight: 0.15
    base: 48.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.62
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 55.2
    discoverability: 71.4
    operational_transparency: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Versa Authentication
  slug: versa-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Versa Domain Security
  slug: versa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Versa Vulnerability Disclosure
  slug: versa-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Versa Trust Center
  slug: versa-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: versa-flag-receipt-issue
  slug: versa-flag-receipt-issue
  url: https://artifacts.apis.io/versa/skills/versa-flag-receipt-issue.md
- name: versa-send-receipt
  slug: versa-send-receipt
  url: https://artifacts.apis.io/versa/skills/versa-send-receipt.md
- name: versa-track-booking-receipt
  slug: versa-track-booking-receipt
  url: https://artifacts.apis.io/versa/skills/versa-track-booking-receipt.md
slug: versa
tags:
- Company
- Receipts
- Expense Management
- Travel
- Hotel Folios
- Invoices
- Fintech
- Webhook
website: https://versa.org
---
