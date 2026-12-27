---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for the MCP Telegram connector, enabling AI assistants to access Telegram via the MCP protocol.
  name: MCP Telegram API
  slug: mcp-telegram-api
- description: 'mcp-telegram-com API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: mcp-telegram-com API
  slug: mcp-telegram-com-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/mcp-telegram-com/rules/mcp-telegram-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mcp-telegram-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mcp-telegram-com/json-ld/mcp-telegram-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcp-telegram-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcp-telegram-com/vocabulary/mcp-telegram-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcp-telegram-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcp-telegram-com/data-model/mcp-telegram-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcp-telegram-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mcp-telegram-com/authentication/mcp-telegram-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcp-telegram-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mcp-telegram-com/conformance/mcp-telegram-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcp-telegram-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/mcp-telegram-com/hosts/mcp-telegram-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcp-telegram-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcp-telegram.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcp-telegram.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://mcp-telegram.com/docs/oauth
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp-telegram.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/mcp-telegram-com/security/mcp-telegram-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcp-telegram-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp-telegram.com/
coverage:
  checked: '2026-11-18'
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 0
    url: https://api.mcp-telegram.com/openapi.json
  - status: 404
    url: https://mcp-telegram.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: 'mcp-telegram-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://mcp-telegram.com/opengraph-image
json_schemas:
- name: PostOauthRegisterRequest
  property_count: 2
  slug: mcp-telegram-com-post-oauth-register-request
- name: PostOauthRegisterResponse
  property_count: 2
  slug: mcp-telegram-com-post-oauth-register-response
- name: PostOauthTokenRequest
  property_count: 5
  slug: mcp-telegram-com-post-oauth-token-request
- name: PostOauthTokenResponse
  property_count: 2
  slug: mcp-telegram-com-post-oauth-token-response
jsonld:
- class_count: 4
  name: Mcp Telegram Com Context
  property_count: 10
  slug: mcp-telegram-com-context
layout: provider
modified: '2026-11-18'
name: mcp-telegram-com
nav: Providers
network: true
overview: 'mcp-telegram-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Telegram, MCP, Open Source, and Chat Analytics.


  The mcp-telegram-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mcp-telegram-com''s developer surface includes authentication, documentation, getting-started guide, and 10 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: mcp-telegram-com API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: mcp-telegram-com-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 22.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.19
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 32.6
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 23.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcp-telegram-com/mcp-telegram-com-2026-12-08T230523.png
security:
- kind: authentication
  name: mcp-telegram-com Authentication
  slug: mcp-telegram-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mcp-telegram-com Domain Security
  slug: mcp-telegram-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mcp-telegram-com
tags:
- Telegram
- MCP
- Open Source
- Chat Analytics
website: https://mcp-telegram.com/
---
