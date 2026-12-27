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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: Tellers Agentic Access
  operation_count: 78
  slug: tellers-ai-agentic-access
  summary_line: 78 operations · 42 acting
api_count: 1
apis:
- baseURL: https://api.tellers.ai
  baseurl_source: declared
  description: The accepts-api-key API from Tellers — 70 operation(s) for accepts-api-key.
  name: Tellers Accepts API Key API
  slug: tellers-ai-accepts-api-key-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/tellers-ai/agentic-access/tellers-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tellers-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tellers-ai/rules/tellers-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tellers-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tellers-ai/json-ld/tellers-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tellers-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/tellers-ai/vocabulary/tellers-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tellers-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tellers-ai/data-model/tellers-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tellers-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/tellers-ai/cli/tellers-ai-cli.yml
  title: ''
  type: CLI
  url: cli/tellers-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/tellers-ai/errors/tellers-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tellers-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tellers-ai/conformance/tellers-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tellers-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tellers-ai/well-known/tellers-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tellers-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tellers-ai/hosts/tellers-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tellers-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tellers-ai/vendors/tellers-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tellers-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tellers.ai/terms-of-sale
- group: operate
  title: ''
  type: Support
  url: https://tellers.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tellers.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tellers.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tellers.ai/use-cases/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://tellers.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://tellers.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://tellers.ai/docs/dev/api
- group: auth
  href: https://artifacts.apis.io/tellers-ai/security/tellers-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tellers-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tellers.ai/
created: '2026-11-26'
description: Tellers provides an AI-powered video editing platform that automates the creation of first cuts, refines edits through natural language prompts, and exports finished videos or editable timelines. Designed for creators, marketers, and enterprises, the service leverages advanced machine learning models to streamline multimedia production, offering a free-to-try tier and scalable pricing for higher volume usage. The platform integrates with popular video tools and supports multi-language interfaces, positioning itself as a versatile solution in the AI video editing market.
image: https://tellers.ai/images/tellers_ai_social_preview.webp
json_schemas:
- name: AgentMessageRequest
  property_count: 16
  slug: tellers-ai-agent-message-request
- name: ApiTokenSpend
  property_count: 15
  slug: tellers-ai-api-token-spend
- name: ApiUser
  property_count: 16
  slug: tellers-ai-api-user
- name: ChatHistoryResponse
  property_count: 14
  slug: tellers-ai-chat-history-response
- name: ChatMessageUserResponse
  property_count: 15
  slug: tellers-ai-chat-message-user-response
- name: GenerateVideoRequest
  property_count: 8
  slug: tellers-ai-generate-video-request
jsonld:
- class_count: 120
  name: Tellers Ai Context
  property_count: 400
  slug: tellers-ai-context
layout: provider
modified: '2026-11-26'
name: Tellers
nav: Providers
network: true
overview: 'Tellers publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Accepts API Key API. Tagged areas include Video Editing, AI Generation, Creators, Studio, and Media Production.


  The Tellers catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tellers'' developer surface includes CLI, support, pricing, changelog, engineering blog, API reference, and 15 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Tellers API Rules
  rule_count: 40
  severity_counts:
    error: 25
    hint: 0
    info: 2
    warn: 13
  slug: tellers-ai-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 37.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.2
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: domain-security
  name: Tellers Domain Security
  slug: tellers-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tellers-ai
tags:
- Video Editing
- AI Generation
- Creators
- Studio
- Media Production
website: https://tellers.ai/
---
