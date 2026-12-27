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
    pagination_ratio: paginated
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GoldHold is a persistent semantic memory system for AI agents.
  name: GoldHold Memory API
  slug: goldhold-memory-api
- baseURL: https://checkout.goldhold.ai
  baseurl_source: declared
  description: GoldHold is a persistent semantic memory system for AI agents.
  name: GoldHold Memory API API
  slug: goldhold-memory-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/goldhold-ai/rules/goldhold-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/goldhold-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/goldhold-ai/json-ld/goldhold-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goldhold-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/goldhold-ai/vocabulary/goldhold-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goldhold-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/goldhold-ai/conformance/goldhold-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goldhold-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/goldhold-ai/data-model/goldhold-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goldhold-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/goldhold-ai/changelog/goldhold-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/goldhold-ai-changelog.yml
- group: operate
  href: https://artifacts.apis.io/goldhold-ai/lifecycle/goldhold-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/goldhold-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goldhold-ai/lifecycle/goldhold-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goldhold-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goldhold-ai/errors/goldhold-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goldhold-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/goldhold-ai/llms/goldhold-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goldhold-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/goldhold-ai/hosts/goldhold-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goldhold-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/goldhold-ai/vendors/goldhold-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goldhold-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/goldhold-ai/packages/goldhold-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/goldhold-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/goldhold-ai/packages/goldhold-ai-packages.yml
  title: ''
  type: Packages
  url: packages/goldhold-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goldhold.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://goldhold.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goldhold.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://goldhold.ai/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://goldhold.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://goldhold.ai/blog/why-ai-forgets
- group: auth
  href: https://artifacts.apis.io/goldhold-ai/security/goldhold-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goldhold-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goldhold.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://goldhold.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://goldhold.ai/docs
created: '2026-11-10'
description: GoldHold provides persistent memory for AI agents, enabling shared knowledge across multiple AI systems such as Claude and OpenClaw. The platform stores learned information in a unified memory that any integrated AI can access, ensuring continuity and context retention. It aims to simplify AI development by offering a cloud-based, scalable solution for memory management, enhancing collaboration and efficiency among AI agents.
image: https://goldhold.ai/og-card.png
json_schemas:
- name: MemoryDeleteRequest
  property_count: 3
  slug: goldhold-ai-memory-delete-request
- name: MemorySaveRequest
  property_count: 4
  slug: goldhold-ai-memory-save-request
- name: MemorySearchRequest
  property_count: 4
  slug: goldhold-ai-memory-search-request
- name: MemorySearchResult
  property_count: 4
  slug: goldhold-ai-memory-search-result
- name: MemoryStatsResponse
  property_count: 4
  slug: goldhold-ai-memory-stats-response
- name: RelaySendRequest
  property_count: 4
  slug: goldhold-ai-relay-send-request
jsonld:
- class_count: 11
  name: Goldhold Ai Context
  property_count: 24
  slug: goldhold-ai-context
layout: provider
modified: '2026-11-10'
name: GoldHold
nav: Providers
network: true
overview: 'GoldHold publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Memory API API, and 1 more. Tagged areas include Artificial Intelligence, Memory, Platform, Cloud, and Company.


  The GoldHold catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GoldHold''s developer surface includes changelog, engineering blog, documentation, and 21 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: GoldHold API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: goldhold-ai-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.96
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/goldhold-ai/goldhold-ai-2026-12-08T212805.png
security:
- kind: domain-security
  name: GoldHold Domain Security
  slug: goldhold-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: goldhold-ai
tags:
- Artificial Intelligence
- Memory
- Platform
- Cloud
- Company
website: https://goldhold.ai/
---
