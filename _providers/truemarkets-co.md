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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
  score: 31.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Trade tokenized stocks, crypto and stablecoins through one API, for your own account or for your users.
  name: True Markets API
  slug: true-markets-api
- baseURL: https://api.truemarkets.co
  baseurl_source: declared
  description: True Markets API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: True Markets API
  slug: truemarkets-co-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/truemarkets-co/capabilities/truemarkets-co-capability-edges.yml
  title: True Markets Business Capability Map
  type: CapabilityMap
  url: capabilities/truemarkets-co-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/truemarkets-co/rate-limits/truemarkets-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truemarkets-co-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/truemarkets-co/rules/truemarkets-co-rules.yml
  title: ''
  type: Spectral
  url: rules/truemarkets-co-rules.yml
- group: design
  href: https://artifacts.apis.io/truemarkets-co/json-ld/truemarkets-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/truemarkets-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/truemarkets-co/vocabulary/truemarkets-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truemarkets-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/truemarkets-co/data-model/truemarkets-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truemarkets-co-data-model.yml
- group: operate
  href: https://artifacts.apis.io/truemarkets-co/changelog/truemarkets-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/truemarkets-co-changelog.yml
- group: auth
  href: https://artifacts.apis.io/truemarkets-co/security/truemarkets-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/truemarkets-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truemarkets-co/authentication/truemarkets-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truemarkets-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/truemarkets-co/conformance/truemarkets-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truemarkets-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/truemarkets-co/llms/truemarkets-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truemarkets-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/truemarkets-co/well-known/truemarkets-co-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truemarkets-co-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/truemarkets-co/well-known/truemarkets-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truemarkets-co-security.txt
- group: auth
  href: https://artifacts.apis.io/truemarkets-co/well-known/truemarkets-co-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truemarkets-co-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/truemarkets-co/well-known/truemarkets-co-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truemarkets-co-dashboard-security.txt
- group: auth
  href: https://artifacts.apis.io/truemarkets-co/well-known/truemarkets-co-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truemarkets-co-app-security.txt
- group: auth
  href: https://artifacts.apis.io/truemarkets-co/well-known/truemarkets-co-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truemarkets-co-api-security.txt
- group: agent
  href: https://artifacts.apis.io/truemarkets-co/well-known/truemarkets-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truemarkets-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/truemarkets-co/hosts/truemarkets-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truemarkets-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/truemarkets-co/vendors/truemarkets-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truemarkets-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truemarkets.co/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://status.truemarkets.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.truemarkets.co/privacypolicy
- group: start
  title: ''
  type: Login
  url: https://dashboard.truemarkets.co/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.truemarkets.co/documentation/changelog/
- group: company
  title: ''
  type: Blog
  url: https://blog.truemarkets.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.truemarkets.co/gateway/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.truemarkets.co\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.truemarkets.co/
- group: auth
  href: https://artifacts.apis.io/truemarkets-co/security/truemarkets-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truemarkets-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truemarkets-co/security/truemarkets-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truemarkets-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truemarkets.co/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://truemarkets.co/api/mcp
  - status: 403
    url: https://blog.truemarkets.co/mcp
  - status: 200
    url: https://truemarkets.co/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: True Markets is a fintech platform offering tokenized stock, crypto and stablecoin trading through a unified API. It provides market data, order routing, and execution across on‑chain and traditional venues, with self‑custody, compliance controls, and low‑latency matching. The service targets developers, neobanks, brokerages, and institutional clients seeking to integrate tokenized asset trading into their applications.
image: https://truemarkets.co/opengraph-image-4usi79?3e4739fa61032983
json_schemas:
- name: PostOrdersResponse
  property_count: 2
  slug: truemarkets-co-post-orders-response
- name: PostQuotesRequest
  property_count: 5
  slug: truemarkets-co-post-quotes-request
- name: PostV1AuthTokenRefreshRequest
  property_count: 1
  slug: truemarkets-co-post-v1-auth-token-refresh-request
- name: PostV1AuthTokenRefreshResponse
  property_count: 2
  slug: truemarkets-co-post-v1-auth-token-refresh-response
- name: PostV1GatewayQuotesRequest
  property_count: 5
  slug: truemarkets-co-post-v1-gateway-quotes-request
jsonld:
- class_count: 5
  name: Truemarkets Co Context
  property_count: 9
  slug: truemarkets-co-context
layout: provider
modified: '2026-11-27'
name: True Markets
nav: Providers
network: true
overview: 'True Markets is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Tokenized Stocks, Crypto Trading, Self-Custody, API Access, and Institutional Gateway.


  The True Markets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  True Markets'' developer surface includes changelog, authentication, engineering blog, getting-started guide, API reference, and 27 more developer resources.'
random_paper: 22
rate_limits:
- limit_count: 17
  name: True Markets Rate Limits
  slug: truemarkets-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: True Markets API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: truemarkets-co-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 38.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.84
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 66.7
  previous_composite: 40.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: True Markets Authentication
  slug: truemarkets-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: True Markets Domain Security
  slug: truemarkets-co-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: True Markets Vulnerability Disclosure
  slug: truemarkets-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: truemarkets-co
tags:
- Tokenized Stocks
- Crypto Trading
- Self-Custody
- API Access
- Institutional Gateway
- On‑chain Liquidity
website: https://truemarkets.co/
---
