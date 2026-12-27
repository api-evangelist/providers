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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rehabforjapan/llms/rehabforjapan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rehabforjapan-llms.txt
- group: agent
  href: https://artifacts.apis.io/rehabforjapan/well-known/rehabforjapan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rehabforjapan-well-known.yml
- group: other
  href: https://artifacts.apis.io/rehabforjapan/hosts/rehabforjapan-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rehabforjapan-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rehabforjapan.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://rehabforjapan.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rehabforjapan
- group: auth
  href: https://artifacts.apis.io/rehabforjapan/security/rehabforjapan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rehabforjapan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rehabforjapan.com
coverage:
  checked: '2026-12-24'
  detail: Probing typical OpenAPI URLs on api.rehabforjapan.com returned no files (HTTP 000) and no documentation host was identified.
  evidence:
  - status: '000'
    url: https://api.rehabforjapan.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: 株式会社Rehab for JAPANは、「介護に関わるすべての人に夢と感動を。」をビジョンとし、より多くの高齢者が健康的に長生きすることで幸せに長く暮らせる世界に向けて、「エビデンスに基づいた科学的介護」の実現を目指すスタートアップ企業です。提供するサービスは、介護現場のデータ分析、リハビリテーション支援ツール、そして介護スタッフ向けの教育プラットフォームです。これにより、利用者のQOL向上と介護業界の効率化を実現します。
image: https://rehabforjapan.com/static/img/common/ogp.png
layout: provider
modified: '2026-12-20'
name: 株式会社Rehab for JAPAN
nav: Providers
network: true
overview: 株式会社Rehab for JAPAN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Rehabilitation, Data Analytics, and Education.
random_paper: 3
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 12.1
      score: 8.4
      weight: 0.15
    base: 8.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 株式会社Rehab for JAPAN Domain Security
  slug: rehabforjapan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rehabforjapan
tags:
- Company
- Healthcare
- Rehabilitation
- Data Analytics
- Education
website: https://rehabforjapan.com
---
