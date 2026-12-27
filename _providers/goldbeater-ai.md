---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Goldbeater AI provides API access to its Google Ads optimization platform, as documented in the Guides section.
  name: Goldbeater AI API
  slug: goldbeater-ai-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/goldbeater-ai/plans/goldbeater-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goldbeater-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://goldbeater.ai/security#report
- group: agent
  href: https://artifacts.apis.io/goldbeater-ai/llms/goldbeater-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goldbeater-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/goldbeater-ai/well-known/goldbeater-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goldbeater-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/goldbeater-ai/well-known/goldbeater-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goldbeater-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/goldbeater-ai/well-known/goldbeater-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goldbeater-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/goldbeater-ai/hosts/goldbeater-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goldbeater-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/goldbeater-ai/vendors/goldbeater-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goldbeater-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goldbeater-ai/security/goldbeater-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/goldbeater-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goldbeater-ai/security/goldbeater-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goldbeater-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goldbeater.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://goldbeater.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://goldbeater.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goldbeater.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goldbeater.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://goldbeater.ai/press
- group: operate
  title: ''
  type: Support
  url: https://goldbeater.ai/security
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://goldbeater.ai/.well-known/agent-skills/index.json
created: '2026-11-10'
description: Goldbeater AI provides an AI‑driven Google Ads optimization platform that continuously audits ad accounts, identifies wasted spend, and suggests actionable fixes. Users receive daily insights, AI‑generated recommendations, and can approve changes via an intuitive interface. Plans start at $49 per month, scaling with ad spend, and a free first‑look is available without a credit card.
image: https://goldbeater.ai/opengraph-image?b77f56a5e1ce7b19
layout: provider
modified: '2026-11-10'
name: Goldbeater AI
nav: Providers
network: true
overview: 'Goldbeater AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Google Ads, AI Optimization, Advertising tools, Spend Optimization, and Performance Max.


  Goldbeater AI''s developer surface includes documentation, pricing, engineering blog, support, and 14 more developer resources.'
plans:
- name: Goldbeater AI Plans Pricing
  plan_count: 4
  slug: goldbeater-ai-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 23.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.16
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 22.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goldbeater-ai/goldbeater-ai-2026-12-08T212749.png
security:
- kind: domain-security
  name: Goldbeater AI Domain Security
  slug: goldbeater-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Goldbeater AI Vulnerability Disclosure
  slug: goldbeater-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: goldbeater-ai
tags:
- Google Ads
- AI Optimization
- Advertising tools
- Spend Optimization
- Performance Max
website: https://goldbeater.ai/
---
