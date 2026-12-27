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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: leafchat Agentic Access
  operation_count: 20
  slug: leafchat-app-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.leafchat.app/api/v1
  baseurl_source: declared
  description: 文書と版
  name: leafchat Documents API
  slug: leafchat-app-documents-api
- baseURL: https://api.leafchat.app/api/v1
  baseurl_source: declared
  description: ナレッジの変更の提案。人がダッシュボードで差分を見て公開・破棄する（API からは公開できない）
  name: leafchat Drafts API
  slug: leafchat-app-drafts-api
- baseURL: https://api.leafchat.app/api/v1
  baseurl_source: declared
  description: サイト別の出し分けの単位
  name: leafchat Folders API
  slug: leafchat-app-folders-api
- baseURL: https://api.leafchat.app/api/v1
  baseurl_source: declared
  description: ナレッジの持ち主の単位
  name: leafchat Sources API
  slug: leafchat-app-sources-api
- baseURL: https://api.leafchat.app/api/v1
  baseurl_source: declared
  description: 同期のソースに、置き場所の一式を送ってそろえる。files で送ると、パスの最初の階層がフォルダ、最後がファイル名になる（2 階層まで）。テキスト（md・txt・json）は本文ごと、それ以外（html・csv・pdf・docx・xlsx・pptx）は一覧（SHA-256・大きさ・形式）だけを送り、計画の uploads_required に出たファイルを PUT …/uploads/{sha25
  name: leafchat Sync API
  slug: leafchat-app-sync-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/leafchat-app/agentic-access/leafchat-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leafchat-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/leafchat-app/rules/leafchat-app-rules.yml
  title: ''
  type: Spectral
  url: rules/leafchat-app-rules.yml
- group: design
  href: https://artifacts.apis.io/leafchat-app/json-ld/leafchat-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leafchat-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/leafchat-app/vocabulary/leafchat-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leafchat-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leafchat-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leafchat-app/data-model/leafchat-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leafchat-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/leafchat-app/errors/leafchat-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leafchat-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leafchat-app/conformance/leafchat-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leafchat-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leafchat-app/llms/leafchat-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leafchat-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/leafchat-app/well-known/leafchat-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leafchat-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/leafchat-app/hosts/leafchat-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leafchat-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/leafchat-app/vendors/leafchat-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leafchat-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leafchat-app/authentication/leafchat-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leafchat-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leafchat-app/security/leafchat-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leafchat-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leafchat.app/
- group: docs
  title: ''
  type: APIReference
  url: https://api.leafchat.app/api/v1/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leafchat.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leafchat.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://leafchat.app/sign-up
created: '2026-11-15'
description: Leafchat provides AI‑powered support chat that integrates with Claude, ChatGPT and other models. It lets businesses embed a chat widget, manage knowledge bases, and automate answer drafting. The service offers self‑service plans with no monthly fee, and paid plans covering AI usage costs. Documentation, API reference, terms and privacy policies are publicly available.
image: https://leafchat.app/opengraph-image
json_schemas:
- name: CreateDocument
  property_count: 6
  slug: leafchat-app-create-document
- name: Document
  property_count: 12
  slug: leafchat-app-document
- name: Draft
  property_count: 22
  slug: leafchat-app-draft
- name: PatchDocument
  property_count: 7
  slug: leafchat-app-patch-document
- name: SyncRequest
  property_count: 6
  slug: leafchat-app-sync-request
- name: SyncResponse
  property_count: 8
  slug: leafchat-app-sync-response
jsonld:
- class_count: 25
  name: Leafchat App Context
  property_count: 71
  slug: leafchat-app-context
layout: provider
modified: '2026-11-15'
name: leafchat
nav: Providers
network: true
overview: 'leafchat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Documents API, Drafts API, Folders API, and 2 more. Tagged areas include Artificial Intelligence, Chatbots, Customer Service, Automation, and Software-as-a-Service.


  The leafchat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  leafchat''s developer surface includes authentication, API reference, signup flow, and 16 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: leafchat API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 6
    warn: 5
  slug: leafchat-app-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 5.96
      facet: upsert
      mean: 7.06
      score: 66.7
      weight: 0.1
    base: 40.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.15
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 82.8
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 66.7
screenshot: https://apis.io/screenshots/leafchat-app/leafchat-app-2026-12-08T224147.png
security:
- kind: authentication
  name: leafchat Authentication
  slug: leafchat-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: leafchat Domain Security
  slug: leafchat-app-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: leafchat-app-create-and-retrieve-document
  slug: leafchat-app-create-and-retrieve-document
  url: https://artifacts.apis.io/leafchat-app/skills/leafchat-app-create-and-retrieve-document.md
- name: leafchat-app-draft-workflow
  slug: leafchat-app-draft-workflow
  url: https://artifacts.apis.io/leafchat-app/skills/leafchat-app-draft-workflow.md
- name: leafchat-app-sync-knowledge-source
  slug: leafchat-app-sync-knowledge-source
  url: https://artifacts.apis.io/leafchat-app/skills/leafchat-app-sync-knowledge-source.md
slug: leafchat-app
tags:
- Artificial Intelligence
- Chatbots
- Customer Service
- Automation
- Software-as-a-Service
website: https://leafchat.app/
---
