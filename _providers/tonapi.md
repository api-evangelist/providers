---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- baseURL: https://rt.tonapi.io
  baseurl_source: declared
  description: 'TonAPI API as documented publicly: 22 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: TonAPI API
  slug: tonapi-api
artifact_total: 11
asyncapis:
- description: ''
  name: Tonapi Webhooks
  slug: tonapi-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tonapi/capabilities/tonapi-capability-edges.yml
  title: TonAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/tonapi-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/tonapi/rules/tonapi-rules.yml
  title: ''
  type: Spectral
  url: rules/tonapi-rules.yml
- group: design
  href: https://artifacts.apis.io/tonapi/json-ld/tonapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tonapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/tonapi/vocabulary/tonapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tonapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tonapi/asyncapi/tonapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tonapi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tonapi/data-model/tonapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tonapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/tonapi/conformance/tonapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tonapi-conformance.yml
- group: other
  href: https://artifacts.apis.io/tonapi/hosts/tonapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tonapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/tonapi/vendors/tonapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tonapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/tonapi/packages/tonapi-packages.yml
  title: ''
  type: SDKs
  url: packages/tonapi-packages.yml
- group: build
  href: https://artifacts.apis.io/tonapi/packages/tonapi-packages.yml
  title: ''
  type: Packages
  url: packages/tonapi-packages.yml
- group: auth
  href: https://artifacts.apis.io/tonapi/security/tonapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tonapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tonapi.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tonconsole.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tonconsole.com/tonapi/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tonconsole.com/tonapi/rest-api/
- group: operate
  title: ''
  type: Support
  url: https://tonconsole.com/support
- group: company
  title: ''
  type: Blog
  url: https://tonconsole.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tonkeeper
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tonapi.io/terms
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/tonapi/workspace/tonapi
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was found despite accessible documentation pages.
  evidence:
  - status: 200
    url: https://docs.tonconsole.com/tonapi/rest-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: TonAPI provides a simple SaaS platform for developers to build decentralized applications (dApps) and blockchain solutions on the TON network. It offers REST, GraphQL, and streaming APIs to access blockchain data, manage accounts, handle transactions, and integrate services such as webhooks and lite servers. The service includes developer tools, SDKs, and documentation to accelerate development on TON.
image: https://tonapi.io/images/lp-image.png
json_schemas:
- name: GetUsageStatsResponse
  property_count: 4
  slug: tonapi-get-usage-stats-response
- name: GetV2SseAccountsTracesResponse
  property_count: 3
  slug: tonapi-get-v2-sse-accounts-traces-response
- name: GetV2SseAccountsTransactionsResponse
  property_count: 3
  slug: tonapi-get-v2-sse-accounts-transactions-response
- name: GetV2SseBlocksResponse
  property_count: 3
  slug: tonapi-get-v2-sse-blocks-response
- name: GetWebhooksResponse
  property_count: 3
  slug: tonapi-get-webhooks-response
- name: GetWebhooksWebhookidAccountTxSubscriptionsResponse
  property_count: 6
  slug: tonapi-get-webhooks-webhookid-account-tx-subscriptions-response
jsonld:
- class_count: 15
  name: Tonapi Context
  property_count: 23
  slug: tonapi-context
layout: provider
modified: '2026-11-16'
name: TonAPI
nav: Providers
network: true
overview: 'TonAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Developer Tools, and Software-as-a-Service.


  The TonAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TonAPI''s developer surface includes documentation, API reference, support, engineering blog, and 17 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: TonAPI API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: tonapi-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 25.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.59
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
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
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TonAPI Domain Security
  slug: tonapi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tonapi
tags:
- Company
- Blockchain
- Developer Tools
- Software-as-a-Service
website: https://tonapi.io/
---
