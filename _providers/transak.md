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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Transak provides fiat on/off ramp APIs for crypto purchases, documented at https://docs.transak.com
  name: Transak API
  slug: transak-api
- baseURL: https://api-gateway-stg.transak.com
  baseurl_source: declared
  description: Transak core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Transak core API
  slug: core-api
- baseURL: https://api-gateway-stg.transak.com
  baseurl_source: declared
  description: Transak public API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Transak public API
  slug: public-api
- baseURL: https://api-gateway-stg.transak.com
  baseurl_source: declared
  description: Transak whitelabel API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Transak whitelabel API
  slug: whitelabel-api
artifact_total: 23
asyncapis:
- description: ''
  name: Transak Webhooks
  slug: transak-webhooks
common:
- group: design
  href: https://artifacts.apis.io/transak/rules/transak-rules.yml
  title: ''
  type: Spectral
  url: rules/transak-rules.yml
- group: design
  href: https://artifacts.apis.io/transak/json-ld/transak-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transak-context.jsonld
- group: design
  href: https://artifacts.apis.io/transak/vocabulary/transak-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transak-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transak/asyncapi/transak-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/transak-webhooks.yml
- group: design
  href: https://artifacts.apis.io/transak/data-model/transak-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transak-data-model.yml
- group: start
  href: https://artifacts.apis.io/transak/sandbox/transak-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/transak-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.transak.com/
- group: auth
  href: https://artifacts.apis.io/transak/security/transak-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/transak-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transak/authentication/transak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transak-authentication.yml
- group: design
  href: https://artifacts.apis.io/transak/conformance/transak-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transak-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transak/llms/transak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transak-llms.txt
- group: auth
  href: https://artifacts.apis.io/transak/well-known/transak-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transak-support-security.txt
- group: auth
  href: https://artifacts.apis.io/transak/well-known/transak-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transak-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/transak/well-known/transak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transak-well-known.yml
- group: other
  href: https://artifacts.apis.io/transak/hosts/transak-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transak-hosts.yml
- group: other
  href: https://artifacts.apis.io/transak/vendors/transak-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transak-vendors.yml
- group: build
  href: https://artifacts.apis.io/transak/packages/transak-packages.yml
  title: ''
  type: SDKs
  url: packages/transak-packages.yml
- group: build
  href: https://artifacts.apis.io/transak/packages/transak-packages.yml
  title: ''
  type: Packages
  url: packages/transak-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transak.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.transak.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transak.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://transak.com/news
- group: company
  title: ''
  type: Blog
  url: https://transak.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.transak.com/getting-started/what-is-transak
- group: docs
  title: ''
  type: Documentation
  url: https://docs.transak.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Transak
- group: auth
  href: https://artifacts.apis.io/transak/security/transak-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/transak-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/transak/security/transak-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transak-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transak/security/transak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transak.com
created: '2026-12-23'
description: 'Transak is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: GetApiV2AuthSessionResponse
  property_count: 1
  slug: transak-get-api-v2-auth-session-response
- name: GetApiV2LookupQuotesResponse
  property_count: 1
  slug: transak-get-api-v2-lookup-quotes-response
- name: GetPartnersApiV2OrdersResponse
  property_count: 7
  slug: transak-get-partners-api-v2-orders-response
- name: PostApiV1AuthLogoutResponse
  property_count: 3
  slug: transak-post-api-v1-auth-logout-response
- name: PostApiV2AuthLoginRequest
  property_count: 2
  slug: transak-post-api-v2-auth-login-request
- name: PostApiV2AuthLoginResponse
  property_count: 1
  slug: transak-post-api-v2-auth-login-response
- name: PostApiV2AuthSessionRequest
  property_count: 1
  slug: transak-post-api-v2-auth-session-request
- name: PostApiV2AuthSessionResponse
  property_count: 6
  slug: transak-post-api-v2-auth-session-response
- name: PostApiV2KycSsnRequest
  property_count: 2
  slug: transak-post-api-v2-kyc-ssn-request
- name: PostApiV2KycSsnResponse
  property_count: 1
  slug: transak-post-api-v2-kyc-ssn-response
- name: PostPartnersApiV2RefreshTokenRequest
  property_count: 1
  slug: transak-post-partners-api-v2-refresh-token-request
- name: PostPartnersApiV2RefreshTokenResponse
  property_count: 1
  slug: transak-post-partners-api-v2-refresh-token-response
jsonld:
- class_count: 15
  name: Transak Context
  property_count: 18
  slug: transak-context
layout: provider
modified: '2026-12-23'
name: Transak
nav: Providers
network: true
overview: 'Transak is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including core API, public API, whitelabel API, and 1 more. Tagged areas include Payments, Crypto On-Ramp, Crypto Off‑ramp, KYC, and Virtual Accounts.


  The Transak catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Transak''s developer surface includes sandbox, authentication, support, engineering blog, getting-started guide, documentation, and 24 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Transak API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: transak-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    base: 37.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.68
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 34.1
    developer_ergonomics: 53.5
    discoverability: 69.6
    operational_transparency: 21.4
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
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Transak Authentication
  slug: transak-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Transak Domain Security
  slug: transak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Transak Vulnerability Disclosure
  slug: transak-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Transak Trust Center
  slug: transak-trust-center
  summary_line: SOC 2, ISO 27001
slug: transak
tags:
- Payments
- Crypto On-Ramp
- Crypto Off‑ramp
- KYC
- Virtual Accounts
- Web3 Infrastructure
website: https://transak.com
---
