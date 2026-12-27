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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 2
  name: Zindex Agentic Access
  operation_count: 34
  slug: zindex-ai-agentic-access
  summary_line: 34 operations · 15 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.zindex.ai
  baseurl_source: declared
  description: One download of every diagram in the workspace with its whole history
  name: Zindex Account API
  slug: zindex-ai-account-api
- baseURL: https://api.zindex.ai
  baseurl_source: declared
  description: API key management
  name: Zindex Auth API
  slug: zindex-ai-auth-api
- baseURL: https://api.zindex.ai
  baseurl_source: declared
  description: Save, read, change, draw and share diagrams; validate and preview without a key
  name: Zindex Diagrams API
  slug: zindex-ai-diagrams-api
- baseURL: https://api.zindex.ai
  baseurl_source: declared
  description: Tell Zindex staff about bugs, docs that disagree with the engine, and requests; see what happened to each
  name: Zindex Feedback API
  slug: zindex-ai-feedback-api
- baseURL: https://api.zindex.ai
  baseurl_source: declared
  description: Published diagrams and share links, readable without a key
  name: Zindex Published diagrams API
  slug: zindex-ai-published-diagrams-api
- baseURL: https://api.zindex.ai
  baseurl_source: declared
  description: Health and status
  name: Zindex System API
  slug: zindex-ai-system-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/zindex-ai/agentic-access/zindex-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zindex-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zindex-ai/plans/zindex-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zindex-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zindex-ai/rules/zindex-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zindex-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zindex-ai/json-ld/zindex-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zindex-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zindex-ai/vocabulary/zindex-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zindex-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zindex-ai/data-model/zindex-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zindex-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/zindex-ai/errors/zindex-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zindex-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zindex-ai/conformance/zindex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zindex-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zindex-ai/llms/zindex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zindex-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/zindex-ai/well-known/zindex-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zindex-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/zindex-ai/well-known/zindex-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zindex-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zindex-ai/hosts/zindex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zindex-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/zindex-ai/vendors/zindex-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zindex-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zindex.ai/terms/
- group: auth
  title: ''
  type: Security
  url: https://zindex.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zindex.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://zindex.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://zindex.ai/login/
- group: docs
  title: ''
  type: Documentation
  url: https://zindex.ai/docs/api/
- group: operate
  title: ''
  type: ChangeLog
  url: https://zindex.ai/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://zindex.ai/docs/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://zindex.ai/docs/reference/schema/
- group: auth
  href: https://artifacts.apis.io/zindex-ai/authentication/zindex-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zindex-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zindex-ai/security/zindex-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zindex-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zindex-ai/security/zindex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zindex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zindex.ai/
created: '2026-11-29'
description: Zindex provides an immutable diagram platform for AI agents, allowing agents to describe diagrams in code which Zindex renders and versions. The service offers storage integration, versioned diagram snapshots, and a simple API to generate and retrieve diagrams, supporting use cases like commerce schemas, workflow visualizations, and AI‑generated documentation. It emphasizes privacy, reproducibility, and easy integration into AI pipelines.
image: https://zindex.ai/share-card.png
json_schemas:
- name: DiagramWrite
  property_count: 10
  slug: zindex-ai-diagram-write
- name: OneVersionLinkPage
  property_count: 9
  slug: zindex-ai-one-version-link-page
- name: Operation
  property_count: 2
  slug: zindex-ai-operation
- name: PublishedPage
  property_count: 13
  slug: zindex-ai-published-page
- name: SceneDocument
  property_count: 10
  slug: zindex-ai-scene-document
- name: ShareLink
  property_count: 15
  slug: zindex-ai-share-link
jsonld:
- class_count: 18
  name: Zindex Ai Context
  property_count: 117
  slug: zindex-ai-context
layout: provider
modified: '2026-11-29'
name: Zindex
nav: Providers
network: true
overview: 'Zindex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Auth API, Diagrams API, and 3 more. Tagged areas include Artificial Intelligence, Diagramming, Immutable, Platform, and Storage.


  The Zindex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zindex''s developer surface includes pricing, documentation, changelog, getting-started guide, API reference, authentication, and 20 more developer resources.'
plans:
- name: Zindex Plans Pricing
  plan_count: 3
  slug: zindex-ai-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Zindex API Rules
  rule_count: 68
  severity_counts:
    error: 50
    hint: 0
    info: 6
    warn: 12
  slug: zindex-ai-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.78
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Zindex Authentication
  slug: zindex-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Zindex Domain Security
  slug: zindex-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Zindex Vulnerability Disclosure
  slug: zindex-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zindex-ai
tags:
- Artificial Intelligence
- Diagramming
- Immutable
- Platform
- Storage
website: https://zindex.ai/
---
