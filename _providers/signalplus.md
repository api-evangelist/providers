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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SignalPlus API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: SignalPlus API
  slug: signalplus-api
artifact_total: 14
asyncapis:
- description: ''
  name: Signalplus Webhooks
  slug: signalplus-webhooks
common:
- group: design
  href: https://artifacts.apis.io/signalplus/rules/signalplus-rules.yml
  title: ''
  type: Spectral
  url: rules/signalplus-rules.yml
- group: design
  href: https://artifacts.apis.io/signalplus/json-ld/signalplus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signalplus-context.jsonld
- group: design
  href: https://artifacts.apis.io/signalplus/vocabulary/signalplus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signalplus-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/signalplus/asyncapi/signalplus-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/signalplus-webhooks.yml
- group: design
  href: https://artifacts.apis.io/signalplus/data-model/signalplus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signalplus-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.signalplus.com/en/security
- group: auth
  href: https://artifacts.apis.io/signalplus/authentication/signalplus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signalplus-authentication.yml
- group: design
  href: https://artifacts.apis.io/signalplus/conformance/signalplus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signalplus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signalplus/llms/signalplus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signalplus-llms.txt
- group: other
  href: https://artifacts.apis.io/signalplus/hosts/signalplus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/signalplus-hosts.yml
- group: other
  href: https://artifacts.apis.io/signalplus/vendors/signalplus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/signalplus-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.signalplus.com/en/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.signalplus.com/en/news
- group: docs
  title: ''
  type: Documentation
  url: https://docs.signalplus.com/
- group: auth
  href: https://artifacts.apis.io/signalplus/security/signalplus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signalplus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signalplus/security/signalplus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signalplus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signalplus/security/signalplus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalplus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.signalplus.com
created: '2026-12-21'
description: SignalPlus provides trading infrastructure for traders and developers, offering a web and mobile trading terminal, automated market making (MMBot), and structured product solutions. The platform integrates with major exchanges, delivers market data, analytics, and APIs for custom trading strategies, targeting professional traders, market makers, and fintech partners. Founded in 2021, SignalPlus operates globally with a focus on security, compliance, and high-performance execution.
image: https://www.signalplus.com/brand/og.png
json_schemas:
- name: PostApiBlockRfqsGetMmpConfigResponse
  property_count: 10
  slug: signalplus-post-api-block-rfqs-get-mmp-config-response
- name: PostApiBlockRfqsGetRfqUserInfoResponse
  property_count: 8
  slug: signalplus-post-api-block-rfqs-get-rfq-user-info-response
- name: PostApiBlockRfqsGetRfqsRequest
  property_count: 3
  slug: signalplus-post-api-block-rfqs-get-rfqs-request
- name: PostApiBlockRfqsGetRfqsResponse
  property_count: 38
  slug: signalplus-post-api-block-rfqs-get-rfqs-response
- name: PostApiBlockRfqsTradeRequest
  property_count: 14
  slug: signalplus-post-api-block-rfqs-trade-request
- name: PostApiBlockRfqsTradeResponse
  property_count: 39
  slug: signalplus-post-api-block-rfqs-trade-response
jsonld:
- class_count: 9
  name: Signalplus Context
  property_count: 34
  slug: signalplus-context
layout: provider
modified: '2026-12-21'
name: SignalPlus
nav: Providers
network: true
overview: 'SignalPlus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Infrastructure, and Fintech.


  The SignalPlus catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SignalPlus'' developer surface includes authentication, documentation, and 16 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: SignalPlus API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: signalplus-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 20.6
      score: 28.8
      weight: 0.15
    base: 25.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.72
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SignalPlus Authentication
  slug: signalplus-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SignalPlus Domain Security
  slug: signalplus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SignalPlus Vulnerability Disclosure
  slug: signalplus-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: SignalPlus Trust Center
  slug: signalplus-trust-center
  summary_line: SOC 2, ISO 27001
slug: signalplus
tags:
- Company
- Trading
- Infrastructure
- Fintech
website: https://www.signalplus.com
---
