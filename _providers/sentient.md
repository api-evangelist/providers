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
- group: auth
  href: https://artifacts.apis.io/sentient/security/sentient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentient-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentient.xyz/
- group: docs
  title: Sentient Protocol Docs
  type: Documentation
  url: https://docs.sentient.xyz/
- group: company
  title: Sentient Blog
  type: Blog
  url: https://www.sentient.xyz/blog
- group: build
  title: sentient-agi
  type: GitHubOrganization
  url: https://github.com/sentient-agi
- group: operate
  title: Discord Community
  type: Support
  url: https://discord.com/invite/sentientfoundation
- group: build
  title: Hugging Face Models
  type: SourceCode
  url: https://huggingface.co/SentientAGI
- group: other
  title: Sentient Foundation
  type: Organization
  url: https://sentient.foundation/
- group: agent
  href: https://artifacts.apis.io/sentient/llms/sentient-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/sentient-llms.txt
- group: auth
  href: https://artifacts.apis.io/sentient/security/sentient-domain-security.yml
  title: Domain Security Probe
  type: DomainSecurity
  url: security/sentient-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sentient-agi/EvoSkill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sentient-agi/meta-skill-creator
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sentient-agi/agentic-payments-bot
created: '2026-07-17'
description: Sentient (Sentient Labs / Sentient Foundation) is an open-source AI research lab and crypto protocol building Open, Monetizable, and Loyal (OML) artificial general intelligence. Its work spans agent frameworks (ROMA recursive meta-agent, Open Deep Search, EvoSkill agent-skill synthesis), the OML 1.0 model-fingerprinting system for verifiable model ownership and monetization, and the GRID protocol with Sentient Chat as a universal interface for discovering, composing, and coordinating AI artifacts. Backed by Pantera Capital, Sentient publishes peer-reviewed research (NeurIPS, ICML, COLM) and ships its tooling as open-source repositories on GitHub and models on Hugging Face rather than as a hosted commercial REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sentient.png
layout: provider
modified: '2026-07-21'
name: Sentient
nav: Providers
network: true
overview: 'Sentient is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Artificial Intelligence, Agents, and Open Source.


  Sentient''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.73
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
    developer_ergonomics: 22.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sentient/sentient-2026-09-02T154927.png
security:
- kind: domain-security
  name: Sentient Domain Security
  slug: sentient-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sentient
tags:
- Company
- Cryptocurrency
- Artificial Intelligence
- Agents
- Open Source
- Machine Learning
- AGI
- Research
- LLM
- Blockchain
website: https://sentient.xyz/
---
