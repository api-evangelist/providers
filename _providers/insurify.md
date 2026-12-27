---
access_model:
  confidence: low
  gated: private
  gated_source:
  - apis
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
    markdown_negotiation: true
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
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Consumer comparison platform pulling real-time quotes from 120+ carriers, with AI-powered declaration page scanning for policy upload and real-time price-drop alerts. No public API; carrier connectivi
  name: Insurify Consumer Marketplace
  provenance: unpublished
  slug: consumer-marketplace
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/insurify/security/insurify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insurify-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/insurify
- group: company
  title: ''
  type: Website
  url: https://insurify.com/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Insurify
- group: company
  title: ''
  type: Partnerships
  url: https://insurify.com/company/partnerships/
- group: commercial
  href: https://artifacts.apis.io/insurify/plans/insurify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insurify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/insurify/rate-limits/insurify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/insurify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/insurify/finops/insurify-finops.yml
  title: ''
  type: FinOps
  url: finops/insurify-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://insurify.com/sitemap-insights.xml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://insurify.com/.well-known/agent-skills/index.json
created: '2026-05-23'
description: Insurify is an insurance comparison marketplace licensed in all 50 U.S. states with real-time API integrations into 120+ carriers (500+ across the carrier network), covering auto, home, renters, pet, commercial auto, life, motorcycle, and travel. Consumers get side-by-side quotes in roughly two minutes and can buy online or through licensed agents. Insurify's Evia AI agent (Expert Virtual Insurance Agent) is a voice-and-chat agent that handles end-to-end shopping conversations with bind-ready quotes and renewal-cycle re-shopping. In February 2026 Insurify launched the insurance industry's first ChatGPT app via OpenAI's app library.
finops:
- has_sources: false
  method: generated
  name: Insurify Finops
  primary_unit: ''
  service_category: API
  slug: insurify-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/insurify.png
layout: provider
modified: '2026-07-25'
name: Insurify
nav: Providers
network: true
overview: 'Insurify publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Insurance, Marketplace, Comparison, AI Agents, and Auto.


  Insurify''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Insurify Plans Pricing
  plan_count: 1
  slug: insurify-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Insurify Rate Limits
  slug: insurify-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 9.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Insurify Domain Security
  slug: insurify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: insurify
tags:
- Insurance
- Marketplace
- Comparison
- AI Agents
- Auto
- Homes
- Renters
- ChatGPT App
- Voice
- Carrier Integration
website: https://insurify.com/
---
