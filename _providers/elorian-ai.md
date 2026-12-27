---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/elorian-ai/security/elorian-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elorian-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/elorian-ai/llms/elorian-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elorian-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/elorian-ai/plans/elorian-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elorian-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elorian-ai/rate-limits/elorian-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elorian-ai-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://elorian.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elorian-ai
- group: other
  title: ''
  type: Models
  url: https://elorian.ai/models.html
- group: other
  title: ''
  type: Waitlist
  url: https://elorian.ai/models.html
- group: other
  title: ''
  type: Team
  url: https://elorian.ai/team.html
- group: company
  title: ''
  type: Press
  url: https://elorian.ai/press.html
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/elorian-ai-inc
- group: operate
  title: ''
  type: ContactEmail
  url: mailto:contact@elorian.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/elorian-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ElorianAI
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@ElorianAI
- group: other
  title: ''
  type: Profile
  url: https://forgeglobal.com/elorian-ai_stock/
coverage:
  checked: '2026-08-12'
  detail: Elorian AI is a pre-product frontier research lab — elorian.ai is a four-page static site whose models page says the first visual thinking model ships "later this year" and offers only an early-access waitlist, so there is no developer portal, no API host (api./docs./developer.elorian.ai are all NXDOMAIN) and nothing to document.
  evidence:
  - status: 200
    url: https://elorian.ai/
  - status: 200
    url: https://elorian.ai/models.html
  - status: 404
    url: https://elorian.ai/openapi.json
  - status: 404
    url: https://elorian.ai/docs
  - status: 404
    url: https://elorian.ai/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Elorian AI Inc is a Palo Alto, California frontier AI research company founded in 2025 and emerged from stealth in April 2026, building foundation models for visual reasoning — models that process visual input directly rather than first converting imagery into text, with the stated goal of advancing toward "visual AGI" for applications in architecture, automotive, manufacturing and robotics. It was co-founded by Andrew Dai (CEO, formerly Google Brain and DeepMind, first author of the 2015 work introducing LM pretraining followed by supervised fine-tuning, co-lead of GLaM and PaLM 2 pretraining), Yinfei Yang (Chief Multimodal Architect, formerly Apple Foundation Model Multimodal and co-creator of ALIGN at Google Research) and Seth Neel (formerly a Harvard professor researching data-centric generative AI), with Dustin Tran (formerly xAI post-training lead) as Chief Reasoning Architect. The company raised a $55M seed round at a reported $300M valuation with Nvidia and Menlo Ventures
  as strategic partners, and was named to the Forbes Next Billion-Dollar Startups 2026 list. As of this profiling pass Elorian is pre-product: its site states the first foundation visual thinking model will be released "later this year" and offers only an early-access waitlist. It publishes no developer portal, no API documentation, no machine-readable specification, and no public API host.'
image: https://avatars.githubusercontent.com/u/260778413?v=4
layout: provider
modified: '2026-08-12'
name: Elorian AI
nav: Providers
network: true
overview: 'Elorian AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Foundation Models, and Multi-Modal.


  Elorian AI''s developer surface includes YouTube channel and 15 more developer resources.'
plans:
- name: Elorian AI Plans Pricing
  plan_count: 0
  slug: elorian-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Elorian AI Rate Limits
  slug: elorian-ai-rate-limits
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.09
  coverage:
    artifact_dirs: 9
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
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elorian-ai/elorian-ai-2026-09-02T145342.png
security:
- kind: domain-security
  name: Elorian AI Domain Security
  slug: elorian-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elorian-ai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Foundation Models
- Multi-Modal
- Computer Vision
- Visual Reasoning
- Robotics
- Research
- Pre-Product
website: https://elorian.ai/
---
