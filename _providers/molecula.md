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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.circuit.ai
  baseurl_source: declared
  description: Molecula API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Molecula API
  slug: molecula-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/molecula/rules/molecula-rules.yml
  title: ''
  type: Spectral
  url: rules/molecula-rules.yml
- group: design
  href: https://artifacts.apis.io/molecula/json-ld/molecula-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/molecula-context.jsonld
- group: design
  href: https://artifacts.apis.io/molecula/vocabulary/molecula-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/molecula-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/molecula/data-model/molecula-data-model.yml
  title: ''
  type: DataModel
  url: data-model/molecula-data-model.yml
- group: operate
  href: https://artifacts.apis.io/molecula/changelog/molecula-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/molecula-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.circuit.ai/security
- group: auth
  href: https://artifacts.apis.io/molecula/authentication/molecula-authentication.yml
  title: ''
  type: Authentication
  url: authentication/molecula-authentication.yml
- group: design
  href: https://artifacts.apis.io/molecula/conformance/molecula-conformance.yml
  title: ''
  type: Conformance
  url: conformance/molecula-conformance.yml
- group: agent
  href: https://artifacts.apis.io/molecula/llms/molecula-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/molecula-llms.txt
- group: other
  href: https://artifacts.apis.io/molecula/a2a/molecula-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/molecula-a2a.yml
- group: agent
  href: https://artifacts.apis.io/molecula/well-known/molecula-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/molecula-well-known.yml
- group: other
  href: https://artifacts.apis.io/molecula/hosts/molecula-hosts.yml
  title: ''
  type: Hosts
  url: hosts/molecula-hosts.yml
- group: other
  href: https://artifacts.apis.io/molecula/vendors/molecula-vendors.yml
  title: ''
  type: Vendors
  url: vendors/molecula-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.circuit.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.circuit.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.circuit.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.circuit.ai/news
- group: start
  title: ''
  type: Login
  url: https://app.circuit.ai/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.circuit.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.circuit.ai/get-started/quickstart-admin
- group: docs
  title: ''
  type: Documentation
  url: https://docs.circuit.ai/
- group: auth
  href: https://artifacts.apis.io/molecula/security/molecula-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/molecula-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/molecula/security/molecula-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/molecula-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.circuit.ai
created: '2026-12-16'
description: Circuit (formerly Molecula) provides an AI‑driven knowledge network for industrial enterprises and service teams. The platform captures expert technical knowledge and embeds it into secure workflows, enabling repeatable, governed execution for manufacturing, field service, and sales. It offers use‑cases such as RFP/RFQ automation, guided product configuration, and technician enablement, helping companies reduce reliance on fragmented PDFs and scarce experts.
json_schemas:
- name: GetChatBotAgentResponse
  property_count: 3
  slug: molecula-get-chat-bot-agent-response
- name: GetChatBotConfigResponse
  property_count: 3
  slug: molecula-get-chat-bot-config-response
- name: GetChatBotHistoryResponse
  property_count: 1
  slug: molecula-get-chat-bot-history-response
- name: PostChatBotRequest
  property_count: 1
  slug: molecula-post-chat-bot-request
- name: PostChatBotResponse
  property_count: 2
  slug: molecula-post-chat-bot-response
jsonld:
- class_count: 5
  name: Molecula Context
  property_count: 9
  slug: molecula-context
layout: provider
modified: '2026-12-16'
name: Molecula
nav: Providers
network: true
overview: 'Molecula is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Molecula catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Molecula''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Molecula API Rules
  rule_count: 50
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 1
  slug: molecula-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 33.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 27.2
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Molecula Authentication
  slug: molecula-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Molecula Domain Security
  slug: molecula-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Molecula Trust Center
  slug: molecula-trust-center
  summary_line: SOC 2
slug: molecula
tags:
- Company
website: https://www.circuit.ai
---
