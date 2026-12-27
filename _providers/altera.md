---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/altera/security/altera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://altera.al/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/altera-al
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Altera_AL
created: '2026-07-17'
description: Altera is an applied AI research company founded in December 2023 by former MIT computational neuroscientist Robert Yang, building "digital human beings" — autonomous, collaborative, and socially intelligent AI agents. Its research began with multi-agent experiments in games such as Minecraft and Roblox (agents that can play alongside a person like a friend), and produced Project Sid, a large-scale AI-agent civilization powered by its PIANO architecture. The team is drawn from MIT EECS, the Stanford NLP Group, Google X, and Citadel. Altera raised a $2M pre-seed and a $9M seed (backers include a16z SPEEDRUN, Patron, First Spark Ventures, and Eric Schmidt) and has since rebranded to Fundamental Research Labs following a $33M Series A led by Prosus. Altera is a research organization and does not currently publish a public API, developer portal, OpenAPI definition, or client SDKs; its only public developer surface is the altera-al GitHub organization (the project-sid research codebase).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/altera.png
layout: provider
modified: '2026-07-17'
name: Altera
nav: Providers
network: true
overview: Altera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Machine Learning, and Multi-Agent Systems.
random_paper: 33
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.37
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Altera Domain Security
  slug: altera-domain-security
  summary_line: DMARC
slug: altera
tags:
- Company
- Artificial Intelligence
- AI Agents
- Machine Learning
- Multi-Agent Systems
- Gaming
- Research
website: https://altera.al/
---
