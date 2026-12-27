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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/epivo-ai/plans/epivo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epivo-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/epivo-ai/llms/epivo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epivo-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/epivo-ai/hosts/epivo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epivo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/epivo-ai/vendors/epivo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epivo-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epivo.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://epivo.ai/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epivo.ai/privacy
- group: auth
  href: https://artifacts.apis.io/epivo-ai/security/epivo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epivo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epivo.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://epivo.ai/plans
- group: operate
  title: ''
  type: Support
  url: https://epivo.ai/help
coverage:
  checked: '2026-11-07'
  detail: Main site serves a SPA with no machine‑readable API spec despite documentation links.
  evidence:
  - status: 404
    url: https://api.epivo.ai/openapi.json
  - status: 200
    url: https://app.epivo.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Epivo is an AI‑powered, voice‑first personal tutor offering free, always‑available learning assistance for K‑12 students and adult learners. It covers mathematics, science, humanities, computing, digital literacy and wellbeing, providing interactive questioning and guidance rather than simple answers. The platform adapts to each learner, supports multiple languages, and includes free and paid plans with transparent pricing.
image: https://epivo.ai/og/index.png
layout: provider
modified: '2026-11-06'
name: Epivo
nav: Providers
network: true
overview: 'Epivo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Tutor, Education, K-12, and Adult Learning.


  Epivo''s developer surface includes pricing, support, and 9 more developer resources.'
plans:
- name: Epivo Plans Pricing
  plan_count: 3
  slug: epivo-ai-plans-pricing
- name: Epivo Plans
  plan_count: 3
  slug: epivo-ai-plans
random_paper: 34
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Epivo Domain Security
  slug: epivo-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: epivo-ai
tags:
- Company
- AI Tutor
- Education
- K-12
- Adult Learning
website: https://epivo.ai/
---
