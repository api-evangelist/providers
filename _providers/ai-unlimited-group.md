---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
- group: commercial
  href: https://artifacts.apis.io/ai-unlimited-group/plans/ai-unlimited-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai-unlimited-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ai-unlimited-group/rate-limits/ai-unlimited-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ai-unlimited-group-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/ai-unlimited-group/llms/ai-unlimited-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-unlimited-group-llms.txt
- group: auth
  href: https://artifacts.apis.io/ai-unlimited-group/security/ai-unlimited-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-unlimited-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aiug.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.travl.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.travl.app/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.travl.app/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/ai-unlimited-group/terms/ai-unlimited-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai-unlimited-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai-unlimited-group/eligibility/ai-unlimited-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai-unlimited-group-eligibility.yml
coverage:
  checked: '2026-09-13'
  detail: 'AI Unlimited Group ships only end-user consumer apps (Lever, Nest Egg, Travl, Resolve Debt) and has no developer program at all; its corporate domain www.aiug.ai now answers every path — including a control path that cannot exist — with an identical 114-byte GoDaddy parking-lander redirect, and api.lever.app, the only API host its DNS names, returns HTTP 503 "This service has been suspended" with the header x-render-routing: suspend.'
  evidence:
  - status: 200
    url: https://www.aiug.ai/
  - status: 503
    url: https://api.lever.app/
  - status: 404
    url: https://www.travl.app/openapi.json
  - status: 404
    url: https://www.travl.app/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-09-13'
description: 'AI Unlimited Group, Inc. (OTC: AIUG) is a West Hollywood, California fintech holding company founded in 2022 as Lever Global Corporation and renamed in July 2024. It markets four consumer-facing, AI-branded platforms — Lever App (student-loan and consumer-debt management), Nest Egg (self-directed investing, via the Nest Egg Securities broker-dealer), Travl.App (travel planning and savings) and Resolve Debt (accounts receivable). All four are end-user mobile and web products; the company operates no developer program, publishes no API reference, and ships no machine-readable contract. As of September 2026 its corporate domain aiug.ai serves a GoDaddy parking lander and the Lever App backend host api.lever.app returns HTTP 503 with x-render-routing: suspend, leaving travl.app as the only live company property.'
layout: provider
modified: '2026-09-13'
name: AI Unlimited Group
nav: Providers
network: true
overview: 'AI Unlimited Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fintech, Consumer Finance, and Debt Management.


  AI Unlimited Group''s developer surface includes support and 9 more developer resources.'
plans:
- name: AI Unlimited Group Plans Pricing
  plan_count: 0
  slug: ai-unlimited-group-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: AI Unlimited Group Rate Limits
  slug: ai-unlimited-group-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-unlimited-group/ai-unlimited-group-2026-10-11T093226.png
security:
- kind: domain-security
  name: AI Unlimited Group Domain Security
  slug: ai-unlimited-group-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ai-unlimited-group
tags:
- Company
- Artificial Intelligence
- Fintech
- Consumer Finance
- Debt Management
- Travel
- Investing
- Mobile App
website: https://www.aiug.ai/
---
