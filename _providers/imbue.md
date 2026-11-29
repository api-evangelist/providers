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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/imbue/security/imbue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imbue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imbue.com/
- group: other
  title: ''
  type: Research
  url: https://imbue.com/research/
- group: company
  title: ''
  type: Blog
  url: https://imbue.com/blog/
- group: other
  title: ''
  type: Sculptor
  url: https://imbue.com/sculptor/
- group: other
  title: ''
  type: Mngr
  url: https://imbue.com/mngr/
- group: other
  title: ''
  type: Bouncer
  url: https://imbue.com/bouncer/
- group: other
  title: ''
  type: 70BResearch
  url: https://imbue.com/research/70b-intro/
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/imbue
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/imbue-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/imbue-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/imbue_ai
- group: company
  title: ''
  type: Careers
  url: https://imbue.com/careers/
created: '2026-05-23'
description: Imbue is a San Francisco AI research lab building agentic foundation models for reasoning and the human tooling around them, with a stated mission of AI that is loyal to its user. The team trains large reasoning models in-house (including a 70B model trained from scratch with open-sourced tooling and evaluation datasets) and publishes research on agent and reasoning architectures, reinforcement learning, data generation, and the scientific theory of deep learning. Imbue ships practical tools that emerge from the research, including Sculptor and mngr for orchestrating parallel coding agents, Bouncer for filtering social feeds, and Blueprint and Vet. There is no public commercial inference API; integration happens through open-sourced repositories, model artifacts on Hugging Face, and research releases.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/imbue.png
layout: provider
modified: '2026-05-23'
name: Imbue
nav: Providers
network: true
overview: 'Imbue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Research, Foundation Models, Agents, and Reasoning.


  Imbue''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 5.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.24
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
    developer_ergonomics: 2.4
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imbue/imbue-2026-06-20T183244.png
security:
- kind: domain-security
  name: Imbue Domain Security
  slug: imbue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imbue
tags:
- Artificial Intelligence
- Research
- Foundation Models
- Agents
- Reasoning
- Coding Agents
- Reinforcement Learning
- Open Source
- Hugging Face
website: https://imbue.com/
---
