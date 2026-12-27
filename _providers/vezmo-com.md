---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.vezmo.com
  baseurl_source: declared
  description: Vezmo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Vezmo API
  slug: vezmo-com-api
artifact_total: 14
asyncapis:
- description: ''
  name: Vezmo Com Webhooks
  slug: vezmo-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/vezmo-com/rate-limits/vezmo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vezmo-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vezmo-com/plans/vezmo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vezmo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vezmo-com/rules/vezmo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vezmo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vezmo-com/json-ld/vezmo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vezmo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vezmo-com/vocabulary/vezmo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vezmo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vezmo-com/asyncapi/vezmo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vezmo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vezmo-com/data-model/vezmo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vezmo-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vezmo-com/changelog/vezmo-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vezmo-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/vezmo-com/conventions/vezmo-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vezmo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vezmo-com/conventions/vezmo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vezmo-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vezmo-com/authentication/vezmo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vezmo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/vezmo-com/conformance/vezmo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vezmo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vezmo-com/llms/vezmo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vezmo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vezmo-com/hosts/vezmo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vezmo-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://user.vezmo.com/sign-up
- group: operate
  title: ''
  type: ChangeLog
  url: https://vezmo.com/docs/developers/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://vezmo.com/docs/developers/quickstart
- group: auth
  href: https://artifacts.apis.io/vezmo-com/security/vezmo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vezmo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vezmo.com
- group: docs
  title: ''
  type: Documentation
  url: https://user.vezmo.com/docs/v1
- group: start
  title: ''
  type: DeveloperPortal
  url: https://user.vezmo.com
- group: docs
  title: ''
  type: APIReference
  url: https://user.vezmo.com/docs/v1
- group: commercial
  title: ''
  type: Pricing
  url: https://vezmo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://vezmo.com/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vezmo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vezmo.com/privacy-policy
coverage:
  checked: '2026-12-10'
  detail: Provider documentation is publicly accessible but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be found after probing standard locations.
  evidence:
  - status: 404
    url: https://api.vezmo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Vezmo provides business banking, payments, and card solutions for freelancers and teams. Their platform enables holding and converting multiple currencies, stablecoin transactions, and global payouts in over 150 currencies. Vezmo offers virtual and physical cards with customizable limits, invoicing, billing, and API integration for seamless financial operations.
image: https://vezmo.com/og/home.jpg
json_schemas:
- name: DeleteRecipientsIdResponse
  property_count: 6
  slug: vezmo-com-delete-recipients-id-response
- name: GetApiV1MerchantDisputeResponse
  property_count: 3
  slug: vezmo-com-get-api-v1-merchant-dispute-response
- name: GetApiV1SecurePaymentsClienttokenStatusResponse
  property_count: 6
  slug: vezmo-com-get-api-v1-secure-payments-clienttoken-status-response
- name: PostApiV1MerchantPaymentPaymentidRefundResponse
  property_count: 3
  slug: vezmo-com-post-api-v1-merchant-payment-paymentid-refund-response
- name: PostOauthTokenResponse
  property_count: 6
  slug: vezmo-com-post-oauth-token-response
- name: PostRecipientsResponse
  property_count: 6
  slug: vezmo-com-post-recipients-response
jsonld:
- class_count: 19
  name: Vezmo Com Context
  property_count: 18
  slug: vezmo-com-context
layout: provider
modified: '2026-12-10'
name: Vezmo
nav: Providers
network: true
overview: 'Vezmo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Banking, and Cards.


  The Vezmo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vezmo''s developer surface includes changelog, authentication, signup flow, getting-started guide, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: Vezmo Plans Pricing
  plan_count: 4
  slug: vezmo-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 10
  name: Vezmo Rate Limits
  slug: vezmo-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Vezmo API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: vezmo-com-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    base: 48.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.14
  coverage:
    artifact_dirs: 24
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vezmo Authentication
  slug: vezmo-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Vezmo Domain Security
  slug: vezmo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vezmo-com
tags:
- Company
- Payments
- Banking
- Cards
website: https://vezmo.com
---
