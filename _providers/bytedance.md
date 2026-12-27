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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bytedance.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.bytedance.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bytedance
- group: auth
  href: https://artifacts.apis.io/bytedance/security/bytedance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bytedance-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bytedance/lynx-miniapp-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bytedance/deer-flow
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bytedance/agentkit-samples
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bytedance/flowgram.ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bytedance/comfyui-lumi-batcher
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bytedance/vArmor
created: '2026-07-17'
description: ByteDance is a global technology company founded in 2012 and headquartered in Beijing, operating across roughly 120 cities with more than 150,000 employees. It builds content, creativity, and productivity platforms powered by machine learning, including TikTok and Douyin (short-form video), Toutiao (news aggregation), CapCut (video editing), Lark/Feishu (enterprise collaboration), Pico (virtual reality), and the Volcano Engine cloud and AI platform. ByteDance maintains an active open source presence on GitHub with 400+ public repositories spanning AI agent frameworks, infrastructure, and media tooling. It was surfaced in the API Evangelist network as a portfolio company of altimeter-capital, coatue, ggv-capital, HSG, idg-capital, softbank-vision-fund, and tiger-global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bytedance.png
layout: provider
modified: '2026-10-06'
name: ByteDance
nav: Providers
network: true
overview: 'ByteDance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Internet, Social Media, Video, and Artificial Intelligence.


  ByteDance''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.36
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bytedance/bytedance-2026-07-25T204143.png
security:
- kind: domain-security
  name: ByteDance Domain Security
  slug: bytedance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bytedance
tags:
- Company
- Consumer Internet
- Social Media
- Video
- Artificial Intelligence
- Content Platforms
- Cloud
- Open Source
website: https://www.bytedance.com
---
