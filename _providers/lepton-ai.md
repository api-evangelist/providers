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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.1
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Managed AI platform API exposing model endpoints (HTTP server with OpenAI-compatible chat surface), dev sessions with managed GPUs, distributed training jobs, and batch processing. Endpoints are deplo
  name: NVIDIA DGX Cloud Lepton API
  slug: dgx-cloud-lepton
artifact_total: 5
common:
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/nvidia/
- group: auth
  href: https://artifacts.apis.io/lepton-ai/security/lepton-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lepton-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leptonai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lepton-ai
- group: company
  title: ''
  type: Website
  url: https://www.nvidia.com/en-us/data-center/dgx-cloud-lepton/
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.lepton.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nvidia.com/dgx-cloud/lepton/
- group: commercial
  href: https://artifacts.apis.io/lepton-ai/plans/lepton-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lepton-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lepton-ai/rate-limits/lepton-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lepton-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lepton-ai/finops/lepton-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/lepton-ai-finops.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/leptonai/leptonai
created: '2026-05-08'
description: Lepton AI was acquired by NVIDIA in 2025 and the platform is now branded NVIDIA DGX Cloud Lepton. It is a fully managed AI platform that connects developers to global GPU compute across a federated network of cloud providers, with managed endpoints, dev sessions, distributed training, and batch processing.
finops:
- has_sources: true
  method: generated
  name: Lepton AI Finops
  primary_unit: ''
  service_category: AI
  slug: lepton-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lepton-ai.png
layout: provider
modified: '2026-08-21'
name: Lepton AI
nav: Providers
network: true
overview: 'Lepton AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Inference, Cloud, and GPU.


  Lepton AI''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Lepton AI Plans Pricing
  plan_count: 1
  slug: lepton-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Lepton AI Rate Limits
  slug: lepton-ai-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 14.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 15.6
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lepton-ai/lepton-ai-2026-06-20T184428.png
security:
- kind: domain-security
  name: Lepton AI Domain Security
  slug: lepton-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lepton-ai
tags:
- Artificial Intelligence
- Machine Learning
- Inference
- Cloud
- GPU
- NVIDIA
- DGX Cloud
website: https://www.nvidia.com/en-us/data-center/dgx-cloud-lepton/
---
