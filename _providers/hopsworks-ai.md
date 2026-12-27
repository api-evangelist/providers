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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Hopsworks AI platform, covering feature store, model serving, and data pipelines.
  name: Hopsworks API
  slug: hopsworks-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hopsworks-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/hopsworks-ai/plans/hopsworks-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hopsworks-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hopsworks-ai/llms/hopsworks-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hopsworks-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/hopsworks-ai/hosts/hopsworks-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hopsworks-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hopsworks-ai/vendors/hopsworks-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hopsworks-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hopsworks.ai/news
- group: company
  title: ''
  type: Blog
  url: https://www.hopsworks.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/hopsworks-ai/security/hopsworks-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hopsworks-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hopsworks.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hopsworks.ai/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hopsworks.ai/latest/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hopsworks.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hopsworks.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hopsworks.ai/privacy-policy
coverage:
  checked: '2026-12-04'
  detail: Documentation site renders via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.hopsworks.ai/latest/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Hopsworks AI, founded in 2017, provides an AI Lakehouse platform that unifies data engineering, feature stores, and MLOps for real‑time machine learning. The platform offers sub‑millisecond feature retrieval, seamless integration with Iceberg, Delta and Hudi, and tools for model training, deployment, monitoring, and governance. Hopsworks serves enterprises across finance, retail, and government, helping them build, deploy, and maintain AI systems at scale while ensuring compliance and security.
image: https://www.hopsworks.ai/images/platform/platform-split-wizard-terminal.png
layout: provider
modified: '2026-12-03'
name: Hopsworks AI
nav: Providers
network: true
overview: 'Hopsworks AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Feature Store, Machine Learning, and Data Engineering.


  Hopsworks AI''s developer surface includes engineering blog, documentation, API reference, pricing, and 11 more developer resources.'
plans:
- name: Hopsworks AI Plans Pricing
  plan_count: 3
  slug: hopsworks-ai-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 22.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 21.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hopsworks-ai/hopsworks-ai-2026-12-08T215039.png
security:
- kind: domain-security
  name: Hopsworks AI Domain Security
  slug: hopsworks-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hopsworks-ai
tags:
- Company
- Artificial Intelligence
- Feature Store
- Machine Learning
- Data Engineering
website: https://www.hopsworks.ai/
---
