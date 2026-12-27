---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted inference and customization API for the LFM family. Includes Liquid Playground and LEAP customization/deployment platform. LFM models also distributed on Hugging Face and via OpenRouter for hos
  name: Liquid AI Platform API
  slug: platform
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.liquid.ai/engineering
- group: auth
  href: https://artifacts.apis.io/liquid-ai/security/liquid-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquid-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Liquid4All
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/liquid-ai-inc
- group: company
  title: ''
  type: Website
  url: https://www.liquid.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liquid.ai/
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/LiquidAI
- group: commercial
  href: https://artifacts.apis.io/liquid-ai/plans/liquid-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liquid-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/liquid-ai/rate-limits/liquid-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liquid-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/liquid-ai/finops/liquid-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/liquid-ai-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.liquid.ai/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/liquid4all/liquid-d1-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/liquid4all/cookbook
created: '2026-05-08'
description: Liquid AI is an MIT spinoff developing Liquid Foundation Models (LFMs) - a new class of generative models based on liquid neural networks. Offers LFM2 (2.6B / 8B-A1B / 24B-A2B) and LFM2.5 (350M / 1.2B variants) with text, vision, audio, and thinking modes. The LEAP platform enables LFM customization and on-device deployment.
finops:
- has_sources: true
  method: generated
  name: Liquid AI Finops
  primary_unit: ''
  service_category: AI
  slug: liquid-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/liquid-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.liquid.ai over HTTP; 3 tools listed.
  name: Liquid AI MCP Server
  slug: liquid-ai
modified: '2026-10-06'
name: Liquid AI
nav: Providers
network: true
overview: 'Liquid AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LLM, Inference, Foundation Models, and Liquid Networks.


  Liquid AI''s developer surface includes engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Liquid AI Plans Pricing
  plan_count: 1
  slug: liquid-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Liquid AI Rate Limits
  slug: liquid-ai-rate-limits
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 17.9
      score: 3.1
      weight: 0.15
    base: 18.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.38
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 16.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liquid-ai/liquid-ai-2026-06-20T184556.png
security:
- kind: domain-security
  name: Liquid AI Domain Security
  slug: liquid-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: liquid-ai
tags:
- Artificial Intelligence
- LLM
- Inference
- Foundation Models
- Liquid Networks
- Edge AI
- On-Device
website: https://www.liquid.ai/
---
