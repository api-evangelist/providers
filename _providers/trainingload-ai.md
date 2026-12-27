---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Trainingload.ai offers a training platform API documented at https://www.trainingload.ai/docs. The docs describe endpoints for managing training plans, loading data, and AI coaching features.
  name: Trainingload API
  slug: trainingload-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/trainingload-ai/plans/trainingload-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trainingload-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trainingload-ai/llms/trainingload-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trainingload-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/trainingload-ai/well-known/trainingload-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trainingload-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/trainingload-ai/hosts/trainingload-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trainingload-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/trainingload-ai/vendors/trainingload-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trainingload-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.trainingload.ai/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trainingload.ai/api/docs-markdown/en/guide/getting-started
- group: auth
  href: https://artifacts.apis.io/trainingload-ai/security/trainingload-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trainingload-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trainingload.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.trainingload.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://www.trainingload.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trainingload.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trainingload.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trainingload.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.trainingload.ai/mcp
  - status: 200
    url: https://www.trainingload.ai
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Trainingload.ai provides a running and cycling training platform with AI‑driven coaching. Users can access free training plans, track training load, and receive personalized adjustments from the AI Coach. The service offers self‑hosting via an open‑source core and integrates with popular fitness platforms. It targets athletes seeking data‑rich insights and automated plan tweaks.
image: https://www.trainingload.ai/og/home.jpg?v=20260912
layout: provider
modified: '2026-11-26'
name: Trainingload.ai
nav: Providers
network: true
overview: 'Trainingload.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Training, AI Coach, Running, and Cycling.


  Trainingload.ai''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Trainingload.ai Plans Pricing
  plan_count: 1
  slug: trainingload-ai-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 21.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trainingload.ai Domain Security
  slug: trainingload-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trainingload-ai
tags:
- Fitness
- Training
- AI Coach
- Running
- Cycling
- Health
website: https://www.trainingload.ai
---
