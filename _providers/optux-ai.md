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
api_count: 1
apis:
- description: API for Optux AI platform, documented at https://optux.ai/documentation
  name: Optux AI API
  slug: optux-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/optux-ai/plans/optux-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/optux-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/optux-ai/hosts/optux-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optux-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/optux-ai/vendors/optux-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/optux-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://optux.ai/pricing
- group: auth
  href: https://artifacts.apis.io/optux-ai/security/optux-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optux-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optux.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://optux.ai/documentation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optux.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://optux.ai/terms
created: '2026-11-20'
description: Optux AI provides an AI‑powered experimentation platform that enables businesses to run A/B tests, SEO experiments, and personalized website experiences without developer effort. The service integrates with Cloudflare and offers analytics, automated content suggestions, and easy deployment through a web app. It targets marketers and product teams seeking data‑driven optimization and rapid iteration.
layout: provider
modified: '2026-11-20'
name: Optux AI
nav: Providers
network: true
overview: 'Optux AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, A/B Testing, SEO, Personalization, and Cloudflare.


  Optux AI''s developer surface includes pricing, documentation, and 7 more developer resources.'
plans:
- name: Optux AI Plans Pricing
  plan_count: 4
  slug: optux-ai-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Optux AI Domain Security
  slug: optux-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: optux-ai
tags:
- Company
- A/B Testing
- SEO
- Personalization
- Cloudflare
- Marketing
website: https://optux.ai/
---
