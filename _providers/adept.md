---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Open-source 9B-parameter image-text-to-text multimodal model designed for digital agents - simple architecture, arbitrary image resolutions, and strong UI/document understanding. Self-hosted only - no
  name: Adept Fuyu-8B Model
  slug: adept-fuyu-8b-model
- description: Open-source 8B-parameter base text generation model with permissive license. Self-hosted only - no managed API.
  name: Adept Persimmon-8B Base Model
  slug: adept-persimmon-8b-base-model
- description: Open-source chat-tuned variant of Persimmon-8B. Self-hosted only - no managed API.
  name: Adept Persimmon-8B Chat Model
  slug: adept-persimmon-8b-chat-model
- description: Research outputs and demos for Adept's ACT-1 and ACT-2 action transformers - foundation models that take actions on software tools. No public commercial API was released.
  name: Adept ACT Research
  slug: adept-act-research
- description: Adept's company and research blog site. After the 2024 Amazon AGI talent move and IP licensing arrangement, the site primarily serves as a historical research record.
  name: Adept Website
  slug: adept-website
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/adept/security/adept-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adept-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/adept/security/adept-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adept-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.adept.ai/blog/rss.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adeptai
- group: company
  title: ''
  type: Website
  url: https://www.adept.ai/
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/adept
- group: commercial
  href: https://artifacts.apis.io/adept/plans/adept-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adept-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adept/rate-limits/adept-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adept-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adept/finops/adept-finops.yml
  title: ''
  type: FinOps
  url: finops/adept-finops.yml
created: '2026-05-08'
description: Adept was an AI research lab building action-taking foundation models (the ACT family) that can use software tools and complete tasks across business applications. In mid-2024, several Adept co-founders and senior researchers joined Amazon's AGI organization in a non-acquisition arrangement, and Amazon licensed Adept's technology. Adept the entity continues to exist, but it has no current public commercial API; its primary remaining footprint is open-source models published on Hugging Face (Fuyu-8B, Persimmon-8B) and historical research outputs (ACT-1, ACT-2).
finops:
- has_sources: true
  method: generated
  name: Adept Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: adept-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adept.png
layout: provider
modified: '2026-05-08'
name: Adept
nav: Providers
network: true
overview: 'Adept is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agents, Foundation Models, Action Models, and Workflow Automation.


  Adept''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Adept Plans Pricing
  plan_count: 2
  slug: adept-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Adept Rate Limits
  slug: adept-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 17.9
      score: 6.4
      weight: 0.15
    base: 11.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adept/adept-2026-06-20T164644.png
security:
- kind: domain-security
  name: Adept Domain Security
  slug: adept-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Adept Trust Center
  slug: adept-trust-center
  summary_line: SOC 2, ISO 27001
slug: adept
tags:
- Artificial Intelligence
- Agents
- Foundation Models
- Action Models
- Workflow Automation
- Multi-Modal
website: https://www.adept.ai/
---
