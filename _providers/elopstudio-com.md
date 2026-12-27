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
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI 모델의 변경을 한 피드로 받는다. 벤터 릴리스 노트, Hugging Face 업로드, OpenRouter 카탈로그, GitHub 를 정규화하고 같은 모델의 중복을 합쳤다.
  name: AI Wave API
  slug: ai-wave-api
- baseURL: https://aiwave.elopstudio.com
  baseurl_source: declared
  description: AI 모델의 변경을 한 피드로 받는다. 벤더 릴리스 노트, Hugging Face 업로드, OpenRouter 카탈로그, GitHub 를 정규화하고 같은 모델의 중복을 합쳤다. 가격과 컨텍스트 자체는 OpenRouter 공개 카탈로그에서 오므로, 그것만 필요하다면 원본을 직접 부르는 편이 낫다.
  name: AI Wave API API
  slug: ai-wave-api-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/elopstudio-com/rules/elopstudio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/elopstudio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/elopstudio-com/json-ld/elopstudio-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elopstudio-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/elopstudio-com/vocabulary/elopstudio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elopstudio-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/elopstudio-com/conformance/elopstudio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elopstudio-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/elopstudio-com/data-model/elopstudio-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elopstudio-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/elopstudio-com/errors/elopstudio-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elopstudio-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/elopstudio-com/llms/elopstudio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elopstudio-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/elopstudio-com/well-known/elopstudio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elopstudio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/elopstudio-com/hosts/elopstudio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elopstudio-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elopstudio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elopstudio.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elopstudio
- group: auth
  href: https://artifacts.apis.io/elopstudio-com/security/elopstudio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elopstudio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elopstudio.com/
created: '2026-11-06'
description: ELOP Studio is a professional digital product studio based in South Korea, offering app development, web development, and outsourced software development services. They specialize in Flutter, Nuxt, Vue, and TypeScript projects, providing end‑to‑end solutions from idea to finished product. Their team focuses on turning ideas into functional, market‑ready applications for both domestic and international clients.
image: https://elopstudio.com/og-image.png
json_schemas:
- name: ChangeEvent
  property_count: 13
  slug: elopstudio-com-change-event
- name: Model
  property_count: 11
  slug: elopstudio-com-model
jsonld:
- class_count: 3
  name: Elopstudio Com Context
  property_count: 24
  slug: elopstudio-com-context
layout: provider
modified: '2026-11-06'
name: ELOP Studio
nav: Providers
network: true
overview: 'ELOP Studio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including AI Wave API API, and 1 more. Tagged areas include Studio, App Development, Web Development, Flutter, and TypeScript.


  The ELOP Studio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: ELOP Studio API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: elopstudio-com-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.7
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ELOP Studio Domain Security
  slug: elopstudio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elopstudio-com
tags:
- Studio
- App Development
- Web Development
- Flutter
- TypeScript
website: https://elopstudio.com/
---
