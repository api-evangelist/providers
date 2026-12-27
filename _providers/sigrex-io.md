---
access_model:
  confidence: medium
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sigrex.io
  baseurl_source: declared
  description: 'Sigrex API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Sigrex API
  slug: sigrex-io-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/sigrex-io/plans/sigrex-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sigrex-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sigrex-io/rules/sigrex-io-rules.yml
  title: ''
  type: Spectral
  url: rules/sigrex-io-rules.yml
- group: design
  href: https://artifacts.apis.io/sigrex-io/json-ld/sigrex-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sigrex-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/sigrex-io/vocabulary/sigrex-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sigrex-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sigrex-io/data-model/sigrex-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sigrex-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sigrex-io/changelog/sigrex-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sigrex-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sigrex-io/security/sigrex-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sigrex-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sigrex-io/authentication/sigrex-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sigrex-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/sigrex-io/conformance/sigrex-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sigrex-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sigrex-io/llms/sigrex-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigrex-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/sigrex-io/well-known/sigrex-io-sigrex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sigrex-io-sigrex-security.txt
- group: auth
  href: https://artifacts.apis.io/sigrex-io/well-known/sigrex-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sigrex-io-security.txt
- group: agent
  href: https://artifacts.apis.io/sigrex-io/well-known/sigrex-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sigrex-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sigrex-io/hosts/sigrex-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sigrex-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sigrex-io/vendors/sigrex-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sigrex-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.sigrex.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sigrex.io/more/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sigrex.io/getting-started/webhook
- group: auth
  href: https://artifacts.apis.io/sigrex-io/security/sigrex-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sigrex-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sigrex-io/security/sigrex-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigrex-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sigrex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sigrex.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sigrex.io/api-reference
- group: company
  title: ''
  type: Blog
  url: https://www.sigrex.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sigrex.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sigrex.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sigrex.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sigrexio
created: '2026-11-24'
description: Sigrex provides a trading automation infrastructure that enables developers to write trading strategies in JavaScript, integrate AI assistance, and execute trades across exchanges, DEXs, and prediction markets. The platform offers features such as real‑time market data, strategy versioning, webhook support, and a marketplace for community‑shared strategies. Users can start for free, with paid plans for higher limits and advanced capabilities, and the service includes comprehensive documentation, an MCP server, and SDKs for easy integration.
image: https://www.sigrex.io/img/og/og.png
json_schemas:
- name: DeleteApiV2WebhookBotIdResponse
  property_count: 7
  slug: sigrex-io-delete-api-v2-webhook-bot-id-response
- name: DeleteApiV2WebhookBotShareIdResponse
  property_count: 6
  slug: sigrex-io-delete-api-v2-webhook-bot-share-id-response
- name: PostApiV2WebhookBotResponse
  property_count: 7
  slug: sigrex-io-post-api-v2-webhook-bot-response
- name: PostApiV2WebhookBotShareIdResponse
  property_count: 7
  slug: sigrex-io-post-api-v2-webhook-bot-share-id-response
- name: PutApiV2WebhookBotIdResponse
  property_count: 6
  slug: sigrex-io-put-api-v2-webhook-bot-id-response
- name: PutApiV2WebhookBotIdStatusResponse
  property_count: 7
  slug: sigrex-io-put-api-v2-webhook-bot-id-status-response
jsonld:
- class_count: 27
  name: Sigrex Io Context
  property_count: 8
  slug: sigrex-io-context
layout: provider
modified: '2026-11-24'
name: Sigrex
nav: Providers
network: true
overview: 'Sigrex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trading, Automation, Artificial Intelligence, JavaScript, and Cryptocurrency.


  The Sigrex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sigrex''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Sigrex Plans Pricing
  plan_count: 4
  slug: sigrex-io-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Sigrex API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: sigrex-io-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.9
      facet: regulatory
      mean: 20.6
      score: 33.3
      weight: 0.15
    base: 42.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.2
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.2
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
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sigrex Authentication
  slug: sigrex-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sigrex Domain Security
  slug: sigrex-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sigrex Vulnerability Disclosure
  slug: sigrex-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sigrex-io
tags:
- Trading
- Automation
- Artificial Intelligence
- JavaScript
- Cryptocurrency
website: https://www.sigrex.io/
---
