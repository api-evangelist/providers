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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Developer documentation for Resistance Tools on the TON network.
  name: Resistance Tools API
  slug: resistance-tools-api
- description: 'Resistance Tools v2 API as documented publicly: 40 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Resistance Tools v2 API
  slug: v2-api
- description: 'Resistance Tools v3 API as documented publicly: 47 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Resistance Tools v3 API
  slug: v3-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/resistance-dog/capabilities/resistance-dog-capability-edges.yml
  title: Resistance Tools Business Capability Map
  type: CapabilityMap
  url: capabilities/resistance-dog-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/resistance-dog/rules/resistance-dog-rules.yml
  title: ''
  type: Spectral
  url: rules/resistance-dog-rules.yml
- group: design
  href: https://artifacts.apis.io/resistance-dog/json-ld/resistance-dog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/resistance-dog-context.jsonld
- group: design
  href: https://artifacts.apis.io/resistance-dog/vocabulary/resistance-dog-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/resistance-dog-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/resistance-dog/data-model/resistance-dog-data-model.yml
  title: ''
  type: DataModel
  url: data-model/resistance-dog-data-model.yml
- group: auth
  href: https://artifacts.apis.io/resistance-dog/authentication/resistance-dog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/resistance-dog-authentication.yml
- group: design
  href: https://artifacts.apis.io/resistance-dog/conformance/resistance-dog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resistance-dog-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resistance-dog/llms/resistance-dog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resistance-dog-llms.txt
- group: auth
  href: https://artifacts.apis.io/resistance-dog/well-known/resistance-dog-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/resistance-dog-app-security.txt
- group: agent
  href: https://artifacts.apis.io/resistance-dog/well-known/resistance-dog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resistance-dog-well-known.yml
- group: other
  href: https://artifacts.apis.io/resistance-dog/hosts/resistance-dog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resistance-dog-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TONresistor
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.resistance.dog/applications/ton-connect/get-started
- group: company
  title: ''
  type: Blog
  url: https://resistance.dog/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.resistance.dog/
- group: auth
  href: https://artifacts.apis.io/resistance-dog/security/resistance-dog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resistance-dog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resistance.dog/
coverage:
  checked: '2026-11-23'
  detail: Docs site loads via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.resistance.dog
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Resistance Tools is a community-driven platform offering open-source projects, documentation, and applications for the TON network. It provides tools such as Tonnet Browser, AI agents, decentralized storage solutions, and various utilities aimed at enhancing privacy, security, and developer experience on the Open Network. The platform aggregates projects, blogs, and resources to support developers and enthusiasts in building and deploying decentralized applications.
image: https://resistance.dog/assets/preview.png
json_schemas:
- name: GetApiV2GetaddressbalanceResponse
  property_count: 3
  slug: resistance-dog-get-api-v2-getaddressbalance-response
- name: GetApiV2GetaddressinformationResponse
  property_count: 3
  slug: resistance-dog-get-api-v2-getaddressinformation-response
- name: GetApiV2GetextendedaddressinformationResponse
  property_count: 3
  slug: resistance-dog-get-api-v2-getextendedaddressinformation-response
- name: GetApiV2GetwalletinformationResponse
  property_count: 3
  slug: resistance-dog-get-api-v2-getwalletinformation-response
- name: PostApiV2JsonrpcRequest
  property_count: 4
  slug: resistance-dog-post-api-v2-jsonrpc-request
jsonld:
- class_count: 5
  name: Resistance Dog Context
  property_count: 6
  slug: resistance-dog-context
layout: provider
modified: '2026-11-23'
name: Resistance Tools
nav: Providers
network: true
overview: 'Resistance Tools is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including v2 API, v3 API, and 1 more. Tagged areas include Decentralized, Open Network, Tools, Community, and Privacy.


  The Resistance Tools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Resistance Tools'' developer surface includes authentication, getting-started guide, engineering blog, documentation, and 13 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Resistance Tools API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: resistance-dog-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 25.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.01
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 24.9
    developer_ergonomics: 34.9
    discoverability: 80.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Resistance Tools Authentication
  slug: resistance-dog-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Resistance Tools Domain Security
  slug: resistance-dog-domain-security
  summary_line: TLSv1.3 · HSTS
slug: resistance-dog
tags:
- Decentralized
- Open Network
- Tools
- Community
- Privacy
website: https://resistance.dog/
---
