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
- group: other
  href: https://artifacts.apis.io/tencent-com/hosts/tencent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tencent-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/tencent-com/packages/tencent-com-packages.yml
  title: ''
  type: SDKs
  url: packages/tencent-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tencent-com/packages/tencent-com-packages.yml
  title: ''
  type: Packages
  url: packages/tencent-com-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tencent.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tencent
- group: auth
  href: https://artifacts.apis.io/tencent-com/security/tencent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tencent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tencent.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/BrowserSkill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/AI-Infra-Guard
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/workrally
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/SkillHone
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/skillhub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/PRD-Generator
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/AdaSkill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/tencentmap-webservice-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/tencentcloud-agentobs-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/WeKnora
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/LoopForge
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/Game-Creation-Agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/AgentlyMail
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/tencent-edgeone-agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/teamai-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tencent/KsanaDiT
- group: company
  title: ''
  type: Blog
  url: https://security.tencent.com/index.php/blog
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://tencent.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: 'Tencent is a company surfaced via the API Evangelist harvest backlog (source: g2-catalog) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-21'
name: Tencent
nav: Providers
network: true
overview: 'Tencent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Cloud, Gaming, and Social Media.


  Tencent''s developer surface includes documentation, engineering blog, and 22 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 9.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 35.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    conformance: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tencent-com/tencent-com-2026-11-03T144613.png
security:
- kind: domain-security
  name: Tencent Domain Security
  slug: tencent-com-domain-security
  summary_line: DMARC
slug: tencent-com
tags:
- Company
- Technology
- Cloud
- Gaming
- Social Media
website: https://tencent.com/
---
