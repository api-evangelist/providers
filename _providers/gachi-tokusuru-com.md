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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API providing public data on housing, safety, hazards, and child-rearing environment in Japan.
  name: Gachi Data API
  slug: gachi-data-api
- description: 'ガチ得 API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: ガチ得 API
  slug: gachi-tokusuru-com-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/gachi-tokusuru-com/rules/gachi-tokusuru-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gachi-tokusuru-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gachi-tokusuru-com/json-ld/gachi-tokusuru-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gachi-tokusuru-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gachi-tokusuru-com/vocabulary/gachi-tokusuru-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gachi-tokusuru-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gachi-tokusuru-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gachi-tokusuru-com/data-model/gachi-tokusuru-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gachi-tokusuru-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gachi-tokusuru-com/errors/gachi-tokusuru-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gachi-tokusuru-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gachi-tokusuru-com/conformance/gachi-tokusuru-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gachi-tokusuru-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gachi-tokusuru-com/llms/gachi-tokusuru-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gachi-tokusuru-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gachi-tokusuru-com/well-known/gachi-tokusuru-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gachi-tokusuru-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gachi-tokusuru-com/hosts/gachi-tokusuru-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gachi-tokusuru-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gachi-tokusuru-com/vendors/gachi-tokusuru-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gachi-tokusuru-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.gachi-tokusuru.com/docs
- group: auth
  href: https://artifacts.apis.io/gachi-tokusuru-com/security/gachi-tokusuru-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gachi-tokusuru-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gachi-tokusuru.com/
- group: company
  title: ''
  type: Blog
  url: https://gachi-tokusuru.com/posts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gachi-tokusuru.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gachi-tokusuru.com/terms
coverage:
  checked: '2026-11-09'
  detail: Documentation page is HTML rendered via JavaScript with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://api.gachi-tokusuru.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: ガチ得は、国交省・厚労省などの公的データだけを用いて、住宅地の地価、治安、ハザード、子育て環境などをデータで比較し、街と暮らしを公平に評価する無料情報サイトです。40代エンジニアの節約パパが、引っ越し目線でデータを図解し、通勤時間や住宅価格のコスパ、子育て支援など実用的な指標を提供します。広告やアフィリエイトに左右されず、一次データのみに基づく信頼できる情報を毎日発信しています。
image: https://www.gachi-tokusuru.com/img/logo.png
json_schemas:
- name: GetV1LinesOdptRailwayTokyometroFukutoshinStatusResponse
  property_count: 6
  slug: gachi-tokusuru-com-get-v1-lines-odpt-railway-tokyometro-fukutoshin-status-response
- name: PostMcpRequest
  property_count: 7
  slug: gachi-tokusuru-com-post-mcp-request
- name: PostMcpResponse
  property_count: 1
  slug: gachi-tokusuru-com-post-mcp-response
jsonld:
- class_count: 3
  name: Gachi Tokusuru Com Context
  property_count: 14
  slug: gachi-tokusuru-com-context
layout: provider
modified: '2026-11-09'
name: ガチ得
nav: Providers
network: true
overview: 'ガチ得 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Real Estate, Public Data, and Japan.


  The ガチ得 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ガチ得''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: ガチ得 API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 3
  slug: gachi-tokusuru-com-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    base: 20.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.39
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 17.9
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gachi-tokusuru-com/gachi-tokusuru-com-2026-12-08T211233.png
security:
- kind: domain-security
  name: ガチ得 Domain Security
  slug: gachi-tokusuru-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: gachi-tokusuru-com
tags:
- Data
- Real Estate
- Public Data
- Japan
website: https://gachi-tokusuru.com/
---
