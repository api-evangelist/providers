---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: 株式会社キャリースルー Agentic Access
  operation_count: 7
  slug: post-mesh-com-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://post-mesh.com/api/v1
  baseurl_source: declared
  description: 投稿の指標と取得状況
  name: 株式会社キャリースルー Analytics API
  slug: post-mesh-com-analytics-api
- baseURL: https://post-mesh.com/api/v1
  baseurl_source: declared
  description: SNS アカウント連携の管理
  name: 株式会社キャリースルー Connections API
  slug: post-mesh-com-connections-api
- baseURL: https://post-mesh.com/api/v1
  baseurl_source: declared
  description: メディアファイル（動画・画像）のアップロード
  name: 株式会社キャリースルー Media API
  slug: post-mesh-com-media-api
- baseURL: https://post-mesh.com/api/v1
  baseurl_source: declared
  description: 投稿の作成・管理
  name: 株式会社キャリースルー Posts API
  slug: post-mesh-com-posts-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/post-mesh-com/capabilities/post-mesh-com-capability-edges.yml
  title: 株式会社キャリースルー Business Capability Map
  type: CapabilityMap
  url: capabilities/post-mesh-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/post-mesh-com/agentic-access/post-mesh-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/post-mesh-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/post-mesh-com/plans/post-mesh-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/post-mesh-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/post-mesh-com/rules/post-mesh-com-rules.yml
  title: ''
  type: Spectral
  url: rules/post-mesh-com-rules.yml
- group: design
  href: https://artifacts.apis.io/post-mesh-com/json-ld/post-mesh-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/post-mesh-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/post-mesh-com/vocabulary/post-mesh-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/post-mesh-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/post-mesh-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/post-mesh-com/data-model/post-mesh-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/post-mesh-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/post-mesh-com/errors/post-mesh-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/post-mesh-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/post-mesh-com/conformance/post-mesh-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/post-mesh-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/post-mesh-com/llms/post-mesh-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/post-mesh-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/post-mesh-com/well-known/post-mesh-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/post-mesh-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/post-mesh-com/hosts/post-mesh-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/post-mesh-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://post-mesh.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://post-mesh.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://post-mesh.com/pricing
- group: start
  title: ''
  type: Login
  url: https://post-mesh.com/signin
- group: docs
  title: ''
  type: APIReference
  url: https://post-mesh.com/developers
- group: auth
  href: https://artifacts.apis.io/post-mesh-com/authentication/post-mesh-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/post-mesh-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/post-mesh-com/security/post-mesh-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/post-mesh-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://post-mesh.com/
created: '2026-11-21'
description: 株式会社キャリースルー（Carry Through株式会社）は、日本のクリエイター向けに設計されたAIエージェント対応のSNS一括投稿・予約ツール「ポストメッシュ」を提供しています。YouTube、TikTok、Instagram、X（旧Twitter）、Threads、Facebookなど複数のプラットフォームへテキスト・画像・動画を同時に投稿・予約でき、AIエージェント（Claude Code、ChatGPT等）からの自動投稿にも対応しています。無料トライアルや複数プランを用意し、個人クリエイターから企業まで幅広く利用されています。
json_schemas:
- name: Connection
  property_count: 5
  slug: post-mesh-com-connection
- name: CreateMediaUploadUrlRequest
  property_count: 3
  slug: post-mesh-com-create-media-upload-url-request
- name: CreatePostRequest
  property_count: 0
  slug: post-mesh-com-create-post-request
- name: MediaUpload
  property_count: 3
  slug: post-mesh-com-media-upload
- name: PostDetail
  property_count: 9
  slug: post-mesh-com-post-detail
- name: PostSummary
  property_count: 6
  slug: post-mesh-com-post-summary
jsonld:
- class_count: 19
  name: Post Mesh Com Context
  property_count: 45
  slug: post-mesh-com-context
layout: provider
modified: '2026-11-21'
name: 株式会社キャリースルー
nav: Providers
network: true
overview: '株式会社キャリースルー publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Analytics API, Connections API, Media API, and 1 more. Tagged areas include SNS and Artificial Intelligence.


  The 株式会社キャリースルー catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  株式会社キャリースルー''s developer surface includes pricing, API reference, authentication, and 18 more developer resources.'
plans:
- name: 株式会社キャリースルー Plans Pricing
  plan_count: 2
  slug: post-mesh-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: 株式会社キャリースルー API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 3
  slug: post-mesh-com-rules
score:
  band: developing
  composite: 41.6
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
    base: 41.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.62
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 24.9
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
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
security:
- kind: authentication
  name: 株式会社キャリースルー Authentication
  slug: post-mesh-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: 株式会社キャリースルー Domain Security
  slug: post-mesh-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: post-mesh-com-main
  slug: post-mesh-com-main
  url: https://artifacts.apis.io/post-mesh-com/skills/post-mesh-com-main.md
slug: post-mesh-com
tags:
- SNS
- Artificial Intelligence
website: https://post-mesh.com/
---
