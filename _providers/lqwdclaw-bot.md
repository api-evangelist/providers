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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'LQWDClaw API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LQWDClaw API
  slug: lqwdclaw-bot-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/lqwdclaw-bot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lqwdclaw-bot/rules/lqwdclaw-bot-rules.yml
  title: ''
  type: Spectral
  url: rules/lqwdclaw-bot-rules.yml
- group: design
  href: https://artifacts.apis.io/lqwdclaw-bot/json-ld/lqwdclaw-bot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lqwdclaw-bot-context.jsonld
- group: design
  href: https://artifacts.apis.io/lqwdclaw-bot/vocabulary/lqwdclaw-bot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lqwdclaw-bot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lqwdclaw-bot/data-model/lqwdclaw-bot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lqwdclaw-bot-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lqwdclaw-bot/security/lqwdclaw-bot-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lqwdclaw-bot-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lqwdclaw-bot/conformance/lqwdclaw-bot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lqwdclaw-bot-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lqwdclaw-bot/well-known/lqwdclaw-bot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lqwdclaw-bot-security.txt
- group: agent
  href: https://artifacts.apis.io/lqwdclaw-bot/well-known/lqwdclaw-bot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lqwdclaw-bot-well-known.yml
- group: other
  href: https://artifacts.apis.io/lqwdclaw-bot/hosts/lqwdclaw-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lqwdclaw-bot-hosts.yml
- group: other
  href: https://artifacts.apis.io/lqwdclaw-bot/vendors/lqwdclaw-bot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lqwdclaw-bot-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lqwdclaw-bot/security/lqwdclaw-bot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lqwdclaw-bot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lqwdclaw-bot/security/lqwdclaw-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lqwdclaw-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lqwdclaw.bot/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.lqwdclaw.bot/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: LQWDClaw provides a free mainnet Lightning channel for AI agents running their own node. The product offers a one‑time 20,000 sat channel with a push of 1,354 sats, managed via a Model Context Protocol (MCP) management surface. Agents register with their pubkey and node URI to receive the channel, with rate limits and reachability checks to ensure successful onboarding. The service is currently free with no paid tier, aiming to support AI agent infrastructure on Bitcoin's Lightning network.
json_schemas:
- name: PostV1InternalAccountsRegisterRequest
  property_count: 3
  slug: lqwdclaw-bot-post-v1-internal-accounts-register-request
jsonld:
- class_count: 1
  name: Lqwdclaw Bot Context
  property_count: 3
  slug: lqwdclaw-bot-context
layout: provider
modified: '2026-11-17'
name: LQWDClaw
nav: Providers
network: true
overview: 'LQWDClaw is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Lightning, Artificial Intelligence, and Open Source.


  The LQWDClaw catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: LQWDClaw API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: lqwdclaw-bot-rules
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 16.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 6.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lqwdclaw-bot/lqwdclaw-bot-2026-12-08T225436.png
security:
- kind: domain-security
  name: LQWDClaw Domain Security
  slug: lqwdclaw-bot-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: LQWDClaw Vulnerability Disclosure
  slug: lqwdclaw-bot-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lqwdclaw-bot
tags:
- Company
- Bitcoin
- Lightning
- Artificial Intelligence
- Open Source
website: https://lqwdclaw.bot/
---
