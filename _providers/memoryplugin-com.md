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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: MemoryPlugin Agentic Access
  operation_count: 9
  slug: memoryplugin-com-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- baseURL: https://www.memoryplugin.com
  baseurl_source: declared
  description: The Buckets API from MemoryPlugin — 1 operation(s) for buckets.
  name: MemoryPlugin Buckets API
  slug: memoryplugin-com-buckets-api
- baseURL: https://www.memoryplugin.com
  baseurl_source: declared
  description: The Chat History API from MemoryPlugin — 1 operation(s) for chat history.
  name: MemoryPlugin Chat History API
  slug: memoryplugin-com-chat-history-api
- baseURL: https://www.memoryplugin.com
  baseurl_source: declared
  description: The Memories API from MemoryPlugin — 2 operation(s) for memories.
  name: MemoryPlugin Memories API
  slug: memoryplugin-com-memories-api
- baseURL: https://www.memoryplugin.com
  baseurl_source: declared
  description: The Memory API from MemoryPlugin — 3 operation(s) for memory.
  name: MemoryPlugin Memory API
  slug: memoryplugin-com-memory-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/memoryplugin-com/capabilities/memoryplugin-com-capability-edges.yml
  title: MemoryPlugin Business Capability Map
  type: CapabilityMap
  url: capabilities/memoryplugin-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/memoryplugin-com/agentic-access/memoryplugin-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/memoryplugin-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/memoryplugin-com/rules/memoryplugin-com-rules.yml
  title: ''
  type: Spectral
  url: rules/memoryplugin-com-rules.yml
- group: design
  href: https://artifacts.apis.io/memoryplugin-com/json-ld/memoryplugin-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/memoryplugin-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/memoryplugin-com/vocabulary/memoryplugin-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/memoryplugin-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/memoryplugin-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/memoryplugin-com/data-model/memoryplugin-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memoryplugin-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/memoryplugin-com/changelog/memoryplugin-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/memoryplugin-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/memoryplugin-com/errors/memoryplugin-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/memoryplugin-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/memoryplugin-com/conformance/memoryplugin-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memoryplugin-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memoryplugin-com/llms/memoryplugin-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memoryplugin-com-llms.txt
- group: other
  href: https://artifacts.apis.io/memoryplugin-com/a2a/memoryplugin-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/memoryplugin-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/memoryplugin-com/well-known/memoryplugin-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memoryplugin-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/memoryplugin-com/hosts/memoryplugin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memoryplugin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/memoryplugin-com/vendors/memoryplugin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memoryplugin-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.memoryplugin.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.memoryplugin.com/tos
- group: operate
  title: ''
  type: Support
  url: https://help.memoryplugin.com
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.memoryplugin.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.memoryplugin.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.memoryplugin.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.memoryplugin.com
- group: auth
  href: https://artifacts.apis.io/memoryplugin-com/authentication/memoryplugin-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/memoryplugin-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/memoryplugin-com/security/memoryplugin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memoryplugin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memoryplugin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.memoryplugin.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.memoryplugin.com/api-reference/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://www.memoryplugin.com/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://help.memoryplugin.com/getting-started/introduction
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://help.memoryplugin.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://help.memoryplugin.com/.well-known/skills/index.json
created: '2026-11-18'
description: MemoryPlugin provides a unified memory layer for AI tools, enabling persistent context across ChatGPT, Claude, Gemini and over 21 other AI platforms. Users can store and retrieve conversation history, ensuring continuity without re‑prompting. The service offers a free 7‑day trial, subscription plans, and integrates via plugins for popular chat interfaces. With thousands of users worldwide, MemoryPlugin aims to simplify AI interactions by maintaining a single memory that follows the user across tools.
image: https://www.memoryplugin.com/opengraph-image.png
json_schemas:
- name: Bucket
  property_count: 4
  slug: memoryplugin-com-bucket
- name: ChatHistoryInjectRequest
  property_count: 3
  slug: memoryplugin-com-chat-history-inject-request
- name: ChatHistoryInjectResponse
  property_count: 8
  slug: memoryplugin-com-chat-history-inject-response
- name: MemoryInput
  property_count: 3
  slug: memoryplugin-com-memory-input
- name: SingleMemoryUpdate
  property_count: 4
  slug: memoryplugin-com-single-memory-update
- name: SingleUpdateResponse
  property_count: 2
  slug: memoryplugin-com-single-update-response
jsonld:
- class_count: 13
  name: Memoryplugin Com Context
  property_count: 36
  slug: memoryplugin-com-context
layout: provider
modified: '2026-11-18'
name: MemoryPlugin
nav: Providers
network: true
overview: 'MemoryPlugin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Buckets API, Chat History API, Memories API, and 1 more. Tagged areas include Artificial Intelligence, Memory, Integration, Software-as-a-Service, and Productivity.


  The MemoryPlugin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MemoryPlugin''s developer surface includes changelog, support, engineering blog, authentication, documentation, API reference, pricing, and 24 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: MemoryPlugin API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: memoryplugin-com-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.13
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/memoryplugin-com/memoryplugin-com-2026-12-08T230722.png
security:
- kind: authentication
  name: MemoryPlugin Authentication
  slug: memoryplugin-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MemoryPlugin Domain Security
  slug: memoryplugin-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: memoryplugin-com-create-bucket-add-memory-get-memories
  slug: memoryplugin-com-create-bucket-add-memory-get-memories
  url: https://artifacts.apis.io/memoryplugin-com/skills/memoryplugin-com-create-bucket-add-memory-get-memories.md
slug: memoryplugin-com
tags:
- Artificial Intelligence
- Memory
- Integration
- Software-as-a-Service
- Productivity
website: https://memoryplugin.com/
---
