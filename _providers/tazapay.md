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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Tazapay cross‑border payments API
  name: Tazapay API
  slug: tazapay-api-2
- baseURL: https://service-sandbox.tazapay.com
  baseurl_source: declared
  description: Tazapay API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Tazapay API
  slug: tazapay-api
artifact_total: 13
asyncapis:
- description: ''
  name: Tazapay Webhooks
  slug: tazapay-webhooks
common:
- group: design
  href: https://artifacts.apis.io/tazapay/rules/tazapay-rules.yml
  title: ''
  type: Spectral
  url: rules/tazapay-rules.yml
- group: design
  href: https://artifacts.apis.io/tazapay/json-ld/tazapay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tazapay-context.jsonld
- group: design
  href: https://artifacts.apis.io/tazapay/vocabulary/tazapay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tazapay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tazapay/asyncapi/tazapay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tazapay-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tazapay/data-model/tazapay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tazapay-data-model.yml
- group: start
  href: https://artifacts.apis.io/tazapay/sandbox/tazapay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tazapay-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/tazapay/authentication/tazapay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tazapay-authentication.yml
- group: design
  href: https://artifacts.apis.io/tazapay/conformance/tazapay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tazapay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tazapay/llms/tazapay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tazapay-llms.txt
- group: other
  href: https://artifacts.apis.io/tazapay/a2a/tazapay-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tazapay-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tazapay/well-known/tazapay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tazapay-well-known.yml
- group: other
  href: https://artifacts.apis.io/tazapay/hosts/tazapay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tazapay-hosts.yml
- group: other
  href: https://artifacts.apis.io/tazapay/vendors/tazapay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tazapay-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tazapay.com/legal/buyer/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.tazapay.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tazapay.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tazapay.com/legal/privacypolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://tazapay.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.tazapay.com/changelog/2026/q4/december/payout-bank-metadata-corridor-fields
- group: company
  title: ''
  type: Blog
  url: https://tazapay.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tazapay.com/getting-started/overview/get-started-with-tazapay
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tazapay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tazapay.com\
- group: docs
  title: ''
  type: APIReference
  url: https://developer.tazapay.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tazapay
- group: auth
  href: https://artifacts.apis.io/tazapay/security/tazapay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tazapay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tazapay.com
created: '2026-12-20'
description: Tazapay provides a cross‑border B2B payments platform that enables businesses to collect, hold, convert and payout funds globally. It supports over 170 payment methods across 40+ currencies, offers stable‑coin settlements, same‑day payouts in 70+ markets, and tools like Tazamatch for payee verification. The service includes collection accounts, global accounts, and a developer API for seamless integration.
image: https://cdn.prod.website-files.com/6598f4892384e3889d845a2d/6b2588e9bd1971cbf9ec4ab0_a0165b4a5ccbe749c56cc26d63b5bd0a_tazapay_og.png
json_schemas:
- name: PostV3BeneficiaryResponse
  property_count: 5
  slug: tazapay-post-v3-beneficiary-response
- name: PostV3CheckoutRequest
  property_count: 12
  slug: tazapay-post-v3-checkout-request
- name: PostV3CheckoutResponse
  property_count: 11
  slug: tazapay-post-v3-checkout-response
- name: PostV3CollectionAccountResponse
  property_count: 16
  slug: tazapay-post-v3-collection-account-response
- name: PostV3PayoutRequest
  property_count: 8
  slug: tazapay-post-v3-payout-request
- name: PostV3VerifyPayeeResponse
  property_count: 5
  slug: tazapay-post-v3-verify-payee-response
jsonld:
- class_count: 8
  name: Tazapay Context
  property_count: 48
  slug: tazapay-context
layout: provider
modified: '2026-12-20'
name: Tazapay
nav: Providers
network: true
overview: 'Tazapay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Payment Gateway, Cross-Border Payments, Stablecoin Services, and Global Collections.


  The Tazapay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tazapay''s developer surface includes sandbox, authentication, support, pricing, changelog, engineering blog, getting-started guide, and 20 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Tazapay API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: tazapay-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 19.5
      score: 20.2
      weight: 0.15
    base: 41.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tazapay Authentication
  slug: tazapay-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tazapay Domain Security
  slug: tazapay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tazapay
tags:
- Payments
- Payment Gateway
- Cross-Border Payments
- Stablecoin Services
- Global Collections
- Payouts
- Fintech Infrastructure
website: https://tazapay.com
---
