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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Provides large language model capabilities via API as described on the company site.
  name: Baichuan AI API
  slug: baichuan-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/baichuan-ai/hosts/baichuan-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baichuan-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/baichuan-ai/security/baichuan-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baichuan-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baichuan-ai.com
coverage:
  checked: '2026-12-10'
  detail: Company site returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.baichuan-ai.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: 百川智能（Baichuan AI）是一家专注于大语言模型技术的中国公司，致力于通过先进的语言人工智能突破，为大众提供轻松、普惠的世界知识和专业服务。公司以构建中国最优秀的大模型底座为使命，提供大模型API、AI聊天机器人、内容创作和知识增强等能力，服务于企业和开发者生态。
layout: provider
modified: '2026-12-10'
name: 百川智能
nav: Providers
network: true
overview: 百川智能 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, China, and Cloud.
random_paper: 10
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 百川智能 Domain Security
  slug: baichuan-ai-domain-security
  summary_line: TLSv1.2 · HSTS
slug: baichuan-ai
tags:
- Company
- Artificial Intelligence
- LLM
- China
- Cloud
website: https://baichuan-ai.com
---
